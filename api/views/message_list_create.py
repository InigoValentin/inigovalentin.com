from rest_framework import generics, permissions
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.exceptions import AuthenticationFailed, PermissionDenied
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Project, Profile, Message
from api.serializers.message_serializer import MessageSerializer

class MessageListCreate(generics.ListCreateAPIView):
    """ View for messages, for GET and POST requests. """

    queryset = Message.objects.all()
    """ The queryset for the view. """

    serializer_class = MessageSerializer
    """ The serializer for the view. """

    authentication_classes = [APIKeyAuthentication]
    """ Authentication methods: API key. """

    def get_permissions(self):
        """
        Return permissions depending on the request method.

        - Safe methods (GET/HEAD/OPTIONS): require authentication, so only the
          user can read their messages
        - POST method dont require authentication, anyone can send messages.
        - Other methods are, as of now, disabled.
        """

        auth = APIKeyAuthentication()
        try:
            auth_result = auth.authenticate(self.request)   # returns (user, auth) or None
        except AuthenticationFailed as e:
            raise e
        if auth_result is not None:
            return [AllowAny()]
        else:
            if self.request and self.request.method in permissions.SAFE_METHODS:
                raise PermissionDenied("Authentication required")
            else:
                return [AllowAny()]
