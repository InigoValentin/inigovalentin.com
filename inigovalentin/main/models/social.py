from django.db import models
from .profile import Profile

class Social(models.Model):
    """ Model representing a social media link for a profile. """

    class Meta:
        """ Meta information for the Social model. """

        verbose_name = "Social Link"
        """ Model name, singular form. """

        verbose_name_plural = "Social Links"
        """ Model name, plural form. """

        ordering = ['priority']
        """ Default ordering for querysets: by priority. """

    pk = models.CompositePrimaryKey("profile", "id")
    """ Primary key, composed of profile and social id."""

    profile = models.ForeignKey(
      Profile, on_delete = models.PROTECT, related_name = 'socials',
      verbose_name = "Socials", help_text = "The profile this social link is associated with."
    )
    """ The profile this social link is associated with. """

    id = models.IntegerField(verbose_name = "ID", help_text = "The social link identifier.")
    """ The social link identifier. """

    name = models.CharField(
      max_length = 64, verbose_name = "Name", help_text = "The social media site name."
    )
    """ The social media site name. """

    description = models.TextField(
      null = True, blank = True, max_length = 100,
      verbose_name = "Description", help_text = "The social media link description."
    )
    """ The social media link description. """

    icon = models.ImageField(
      verbose_name = "Icon", help_text = "The social media site icon", upload_to = "icons/social/"
    )
    """ The social media site icon. """

    url = models.TextField(
      verbose_name = "URL", help_text = "The social media link URL."
    )
    """ The social media link URL. """

    priority = models.IntegerField(
      verbose_name = "Priority",
      help_text = "The priority of this social link for ordering purposes."
    )
    """ The priority of this social link for ordering purposes. """

    def __str__(self):
        """ Generates a string representation of the link.

        Returns:
            str: The name and the url.
        """
        return self.name + " [" + self.url + "]"