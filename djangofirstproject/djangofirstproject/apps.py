from django.apps import AppConfig


class DjangofirstprojectConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'djangofirstproject'
    
    def ready(self):
        import djangofirstproject.models  # Import signals
