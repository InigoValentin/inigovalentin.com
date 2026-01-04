from django.db import models
from .profile import Profile


class ProfileText(models.Model):
    """ A model representing a piece of text assiciated to a profile. """


    class Meta:
        """ Meta information for the ProfileText model. """

        verbose_name = "Profile Text"
        """ Model name, singular form. """

        verbose_name_plural = "Profile Texts"
        """ Model name, plural form. """

        ordering = ['priority']
        """ Default ordering for querysets: by priority. """

    pk = models.CompositePrimaryKey("profile", "key")
    """ Primary key, composed of profile and text key."""

    profile = models.ForeignKey(
      Profile, on_delete = models.PROTECT, related_name = 'texts',
      verbose_name = "Texts", help_text = "The profile this text is associated with."
    )
    """ The profile this text is associated with. """

    key = models.CharField(
      max_length = 32, verbose_name = "Key", help_text = "The key identifying this text."
    )
    """ The key identifying this text. """

    content = models.TextField(
      null = False, verbose_name = "Content", help_text = "The content of the text."
    )
    """ The content of the text. """

    home_page = models.BooleanField(
      default = True, verbose_name = "Show in home page",
      help_text = "Whether this text should be shown on the home page."
    )
    """ Indicates whether this text should be shown on the home page. """

    profile_page = models.BooleanField(
      default = True, verbose_name = "Show in profile page",
      help_text = "Whether this text should be shown on the profile page."
    )
    """ Indicates whether this text should be shown on the profile page. """

    priority = models.IntegerField(
      verbose_name = "Priority",
      help_text = "The priority of this text for ordering purposes."
    )
    """ The priority of this text for ordering purposes. """

    def __str__(self):
        """ Generates a string representation of the text.

        Returns:
            str: The actual content of the text.
        """
        return self.content[:20] + ("..." if len(self.content) > 20 else "")

