from rest_framework import serializers
from main.models import License

class LicenseSerializer(serializers.ModelSerializer):
    """ Handles the serialization of tag models. """

    class Meta:
        """ Default values for the serializer. """

        model = License
        fields = '__all__'