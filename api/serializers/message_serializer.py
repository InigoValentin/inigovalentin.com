from rest_framework import serializers
from main.models import Message

class MessageSerializer(serializers.ModelSerializer):
    """ Handles the serialization of message models. """

    class Meta:
        """ Default values for the serializer. """

        model = Message
        fields = '__all__'

