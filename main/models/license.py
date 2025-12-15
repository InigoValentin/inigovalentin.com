from django.db import models


class License(models.Model):
    """ License information for projects. """


    class Meta:
        """ Meta information for the Social model. """

        verbose_name = "License"
        """ Model name, singular form. """

        verbose_name_plural = "Licenses"
        """ Model name, plural form. """

        ordering = ['id']
        """ Default ordering for querysets: by id. """

    id = models.IntegerField(
      primary_key = True, verbose_name = "ID", help_text = "License identifier"
    )
    """ The license identifier. """

    name = models.CharField(
      max_length = 32, unique = True, verbose_name = "Name", help_text = "License name"
    )
    """ The license name. """

    description = models.TextField(
      blank = True, null = True, max_length = 100, verbose_name = "Description",
      help_text = "Short description of the license"
    )
    """ A short description of the license. """

    icon = models.ImageField(
      verbose_name = "Icon", help_text = "The license logo", upload_to = "icons/license/"
    )
    """ The license logo. """

    url = models.TextField(verbose_name = "URL", help_text = "The license URL")
    """ The license URL. """

    def __str__(self):
        """ Generates a string representation of the license.

        Returns:
            str: The license name.
        """
        return self.name