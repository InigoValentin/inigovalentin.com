from django.db import models
from .profile import Profile


class ProfileImage(models.Model):
    """ Model representing an images associated with a profile. """


    class Meta:
        """ Meta information for the ProfileImage model. """

        verbose_name = "Profile Image"
        """ Model name, singular form. """

        verbose_name_plural = "Profile Images"
        """ Model name, plural form. """

        ordering = ['priority']
        """ Default ordering for querysets: by priority. """

    pk = models.CompositePrimaryKey("profile", "id")
    """ Primary key, composed of profile and image id."""

    profile = models.ForeignKey(
      Profile, on_delete = models.PROTECT, related_name = 'images',
      verbose_name = "Profile", help_text = "The profile this image is associated with."
    )
    """ The profile this image is associated with. """

    id = models.IntegerField(verbose_name = "ID", help_text = "The image identifier.")
    """ The image identifier. """

    name = models.CharField(max_length = 100, verbose_name = "Name", help_text = "The image name.")
    """
    The image name.

    Used as image title or in the 'alt' attribute.
    """

    image = models.ImageField(
      verbose_name = "Image", help_text = "The image file.", upload_to = "images/profile/"
    )
    """ The image file. """

    priority = models.IntegerField(
      verbose_name = "Priority", help_text = "The priority of this image for ordering purposes."
    )
    """ The priority of this image for ordering purposes. """

    visible = models.BooleanField(
      default = True, verbose_name = "Visible", help_text = "Whether this image is visible or not."
    )
    """ Indicates whether this image is visible or not. """

    def __str__(self):
        """ Generates a string representation of the image.

        Returns:
            str: The name and path of the file.
        """
        name = ""
        if (self.name): name += self.name + " - "
        name += self.image.name
        return name