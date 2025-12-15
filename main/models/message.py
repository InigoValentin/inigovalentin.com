from django.db import models


class Message(models.Model):
    """ A message sent from the website. """


    class Meta:
        """ Meta information for the Message model. """

        verbose_name = "Message"
        """ Model name, singular form. """

        verbose_name_plural = "Messages"
        """ Model name, plural form. """

        ordering = ['sent']
        """ Default ordering for querysets: by id. """

    id = models.AutoField(primary_key = True, verbose_name = "ID", help_text = "Message identifier")
    """ The message identifier. """

    sent = models.DateTimeField(
      auto_now_add = True, verbose_name = "Sent", help_text = "Sent date and time"
    )
    """ The moment the message was sent """

    name = models.TextField(max_length = 120, verbose_name = "Sender", help_text = "Sender's name")
    """ The sender's name. """

    email = models.EmailField(verbose_name = "eMail", help_text = "Sendes's email")
    """ The sender's email address. """

    text = models.TextField(
      max_length = 4000, verbose_name = "Text", help_text = "Contents of the message"
    )
    """ A contents of the meessage. """

    lang = models.CharField(
      max_length = 2, blank = True, verbose_name = "Language",
      help_text = "Message language (orientative)"
    )
    """ The mesage language. """


    def __str__(self):
        """ Generates a string representation of the message.

        Returns:
            str: The license name.
        """
        str = "[" + self.name + "][" + self.sent.strftime('%Y-%m-%d %H:%M:%S') + "] "
        if len(self.text) > 40:
            str += self.text[0:30]
        else:
            str += self.text
        return str

    def short_text(self):
        """ Generated a shortened version of the message contents.

        The maximum length will be 30 characters.

        Returns:
            str: The shortened text.
        """
        if len(self.text) > 30:
            return self.text[0:25] + "..."
        else:
            return self.text

    short_text.short_description = "Content"
    """ Description for the short_text method. """