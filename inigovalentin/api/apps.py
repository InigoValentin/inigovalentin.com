from django.apps import AppConfig


class ApiConfig(AppConfig):
    """ Configuration for the API app. """

    default_auto_field = "django.db.models.BigAutoField"
    """ Default field type for model keys. """

    name = "api"
    """ The application name. """
