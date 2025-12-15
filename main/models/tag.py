from django.db import models

class Tag(models.Model):
    """ Tag information for projects. """

    class Meta:
        """ Meta information for the Tag model. """

        verbose_name = "Tag"
        """ Model name, singular form. """

        verbose_name_plural = "Tags"
        """ Model name, plural form. """

        ordering = ['id']
        """ Default ordering for querysets: by ID. """

    id = models.IntegerField(primary_key = True, verbose_name = "ID", help_text = "Tag identifier.")
    """ The tag identifier. """

    name = models.CharField(max_length = 100, unique = True, verbose_name = "Name", help_text = "The tag name.")
    """ The tag name. """

    description = models.TextField(blank = True, null = True, verbose_name = "Description", help_text = "The tag description.")
    """ The tag description. """

    icon = models.ImageField(verbose_name = "Icon", help_text = "The tag icon.", upload_to = "icons/tag/")
    """ The tag icon. """

    def __str__(self):
        """
        Generates a string representation of the project.

        Returns:
            str: The name of the tag.
        """
        return self.name

    def get_class_name(self):
        """ Generates an HTML class name based on the tag name. """
        return self.name.replace(" ", "").replace("+", "p").lower()