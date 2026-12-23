from decimal import Decimal

from django.db import models

# Create your models here.
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Service(models.Model):
    name = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.name


class Role(models.TextChoices):
    CLIENT_REQUESTER = "client_requester", "Peticionario del cliente"
    CLIENT_APPROVER = "client_approver", "Aprobador del cliente"
    CONSULTANT_VALUER = "consultant_valuer", "Valorador de la consultora"
    CONSULTANT_MANAGER = "consultant_manager", "PM o responsable de servicio"


class ServiceMembership(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="service_memberships",
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="memberships",
    )
    role = models.CharField(max_length=32, choices=Role.choices)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "service", "role"),
                name="unique_user_service_role",
            )
        ]


class TicketClassification(models.TextChoices):
    INCIDENT = "incident", "Incidencia"
    REQUEST = "request", "Peticion"
    UNSURE = "unsure", "No estoy seguro"


class TicketStatus(models.TextChoices):
    NEW = "new", "Nuevo"
    IN_VALUATION = "in_valuation", "En valoracion"
    WAITING_CLARIFICATION = "waiting_clarification", "Esperando aclaracion"
    INTERNAL_REVIEW = "internal_review", "Revision interna"
    PENDING_CLIENT_APPROVAL = "pending_client_approval", "Pendiente de aprobacion del cliente"
    APPROVED = "approved", "Aprobado"
    REJECTED = "rejected", "Rechazado"


class Ticket(models.Model):
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name="tickets")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_tickets",
    )
    assigned_valuer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="valuation_tickets",
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    expected_result = models.TextField(blank=True)
    client_classification = models.CharField(
        max_length=16,
        choices=TicketClassification.choices,
        default=TicketClassification.UNSURE,
    )
    consultant_classification = models.CharField(
        max_length=16,
        choices=(
            (TicketClassification.INCIDENT, "Incidencia"),
            (TicketClassification.REQUEST, "Peticion"),
        ),
        null=True,
        blank=True,
    )
    scope = models.TextField(blank=True)
    estimated_hours = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    status = models.CharField(
        max_length=32,
        choices=TicketStatus.choices,
        default=TicketStatus.NEW,
    )
    decision_reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at", "-pk")

    def __str__(self):
        return self.title


class TicketHistory(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name="history")
    previous_status = models.CharField(max_length=32, blank=True)
    new_status = models.CharField(max_length=32, choices=TicketStatus.choices)
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        on_delete=models.SET_NULL,
        related_name="ticket_status_changes",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at", "pk")


class SharedComment(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name="shared_comments")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="shared_ticket_comments",
    )
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at", "pk")


class InternalNote(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name="internal_notes")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="internal_ticket_notes",
    )
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at", "pk")
