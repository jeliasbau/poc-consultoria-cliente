from decimal import Decimal

from rest_framework import serializers

from .models import (
    InternalNote,
    Role,
    Service,
    SharedComment,
    Ticket,
    TicketClassification,
    TicketHistory,
    TicketStatus,
)


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ("id", "name")


class TicketHistorySerializer(serializers.ModelSerializer):
    changed_by = serializers.CharField(
        source="changed_by.username",
        read_only=True,
        allow_null=True,
    )

    class Meta:
        model = TicketHistory
        fields = ("previous_status", "new_status", "changed_by", "created_at")


class SharedCommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = SharedComment
        fields = ("id", "author", "body", "created_at")
        read_only_fields = ("id", "author", "created_at")


class InternalNoteSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = InternalNote
        fields = ("id", "author", "body", "created_at")
        read_only_fields = ("id", "author", "created_at")


class TicketReadSerializer(serializers.ModelSerializer):
    service = serializers.CharField(source="service.name", read_only=True)
    created_by = serializers.CharField(source="created_by.username", read_only=True)
    assigned_valuer = serializers.CharField(
        source="assigned_valuer.username",
        read_only=True,
        allow_null=True,
    )
    shared_comments = SharedCommentSerializer(many=True, read_only=True)
    history = TicketHistorySerializer(many=True, read_only=True)

    class Meta:
        model = Ticket
        fields = (
            "id",
            "service",
            "service_id",
            "created_by",
            "assigned_valuer",
            "title",
            "description",
            "expected_result",
            "client_classification",
            "consultant_classification",
            "scope",
            "estimated_hours",
            "status",
            "decision_reason",
            "shared_comments",
            "history",
            "created_at",
            "updated_at",
        )

    def to_representation(self, instance):
        data = super().to_representation(instance)
        roles_by_service = self.context.get("roles_by_service", {})
        roles = roles_by_service.get(instance.service_id, set())
        user_id = self.context.get("user_id")
        has_consultant_access = Role.CONSULTANT_MANAGER in roles or (
            Role.CONSULTANT_VALUER in roles
            and instance.assigned_valuer_id == user_id
        )
        is_client_only = (
            bool(roles & {Role.CLIENT_REQUESTER, Role.CLIENT_APPROVER})
            and not has_consultant_access
        )
        package_is_shared = instance.status in {
            TicketStatus.PENDING_CLIENT_APPROVAL,
            TicketStatus.APPROVED,
            TicketStatus.REJECTED,
        }
        if is_client_only and not package_is_shared:
            data["consultant_classification"] = None
            data["scope"] = ""
            data["estimated_hours"] = None
        return data


class TicketCreateSerializer(serializers.Serializer):
    service_id = serializers.IntegerField(min_value=1)
    title = serializers.CharField(max_length=200)
    description = serializers.CharField()
    expected_result = serializers.CharField(required=False, allow_blank=True)
    client_classification = serializers.ChoiceField(
        choices=TicketClassification.choices,
        default=TicketClassification.UNSURE,
    )


class AssignmentSerializer(serializers.Serializer):
    valuer_username = serializers.CharField(max_length=150)


class ValuationSerializer(serializers.Serializer):
    consultant_classification = serializers.ChoiceField(
        choices=(
            (TicketClassification.INCIDENT, "Incidencia"),
            (TicketClassification.REQUEST, "Peticion"),
        )
    )
    scope = serializers.CharField()
    estimated_hours = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        min_value=Decimal("0.01"),
    )


class ClientDecisionSerializer(serializers.Serializer):
    approved = serializers.BooleanField()
    reason = serializers.CharField(required=False, allow_blank=True, default="")

    def validate(self, attrs):
        if not attrs["approved"] and not attrs["reason"].strip():
            raise serializers.ValidationError(
                {"reason": "Indica el motivo del rechazo."}
            )
        return attrs


class MessageCreateSerializer(serializers.Serializer):
    body = serializers.CharField(trim_whitespace=True)

    def validate_body(self, value):
        if not value:
            raise serializers.ValidationError("El mensaje no puede estar vacio.")
        return value


class DemoIdentitySerializer(serializers.Serializer):
    username = serializers.CharField()
    display_name = serializers.CharField()
    roles = serializers.ListField(child=serializers.ChoiceField(choices=Role.choices))
    services = serializers.ListField(child=serializers.CharField())
