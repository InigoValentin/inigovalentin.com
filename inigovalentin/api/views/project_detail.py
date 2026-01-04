from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Project, Profile
from api.serializers import ProjectSerializer


class ProjectDetail(generics.RetrieveUpdateDestroyAPIView):
    """ View for projects details and edition. """

    serializer_class = ProjectSerializer
    """ The serializer for the view. """

    authentication_classes = [APIKeyAuthentication]
    """ Authentication methods: API key. """

    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Permissions: All can read, authenticated can alter. """

    def get_queryset(self):
        """
        Filter accessible projects: authenticated users see all, non
        authenticated see only visible projects.

        Returns:
            [Profile] The accessible projects.
        """

        if isinstance(self.request.user, Profile):
            return Project.objects.all()
        return Project.objects.filter(visible = True)

    def get_object(self):
        """ Look up project by id or permalink.

        Returns:
            Profile | None: The requested project.
        """

        pk = self.kwargs.get("pk")
        permalink = self.kwargs.get("permalink")
        queryset = self.get_queryset()
        if isinstance(pk, int):
            return queryset.get(id=int(pk))
        elif isinstance(permalink, str):
            return queryset.get(permalink=permalink)