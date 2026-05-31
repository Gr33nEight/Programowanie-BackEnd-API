from django.apps import AppConfig
from .jwt_keys import generate_keys_if_needed

class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api'

    def ready(self):
        import api.signals

        generate_keys_if_needed()


