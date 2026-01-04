from django.db import models
from datetime import datetime
from django.urls import reverse


class Profile(models.Model):
    """ User profile information. """


    class Meta:
        """ Meta information for the Profile model. """

        verbose_name = "Profile"
        """ Model name, singular form. """

        verbose_name_plural = "Profiles"
        """ Model name, plural form. """

        ordering = ['id']
        """ Default ordering for querysets: by id. """

    id = models.AutoField(primary_key = True, verbose_name = "ID", help_text = "User identifier")
    """ The user identifier. """

    first_name = models.CharField(
      max_length = 32, verbose_name = "First Name", help_text = "User first name"
    )
    """ The user first name. """

    last_name = models.CharField(
      blank = True, null = True, max_length = 32,
      verbose_name = "Last Name", help_text = "User last name"
    )
    """ The user last name.
    It may be empty if the user prefers not to share it.
    """

    display_name = models.CharField(
      max_length = 64, verbose_name = "Display Name", help_text = "User display name"
    )
    """
    The user display name.
    Used in the website header and other places, it can be different from the
    user real name.
    """

    email = models.EmailField(
      blank = True, null = True, verbose_name = "Email", help_text = "User email address"
    )
    """
    The user email address.
    Used to send notifications to the user, it may be empty if the user
    prefers not to share it.
    """

    date = models.DateTimeField(
      default = datetime.now, verbose_name = "Date", help_text = "Profile creation date"
    )
    """ The profile creation date. """

    api_key = models.CharField(
      blank = True, max_length = 40, unique = True
    )
    """ The users API key. """

    def get_absolute_url(self):
        """ Returns the absolute URL to access the profile instance.

        Returns:
            str: The absolute URL of the profile.
        """
        return reverse('profile')

    def __str__(self):
        """ Generates a string representation of the Profile object.

        Returns:
            str: A string combining the first name, last name (if available),
            and display name.
        """
        name = self.first_name;
        if self.last_name: name += " " + self.last_name
        name += " - " + self.display_name;
        return name

    def is_active(self):
        """ Checks if the profile is the one active

        Being active means having the ID 1

        Returns:
            bool: True if the profile is active, false otherwise.

        """
        return self.id == 1

    is_active.short_description = "Active"
    """ Short description for the is_active method. """

    def get_main_image(self):
        """ Retrieves the first profile image.

        Returns:
            ProfileImage | None: The first ProfileImage associated with the
            Profile.
        """
        return self.images.first()

    def get_images(self):
        """ Retrieves all profile images.

        Returns:
            [ProfileImage]: A queryset of all ProfileImage objects associated
            with the Profile.
        """
        return self.profileImage.all()

    def get_socials(self):
        """ Retrieves all social links associated to the profile.

        Returns:
            [Social]: A queryset of all Social objects associated with the
            Profile.
        """
        return self.socials.all()

    def get_text(self, key):
        """ Retrieves an arbitrary profile text entry.

        Args:
            key (str): The key identifying the profile text entry.

        Returns:
            str: The requested text or an empty string if it doesn't exist.
        """
        text = self.texts.filter(key = key).order_by('priority').first()
        if text: return text.content
        else: return ''

    def get_texts(self, home_page = False, profile_page = False):
        """ Retrieves profile text entries based on their visibility settings.

        Args:
            homePage (bool): If True, filters texts to those marked for home
            page display.
            profilePage (bool): If True, filters texts to those marked for
            profile page display.

        Returns:
            [ProfileText]]: A list of text matching the visibility criteria.
        """
        texts = self.profileText.all()
        if home_page:
            texts = texts.filter(home_page = True)
        if profile_page:
            texts = texts.filter(profile_page = True)
        return texts.order_by('priority')

    def get_full_name(self):
        """ Returns the full name of the user. """
        if self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.first_name

    get_full_name.short_description = "Full name"
    """ Short description for the get_full_name method. """

    def get_year(self):
        """ Returns the year of the profile creation date. """
        return self.date.year

    def get_copyright(self):
        """ Returns the copyright string for the profile. """
        return "Copyright {} {} - {}".format(
                self.get_full_name(), self.get_year(), datetime.now().year
        )
