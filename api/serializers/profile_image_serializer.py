from rest_framework import serializers
from main.models import ProfileImage
from main.models.profile import Profile

class ProfileImageSerializer(serializers.ModelSerializer):
    """ Handles the serialization of profile image models. """

    class Meta:
        """ Default values for the serializer. """

        model = ProfileImage
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        """
        Overrides the initialization for the serializer.

        Used to show different fields depending on wether the user has been
        authenticated in the request.

        Args:
            args (Array): Non keyword arguments.
            kwargs (Array): Keyword arguments.
        """

        super().__init__(*args, **kwargs)
        request = self.context.get('request')
        if request and request.user and isinstance(request.user, Profile):
            pass  # Keep all fields from Meta.fields
        else:
            disallowed_fields = ['pk', 'visible']
            # Remove fields in the list
            for field in list(disallowed_fields):
                self.fields.pop(field)
