from django.apps import AppConfig


class MainConfig(AppConfig):
    """ Configuration for the main app. """

    default_auto_field = "django.db.models.BigAutoField"
    """ Default field type for model keys. """

    name = "main"
    """ The application name. """
