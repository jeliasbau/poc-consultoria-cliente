from django.apps import AppConfig
from importlib import import_module


class WorkflowConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'workflow'

    def ready(self):
        import_module("workflow.schema")
