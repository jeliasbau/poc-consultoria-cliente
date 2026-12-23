from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import status
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .access import (
    accessible_tickets,
    can_manage_service,
    can_work_on_ticket,
    has_service_role,
)
from .models import (
    InternalNote,
    Role,
    Service,
    ServiceMembership,
    SharedComment,
    Ticket,
    TicketHistory,
    TicketStatus,
)
from .serializers import (
    AssignmentSerializer,
    ClientDecisionSerializer,
    DemoIdentitySerializer,
    InternalNoteSerializer,
    MessageCreateSerializer,
    ServiceSerializer,
    SharedCommentSerializer,
    TicketCreateSerializer,
    TicketReadSerializer,
    ValuationSerializer,
)

AUTH_ERROR_RESPONSES = {
    401: OpenApiResponse(description="Falta una identidad autenticada."),
    403: OpenApiResponse(description="La identidad no tiene permiso para esta accion."),
}
TICKET_ERROR_RESPONSES = {
    **AUTH_ERROR_RESPONSES,
    404: OpenApiResponse(description="El ticket no existe o no es visible para la identidad."),
}
VALIDATION_ERROR_RESPONSES = {
    400: OpenApiResponse(description="Datos invalidos o transicion no permitida."),
    **TICKET_ERROR_RESPONSES,
}


def ticket_serializer_context(user):
    roles_by_service = {}
    memberships = ServiceMembership.objects.filter(user=user).values_list(
        "service_id", "role"
    )
    for service_id, role in memberships:
        roles_by_service.setdefault(service_id, set()).add(role)
    return {"roles_by_service": roles_by_service, "user_id": user.id}


def ticket_for_user(user, ticket_id):
    return get_object_or_404(
        accessible_tickets(user)
        .select_related("service", "created_by", "assigned_valuer")
        .prefetch_related("shared_comments__author", "history__changed_by"),
        pk=ticket_id,
    )


def change_status(ticket, new_status, user):
    if ticket.status == new_status:
        return
    previous_status = ticket.status
    ticket.status = new_status
    ticket.save(update_fields=("status", "updated_at"))
    TicketHistory.objects.create(
        ticket=ticket,
        previous_status=previous_status,
        new_status=new_status,
        changed_by=user,
    )


class DemoIdentitiesView(APIView):
    authentication_classes = ()
    permission_classes = (AllowAny,)

    @extend_schema(
        operation_id="demo_identities_list",
        summary="Listar identidades ficticias de desarrollo",
        responses={
            200: DemoIdentitySerializer(many=True),
            404: OpenApiResponse(description="La seleccion de identidad demo esta desactivada."),
        },
    )
    def get(self, request):
        if not settings.DEMO_AUTH_ENABLED:
            raise Http404

        user_model = get_user_model()
        users = user_model.objects.filter(
            is_active=True,
            service_memberships__isnull=False,
        ).distinct().order_by("username")
        identities = []
        for user in users:
            memberships = ServiceMembership.objects.filter(user=user).select_related("service")
            identities.append(
                {
                    "username": user.get_username(),
                    "display_name": user.get_full_name() or user.get_username(),
                    "roles": list(memberships.values_list("role", flat=True).distinct()),
                    "services": sorted(
                        set(memberships.values_list("service__name", flat=True))
                    ),
                }
            )
        return Response(DemoIdentitySerializer(identities, many=True).data)


class ServiceListView(APIView):
    @extend_schema(
        operation_id="services_list",
        summary="Listar servicios visibles para la identidad",
        responses={200: ServiceSerializer(many=True), **AUTH_ERROR_RESPONSES},
    )
    def get(self, request):
        services = Service.objects.filter(
            memberships__user=request.user
        ).distinct().order_by("name")
        return Response(ServiceSerializer(services, many=True).data)


