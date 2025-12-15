from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Tag
from api.serializers import TagSerializer


class TagDetail(generics.RetrieveUpdateDestroyAPIView):
    """ View for tag details and edition. """

    queryset = Tag.objects.all()
    """ The query. """

    serializer_class = TagSerializer
    """ The serializer for the view. """

    authentication_classes = [APIKeyAuthentication]
    """ Authentication methods: API key. """

    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Permissions: All can read, authenticated can alter. """
