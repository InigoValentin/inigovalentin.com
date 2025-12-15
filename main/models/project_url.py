from django.db import models
from .project import Project


class ProjectURL(models.Model):
    """ Project URL information. """


    class Meta:
        """ Meta information for the ProjectImage model. """

        verbose_name = "Project URL"
        """ Model name, singular form. """

        verbose_name_plural = "Project URLs"
        """ Model name, plural form. """

        ordering = ['priority']
        """ Default ordering for querysets: by priority. """

    pk = models.CompositePrimaryKey("project", "id")
    """ Primary key, composed of project and URL id."""

    project = models.ForeignKey(
      Project, on_delete = models.PROTECT, related_name = 'urls',
      verbose_name = "URLs", help_text = "The project this URL is associated with."
    )
    """ The project this URL is associated with. """

    id = models.IntegerField(verbose_name = "ID", help_text = "The URL identifier.")
    """ The URL identifier. """

    name = models.CharField(max_length = 100, verbose_name = "Name", help_text = "The URL name.")
    """ The URL name. """

    description = models.TextField(
      blank = True, null = True, verbose_name = "Description", help_text = "The URL description."
    )
    """ The URL description. """

    icon = models.ImageField(
      verbose_name = "Icon", help_text = "The URL icon.", upload_to = "icons/social/"
    )
    """ The URL icon. """

    url = models.TextField(verbose_name = "URL", help_text = "The URL.")
    """ The URL. """

    description = models.TextField(
      blank = True, null = True, verbose_name = "Description", help_text = "The URL description."
    )
    """ The URL description. """

    priority = models.IntegerField(
      verbose_name = "Priority", help_text = "The priority of this URL for ordering purposes."
    )
    """ The priority of this URL for ordering purposes. """

    visible = models.BooleanField(
      default = True, verbose_name = "Visible", help_text = "Whether this URL is visible or not."
    )
    """ Indicates whether this URL is visible or not. """

    def __str__(self):
        """ Generates a string representation of the link.

        Returns:
            str: The name and the url.
        """
        return self.name + " [" + self.url + "]"