class TicketCollectionView(APIView):
    @extend_schema(
        operation_id="tickets_list",
        summary="Listar tickets visibles para la identidad",
        responses={200: TicketReadSerializer(many=True), **AUTH_ERROR_RESPONSES},
    )
    def get(self, request):
        tickets = accessible_tickets(request.user).select_related(
            "service", "created_by", "assigned_valuer"
        ).prefetch_related("shared_comments__author", "history__changed_by")
        return Response(
            TicketReadSerializer(
                tickets,
                many=True,
                context=ticket_serializer_context(request.user),
            ).data
        )

    @extend_schema(
        operation_id="tickets_create",
        summary="Crear un ticket",
        request=TicketCreateSerializer,
        responses={201: TicketReadSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request):
        serializer = TicketCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service_id = serializer.validated_data["service_id"]
        if not has_service_role(
            request.user,
            service_id,
            [Role.CLIENT_REQUESTER],
        ):
            raise PermissionDenied("No tienes permiso para crear tickets en este servicio.")

        ticket_fields = {
            key: value
            for key, value in serializer.validated_data.items()
            if key != "service_id"
        }
        with transaction.atomic():
            ticket = Ticket.objects.create(
                service_id=service_id,
                created_by=request.user,
                **ticket_fields,
            )
            TicketHistory.objects.create(
                ticket=ticket,
                previous_status="",
                new_status=ticket.status,
                changed_by=request.user,
            )

        return Response(
            TicketReadSerializer(
                ticket,
                context=ticket_serializer_context(request.user),
            ).data,
            status=status.HTTP_201_CREATED,
        )


class TicketDetailView(APIView):
    @extend_schema(
        operation_id="ticket_retrieve",
        summary="Consultar el detalle de un ticket",
        responses={200: TicketReadSerializer, **TICKET_ERROR_RESPONSES},
    )
    def get(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        return Response(
            TicketReadSerializer(
                ticket,
                context=ticket_serializer_context(request.user),
            ).data
        )


class SharedCommentsView(APIView):
    @extend_schema(
        operation_id="ticket_comments_list",
        summary="Listar comentarios compartidos",
        responses={200: SharedCommentSerializer(many=True), **TICKET_ERROR_RESPONSES},
    )
    def get(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        comments = ticket.shared_comments.select_related("author")
        return Response(SharedCommentSerializer(comments, many=True).data)

    @extend_schema(
        operation_id="ticket_comments_create",
        summary="Publicar un comentario compartido",
        request=MessageCreateSerializer,
        responses={201: SharedCommentSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        serializer = MessageCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        with transaction.atomic():
            comment = SharedComment.objects.create(
                ticket=ticket,
                author=request.user,
                body=serializer.validated_data["body"],
            )
            if (
                ticket.status == TicketStatus.WAITING_CLARIFICATION
                and has_service_role(
                    request.user,
                    ticket.service_id,
                    [Role.CLIENT_REQUESTER, Role.CLIENT_APPROVER],
                )
            ):
                change_status(ticket, TicketStatus.IN_VALUATION, request.user)
        return Response(
            SharedCommentSerializer(comment).data,
            status=status.HTTP_201_CREATED,
        )


class RequestClarificationView(APIView):
    @extend_schema(
        operation_id="ticket_request_clarification",
        summary="Solicitar una aclaracion al cliente",
        request=MessageCreateSerializer,
        responses={200: TicketReadSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        if not can_work_on_ticket(request.user, ticket):
            raise PermissionDenied("No tienes permiso para solicitar aclaraciones.")
        if ticket.status not in {TicketStatus.IN_VALUATION, TicketStatus.NEW}:
            raise ValidationError({"status": "No se puede solicitar aclaracion en esta etapa."})

        serializer = MessageCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        with transaction.atomic():
            SharedComment.objects.create(
                ticket=ticket,
                author=request.user,
                body=serializer.validated_data["body"],
            )
            change_status(ticket, TicketStatus.WAITING_CLARIFICATION, request.user)
        return Response(
            TicketReadSerializer(
                ticket,
                context=ticket_serializer_context(request.user),
            ).data
        )


class InternalNotesView(APIView):
    @extend_schema(
        operation_id="ticket_internal_notes_list",
        summary="Listar notas internas autorizadas",
        responses={200: InternalNoteSerializer(many=True), **TICKET_ERROR_RESPONSES},
    )
    def get(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        if not can_work_on_ticket(request.user, ticket):
            raise PermissionDenied("Las notas internas son solo para personal autorizado.")
        notes = ticket.internal_notes.select_related("author")
        return Response(InternalNoteSerializer(notes, many=True).data)

    @extend_schema(
        operation_id="ticket_internal_notes_create",
        summary="Crear una nota interna",
        request=MessageCreateSerializer,
        responses={201: InternalNoteSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        if not can_work_on_ticket(request.user, ticket):
            raise PermissionDenied("Las notas internas son solo para personal autorizado.")
        serializer = MessageCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        note = InternalNote.objects.create(
            ticket=ticket,
            author=request.user,
            body=serializer.validated_data["body"],
        )
        return Response(
            InternalNoteSerializer(note).data,
            status=status.HTTP_201_CREATED,
        )


class TicketAssignmentView(APIView):
    @extend_schema(
        operation_id="ticket_assign_valuer",
        summary="Asignar un valorador al ticket",
        request=AssignmentSerializer,
        responses={200: TicketReadSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        if not can_manage_service(request.user, ticket.service_id):
            raise PermissionDenied("Solo el responsable del servicio puede asignar valoradores.")
        if ticket.status not in {TicketStatus.NEW, TicketStatus.IN_VALUATION}:
            raise ValidationError({"status": "El ticket ya no admite cambios de asignacion."})

        serializer = AssignmentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user_model = get_user_model()
        valuer = user_model.objects.filter(
            username=serializer.validated_data["valuer_username"],
            is_active=True,
        ).first()
        if valuer is None or not has_service_role(
            valuer,
            ticket.service_id,
            [Role.CONSULTANT_VALUER],
        ):
            raise ValidationError(
                {"valuer_username": "El usuario no es valorador de este servicio."}
            )

        with transaction.atomic():
            ticket.assigned_valuer = valuer
            ticket.save(update_fields=("assigned_valuer", "updated_at"))
            change_status(ticket, TicketStatus.IN_VALUATION, request.user)

        return Response(
            TicketReadSerializer(
                ticket,
                context=ticket_serializer_context(request.user),
            ).data
        )


class TicketValuationView(APIView):
    @extend_schema(
        operation_id="ticket_submit_valuation",
        summary="Guardar la propuesta de valoracion",
        request=ValuationSerializer,
        responses={200: TicketReadSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        if not can_work_on_ticket(request.user, ticket):
            raise PermissionDenied("No tienes permiso para valorar este ticket.")
        if ticket.status not in {
            TicketStatus.IN_VALUATION,
            TicketStatus.INTERNAL_REVIEW,
        }:
            raise ValidationError({"status": "El ticket no esta disponible para valoracion."})

        serializer = ValuationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        with transaction.atomic():
            for field, value in serializer.validated_data.items():
                setattr(ticket, field, value)
            ticket.save(
                update_fields=(
                    "consultant_classification",
                    "scope",
                    "estimated_hours",
                    "updated_at",
                )
            )
            change_status(ticket, TicketStatus.INTERNAL_REVIEW, request.user)

        return Response(
            TicketReadSerializer(
                ticket,
                context=ticket_serializer_context(request.user),
            ).data
        )


class PresentTicketView(APIView):
    @extend_schema(
        operation_id="ticket_present_package",
        summary="Presentar el paquete al cliente",
        request=None,
        responses={200: TicketReadSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        if not can_manage_service(request.user, ticket.service_id):
            raise PermissionDenied("Solo el responsable del servicio puede presentar el paquete.")
        if ticket.status != TicketStatus.INTERNAL_REVIEW:
            raise ValidationError({"status": "El ticket debe estar en revision interna."})
        if (
            not ticket.consultant_classification
            or not ticket.scope.strip()
            or ticket.estimated_hours is None
        ):
            raise ValidationError(
                {"package": "Completa clasificacion, alcance y horas antes de presentarlo."}
            )

        with transaction.atomic():
            change_status(ticket, TicketStatus.PENDING_CLIENT_APPROVAL, request.user)
        return Response(
            TicketReadSerializer(
                ticket,
                context=ticket_serializer_context(request.user),
            ).data
        )


class ClientDecisionView(APIView):
    @extend_schema(
        operation_id="ticket_client_decision",
        summary="Aprobar o rechazar el paquete",
        request=ClientDecisionSerializer,
        responses={200: TicketReadSerializer, **VALIDATION_ERROR_RESPONSES},
    )
    def post(self, request, ticket_id):
        ticket = ticket_for_user(request.user, ticket_id)
        if not has_service_role(
            request.user,
            ticket.service_id,
            [Role.CLIENT_APPROVER],
        ):
            raise PermissionDenied("No tienes permiso para aprobar el paquete.")
        if ticket.status != TicketStatus.PENDING_CLIENT_APPROVAL:
            raise ValidationError({"status": "El paquete no esta pendiente de aprobacion."})

        serializer = ClientDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        decision = serializer.validated_data
        new_status = TicketStatus.APPROVED if decision["approved"] else TicketStatus.REJECTED
        with transaction.atomic():
            ticket.decision_reason = "" if decision["approved"] else decision["reason"].strip()
            ticket.save(update_fields=("decision_reason", "updated_at"))
            change_status(ticket, new_status, request.user)
        return Response(
            TicketReadSerializer(
                ticket,
                context=ticket_serializer_context(request.user),
            ).data
        )
