from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import License
from api.serializers import LicenseSerializer


class LicenseDetail(generics.RetrieveUpdateDestroyAPIView):
    """ View for license details vied and edition. """

    queryset = License.objects.all()
    """ The set of licenses that are accessible (all of them). """

    serializer_class = LicenseSerializer
    """ The serializer for the view. """

    authentication_classes = [APIKeyAuthentication]
    """ Authentication methods: API key. """

    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Permissions: All can read, authenticated can alter. """
