from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
from rest_framework.exceptions import AuthenticationFailed, PermissionDenied, MethodNotAllowed
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Profile
from api.serializers import ProfileSerializer

class ProfileDetail(generics.RetrieveUpdateDestroyAPIView):
    """ View for profile details, for GET requests. """

    queryset = Profile.objects.first()
    """ The set of profile that are accessible (the first one). """

    serializer_class = ProfileSerializer
    """ The serializer for the view. """

    authentication_classes = [APIKeyAuthentication]
    """ Authentication methods: API key. """

    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Permissions: All can read, authenticated can alter. """

    def get_object(self):
        """ Overriden to be able to not use lookup_field. """

        return self.queryset

    def get_permissions(self):
        """
        Return permissions depending on the request method.

        - POST and DELETE methods are always disabled, only one profile can
          exist and they can't be created or deleted.
        - HEAD, OPTIONS methods are always allowed, they don't return data
        - GET, PUT, PATCH, DELETE require authentication.
        """

        if self.request and self.request.method in ["GET", "HEAD", "OPTIONS"]:
            # Safe methods are always allowed.
            return [AllowAny()]
        elif self.request and self.request.method in ["POST", "DELETE"]:
            # POST and DELETE are always disabled.
            raise MethodNotAllowed(self.request.method)

        # Any othe method (PUT, PATCH) require authentication
        auth = APIKeyAuthentication()
        try:
            auth_result = auth.authenticate(self.request)
        except AuthenticationFailed as e:
            raise AuthenticationFailed("Invalid API key")
        if auth_result is not None:
            return [AllowAny()]
        else:
            raise PermissionDenied("Authentication required")

