from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.exceptions import AuthenticationFailed, PermissionDenied
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Message
from api.serializers.message_serializer import MessageSerializer


class MessageDetail(generics.RetrieveUpdateDestroyAPIView):
    """ View for message details and edition. """

    queryset = Message.objects.all()
    """ The set of messages that are accessible (all of them). """

    serializer_class = MessageSerializer
    """ The serializer for the view. """

    def get_permissions(self):
        """ Checks permissions depending on the request method.

        - POST method dont require authentication, anyone can send messages.
        - HEAD, OPTIONS methods are always allowed, they don"t return data
        - GET, PUT, PATCH, DELETE require authentication.

        Returns:
            []: List of effective permissions

        Raises:
            AuthenticationFailed: If API key authentication failed.
            PermissionDenied: Insufficient permissions for the operation.

        """

        # Any user can POST. Also, HEAD and OPTIONS are safe.
        if self.request and self.request.method in ["POST", "HEAD", "OPTIONS"]:
            return [AllowAny()]
        # Any other (GET, PUT, DELETE and PATCH) require authentication.
        auth = APIKeyAuthentication()
        try:
            auth_result = auth.authenticate(self.request)
        except AuthenticationFailed as e:
            raise AuthenticationFailed("Invalid API key")
        if auth_result is not None:
            return [AllowAny()]
        else:
            raise PermissionDenied("Authentication required")