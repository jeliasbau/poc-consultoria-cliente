from drf_spectacular.extensions import OpenApiAuthenticationExtension


class DemoHeaderAuthenticationScheme(OpenApiAuthenticationExtension):
    target_class = "workflow.authentication.DemoHeaderAuthentication"
    name = "DemoHeaderAuth"

    def get_security_definition(self, auto_schema):
        return {
            "type": "apiKey",
            "in": "header",
            "name": "X-Demo-User",
        }
