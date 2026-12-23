from django.db.models import Q

from .models import Role, ServiceMembership, Ticket


def has_service_role(user, service_id, roles):
    return ServiceMembership.objects.filter(
        user=user,
        service_id=service_id,
        role__in=roles,
    ).exists()


def can_read_ticket(user, ticket):
    roles = set(
        ServiceMembership.objects.filter(
            user=user,
            service=ticket.service,
        ).values_list("role", flat=True)
    )
    return (
        (Role.CLIENT_REQUESTER in roles and ticket.created_by_id == user.id)
        or Role.CLIENT_APPROVER in roles
        or Role.CONSULTANT_MANAGER in roles
        or (Role.CONSULTANT_VALUER in roles and ticket.assigned_valuer_id == user.id)
    )


def accessible_tickets(user):
    memberships = ServiceMembership.objects.filter(user=user).values_list(
        "service_id", "role"
    )
    query = Q(pk__in=[])
    for service_id, role in memberships:
        if role == Role.CLIENT_REQUESTER:
            query |= Q(service_id=service_id, created_by=user)
        elif role == Role.CONSULTANT_VALUER:
            query |= Q(service_id=service_id, assigned_valuer=user)
        else:
            query |= Q(service_id=service_id)
    return Ticket.objects.filter(query).distinct()


def can_manage_service(user, service_id):
    return has_service_role(user, service_id, [Role.CONSULTANT_MANAGER])


def can_work_on_ticket(user, ticket):
    roles = set(
        ServiceMembership.objects.filter(
            user=user,
            service=ticket.service,
        ).values_list("role", flat=True)
    )
    return Role.CONSULTANT_MANAGER in roles or (
        Role.CONSULTANT_VALUER in roles and ticket.assigned_valuer_id == user.id
    )
