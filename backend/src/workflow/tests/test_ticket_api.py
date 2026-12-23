from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase

from workflow.models import (
    InternalNote,
    Role,
    Service,
    ServiceMembership,
    Ticket,
    TicketClassification,
    TicketStatus,
)


class TicketApiTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.service = Service.objects.create(name="Servicio demo")
        cls.requester = user_model.objects.create_user(username="client-requester")
        cls.other_requester = user_model.objects.create_user(username="other-requester")
        cls.approver = user_model.objects.create_user(username="client-approver")
        cls.manager = user_model.objects.create_user(username="consultant-manager")
        cls.valuer = user_model.objects.create_user(username="consultant-valuer")

        for user, role in (
            (cls.requester, Role.CLIENT_REQUESTER),
            (cls.other_requester, Role.CLIENT_REQUESTER),
            (cls.approver, Role.CLIENT_APPROVER),
            (cls.manager, Role.CONSULTANT_MANAGER),
            (cls.valuer, Role.CONSULTANT_VALUER),
        ):
            ServiceMembership.objects.create(
                user=user,
                service=cls.service,
                role=role,
            )

        cls.ticket = Ticket.objects.create(
            service=cls.service,
            created_by=cls.requester,
            assigned_valuer=cls.valuer,
            title="Revisar informe",
            description="El informe muestra datos incompletos.",
            client_classification=TicketClassification.UNSURE,
            status=TicketStatus.IN_VALUATION,
        )
        cls.other_ticket = Ticket.objects.create(
            service=cls.service,
            created_by=cls.other_requester,
            title="Otra solicitud",
            description="Solicitud de prueba.",
        )

    def authenticate_as(self, username):
        self.client.credentials(HTTP_X_DEMO_USER=username)

    def test_api_requires_a_demo_identity(self):
        response = self.client.get(reverse("workflow:tickets"))

        self.assertEqual(response.status_code, 401)

    def test_requester_sees_only_tickets_they_created(self):
        self.authenticate_as(self.requester.username)

        response = self.client.get(reverse("workflow:tickets"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual([item["id"] for item in response.data], [self.ticket.id])

    def test_client_cannot_see_valuation_before_package_is_presented(self):
        self.ticket.consultant_classification = TicketClassification.REQUEST
        self.ticket.scope = "Análisis del informe."
        self.ticket.estimated_hours = 8
        self.ticket.status = TicketStatus.IN_VALUATION
        self.ticket.save(
            update_fields=(
                "consultant_classification",
                "scope",
                "estimated_hours",
                "status",
            )
        )
        self.authenticate_as(self.requester.username)

        response = self.client.get(
            reverse("workflow:ticket-detail", kwargs={"ticket_id": self.ticket.id})
        )

        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.data["consultant_classification"])
        self.assertEqual(response.data["scope"], "")
        self.assertIsNone(response.data["estimated_hours"])

    def test_client_sees_valuation_after_package_is_presented(self):
        self.ticket.consultant_classification = TicketClassification.REQUEST
        self.ticket.scope = "Análisis del informe."
        self.ticket.estimated_hours = 8
        self.ticket.status = TicketStatus.PENDING_CLIENT_APPROVAL
        self.ticket.save(
            update_fields=(
                "consultant_classification",
                "scope",
                "estimated_hours",
                "status",
            )
        )
        self.authenticate_as(self.requester.username)

        response = self.client.get(
            reverse("workflow:ticket-detail", kwargs={"ticket_id": self.ticket.id})
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data["consultant_classification"],
            TicketClassification.REQUEST,
        )
        self.assertEqual(response.data["scope"], "Análisis del informe.")
        self.assertEqual(response.data["estimated_hours"], "8.00")

    def test_internal_notes_are_separate_and_denied_to_client(self):
        note = InternalNote.objects.create(
            ticket=self.ticket,
            author=self.manager,
            body="Nota de uso interno.",
        )
        self.authenticate_as(self.requester.username)

        detail = self.client.get(
            reverse("workflow:ticket-detail", kwargs={"ticket_id": self.ticket.id})
        )
        notes = self.client.get(
            reverse("workflow:ticket-internal-notes", kwargs={"ticket_id": self.ticket.id})
        )

        self.assertEqual(detail.status_code, 200)
        self.assertNotIn("internal_notes", detail.data)
        self.assertNotIn(note.body, str(detail.data))
        self.assertEqual(notes.status_code, 403)

    def test_unassigned_dual_role_user_cannot_access_internal_data_or_actions(self):
        dual_role = get_user_model().objects.create_user(username="dual-role")
        ServiceMembership.objects.create(
            user=dual_role,
            service=self.service,
            role=Role.CLIENT_REQUESTER,
        )
        ServiceMembership.objects.create(
            user=dual_role,
            service=self.service,
            role=Role.CONSULTANT_VALUER,
        )
        ticket = Ticket.objects.create(
            service=self.service,
            created_by=dual_role,
            consultant_classification=TicketClassification.REQUEST,
            scope="Alcance interno.",
            estimated_hours=4,
            status=TicketStatus.IN_VALUATION,
            title="Ticket propio sin asignacion",
            description="Prueba de ambito.",
        )
        self.authenticate_as(dual_role.username)

        detail = self.client.get(
            reverse("workflow:ticket-detail", kwargs={"ticket_id": ticket.id})
        )
        notes = self.client.post(
            reverse("workflow:ticket-internal-notes", kwargs={"ticket_id": ticket.id}),
            {"body": "Nota que no debe permitirse."},
            format="json",
        )

        self.assertEqual(detail.status_code, 200)
        self.assertIsNone(detail.data["consultant_classification"])
        self.assertEqual(detail.data["scope"], "")
        self.assertIsNone(detail.data["estimated_hours"])
        self.assertEqual(notes.status_code, 403)

    def test_only_assigned_valuer_can_read_a_ticket_in_valuation(self):
        self.authenticate_as(self.valuer.username)

        assigned = self.client.get(
            reverse("workflow:ticket-detail", kwargs={"ticket_id": self.ticket.id})
        )
        unassigned = self.client.get(
            reverse("workflow:ticket-detail", kwargs={"ticket_id": self.other_ticket.id})
        )

        self.assertEqual(assigned.status_code, 200)
        self.assertEqual(unassigned.status_code, 404)

    def test_client_rejection_requires_a_reason_and_records_it(self):
        self.ticket.status = TicketStatus.PENDING_CLIENT_APPROVAL
        self.ticket.save(update_fields=("status",))
        self.authenticate_as(self.approver.username)
        url = reverse("workflow:ticket-client-decision", kwargs={"ticket_id": self.ticket.id})

        missing_reason = self.client.post(url, {"approved": False}, format="json")
        rejected = self.client.post(
            url,
            {"approved": False, "reason": "El alcance necesita aclaraciones."},
            format="json",
        )

        self.assertEqual(missing_reason.status_code, 400)
        self.assertEqual(rejected.status_code, 200)
        self.assertEqual(rejected.data["status"], TicketStatus.REJECTED)
        self.assertEqual(
            rejected.data["decision_reason"],
            "El alcance necesita aclaraciones.",
        )

    def test_client_reply_after_clarification_returns_ticket_to_valuation(self):
        self.ticket.status = TicketStatus.WAITING_CLARIFICATION
        self.ticket.save(update_fields=("status",))
        self.authenticate_as(self.requester.username)

        response = self.client.post(
            reverse("workflow:ticket-comments", kwargs={"ticket_id": self.ticket.id}),
            {"body": "Adjunto el contexto que faltaba."},
            format="json",
        )

        self.ticket.refresh_from_db()
        self.assertEqual(response.status_code, 201)
        self.assertEqual(self.ticket.status, TicketStatus.IN_VALUATION)

    def test_client_cannot_create_a_ticket_for_a_service_as_manager(self):
        self.authenticate_as(self.manager.username)

        response = self.client.post(
            reverse("workflow:tickets"),
            {
                "service_id": self.service.id,
                "title": "No autorizado",
                "description": "El responsable no crea tickets en este flujo.",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 403)
