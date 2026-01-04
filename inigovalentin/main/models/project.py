from django.db import models
from django.urls import reverse
from .license import License
from .tag import Tag


class Project(models.Model):
    """ Project information. """


    class Meta:
        """ Meta information for the Project model. """

        verbose_name = "Project"
        """ Model name, singular form. """

        verbose_name_plural = "Projects"
        """ Model name, plural form. """

        ordering = ['priority']
        """ Default ordering for querysets: by priority. """

    id = models.AutoField(
      primary_key = True, verbose_name = "ID", help_text = "Project identifier."
    )
    """ The project identifier. """

    permalink = models.CharField(
      max_length = 64, unique = True,
      verbose_name = "Permalink", help_text = "The project permalink."
    )
    """ The project permalink. """

    name = models.CharField(
      max_length = 100, unique = True, verbose_name = "Name", help_text = "The project name."
    )
    """ The project name. """

    header = models.CharField(
      max_length = 400, verbose_name = "Header", help_text = "The project header."
    )
    """ The project header. """

    description = models.TextField(
      verbose_name = "Description", help_text = "The project description."
    )
    """ The project description. """

    comment = models.TextField(
      blank = True, null = True, verbose_name = "Comment",
      help_text = "Additional comments about the project."
    )
    """ Additional comments about the project. """

    icon = models.ImageField(
      verbose_name = "Icon", help_text = "The project icon.", upload_to = "icons/project/"
    )
    """ The project icon. """

    license = models.ForeignKey(
      License, on_delete = models.PROTECT, related_name = 'license',
      verbose_name = "License", help_text = "The project license."
    )
    """ The project license. """

    tags = models.ManyToManyField(
      Tag, related_name = 'tags', verbose_name = "Tags", help_text = "The project tags."
    )
    """ The project tags. """

    priority = models.IntegerField(
      verbose_name = "Priority", help_text = "The priority of this project for ordering purposes."
    )
    """ The priority of this project for ordering purposes. """

    visible = models.BooleanField(
      default = True, verbose_name = "Visible",
      help_text = "Whether this project is visible or not."
    )
    """ Indicates whether this project is visible or not. """

    def __str__(self):
        """ Generates a string representation of the project.

        Returns:
            str: The name of the project.
        """
        return self.name

    def get_absolute_url(self):
        """ Returns the absolute URL to access the profile instance.

        Returns:
            str: The absolute URL of the profile.
        """
        return reverse('project', args = [self.permalink])

    def get_main_image(self):
        """ Retrieves the first project image.

        Returns:
            ProjectImage: The first ProjectImage associated with the Project.
        """
        return self.projectImage.first()

    def get_images(self):
        """ Retrieves all project images.

        Returns:
            QuerySet: A queryset of all ProjectImage objects associated with the Project.
        """
        return self.projectImage.all()

