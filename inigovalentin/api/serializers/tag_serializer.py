from rest_framework import serializers
from main.models import Tag


class TagSerializer(serializers.ModelSerializer):
    """ Handles the serialization of tag models. """


    class Meta:
        """ Default values for the serializer. """

        model = Tag
        """ The model consumed by the serializer. """

        fields = '__all__'
        """ Model fields to include (all of them). """