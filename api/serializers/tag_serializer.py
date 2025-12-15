from rest_framework import serializers
from main.models import Tag

class TagSerializer(serializers.ModelSerializer):
    """ Handles the serialization of tag models. """

    class Meta:
        """ Default values for the serializer. """

        model = Tag
        fields = '__all__'