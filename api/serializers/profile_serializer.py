from rest_framework import serializers
from main.models import Profile
from .profile_text_serializer import ProfileTextSerializer
from .profile_image_serializer import ProfileImageSerializer

class ProfileSerializer(serializers.ModelSerializer):
    """ Handles the serialization of profile models. """

    class Meta:
        """ Default values for the serializer. """

        model = Profile
        fields = '__all__'

    texts = ProfileTextSerializer(source='profileText', many=True, read_only=True)
    """ Include the profile texts. """

    images = ProfileImageSerializer(source='profileImage', many=True, read_only=True)
    """ Include the profile images. """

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
            disallowed_fields = ['id', 'email', 'date', 'api_key',]
            # Remove fields in the list
            for field in list(disallowed_fields):
                self.fields.pop(field)
