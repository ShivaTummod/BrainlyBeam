from django.apps import AppConfig


class ShadowAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'shadow_app'
