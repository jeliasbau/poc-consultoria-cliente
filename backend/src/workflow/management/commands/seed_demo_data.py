from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from workflow.models import Role, Service, ServiceMembership


class Command(BaseCommand):
    help = "Create fictitious users and service memberships for local development."

    identities = (
        ("client-requester", "Cliente solicitante", Role.CLIENT_REQUESTER),
        ("client-approver", "Cliente aprobador", Role.CLIENT_APPROVER),
        ("consultant-manager", "Responsable consultora", Role.CONSULTANT_MANAGER),
        ("consultant-valuer", "Valorador consultora", Role.CONSULTANT_VALUER),
    )

    def handle(self, *args, **options):
        service, _ = Service.objects.get_or_create(name="Servicio de demostracion")
        user_model = get_user_model()
        for username, display_name, role in self.identities:
            user, created = user_model.objects.get_or_create(
                username=username,
                defaults={
                    "first_name": display_name,
                    "is_active": True,
                },
            )
            if created:
                user.set_unusable_password()
                user.save(update_fields=("password",))
            ServiceMembership.objects.get_or_create(
                user=user,
                service=service,
                role=role,
            )
        self.stdout.write(self.style.SUCCESS("Datos ficticios preparados para desarrollo local."))
