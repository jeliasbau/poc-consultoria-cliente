from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from .models import ServiceMembership


class DemoHeaderAuthentication(BaseAuthentication):
    def authenticate_header(self, request):
        return "Demo"

    def authenticate(self, request):
        if not settings.DEMO_AUTH_ENABLED:
            return None

        username = request.headers.get("X-Demo-User")
        if not username:
            return None

        user_model = get_user_model()
        try:
            user = user_model.objects.get(username=username, is_active=True)
        except user_model.DoesNotExist as exc:
            raise AuthenticationFailed("Identidad de demostracion desconocida.") from exc

        if not ServiceMembership.objects.filter(user=user).exists():
            raise AuthenticationFailed("La identidad no tiene permisos de servicio.")

        return user, None
