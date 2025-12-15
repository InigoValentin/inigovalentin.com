from django.db import models
from .project import Project


class ProjectImage(models.Model):
    """ Project image information. """


    class Meta:
        """ Meta information for the ProjectImage model. """

        verbose_name = "Project Image"
        """ Model name, singular form. """

        verbose_name_plural = "Project Images"
        """ Model name, plural form. """

        ordering = ['priority']
        """ Default ordering for querysets: by priority. """

    pk = models.CompositePrimaryKey("project", "id")
    """ Primary key, composed of project and image id."""

    project = models.ForeignKey(
      Project, on_delete = models.PROTECT, related_name = 'images', verbose_name = "Images",
      help_text = "The project this image is associated with."
    )
    """ The project this image is associated with. """

    id = models.IntegerField(verbose_name = "ID", help_text = "The image identifier.")
    """ The image identifier. """

    name = models.CharField(max_length = 100, verbose_name = "Name", help_text = "The image name.")
    """ The image name.

    Used as image title or in the 'alt' attribute.
    """

    description = models.TextField(
      blank = True, null = True, verbose_name = "Description",
      help_text = "The image description."
    )
    """ The image description. """

    image = models.FileField(
      verbose_name = "Image", help_text = "The image file.", upload_to = "images/projects/"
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