from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Project, Profile
from api.serializers import ProjectImageSerializer

class ProjectImageDetail(generics.RetrieveUpdateDestroyAPIView):
    """ View for projects image details, for GET requests. """

    serializer_class = ProjectImageSerializer
    """ The serializer for the view. """

    authentication_classes = [APIKeyAuthentication]
    """ Authentication methods: API key. """

    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Permissions: All can read, authenticated can alter. """

    def get_queryset(self):
        """Filter project images: authenticated users see all, anonymous see only visible."""

        project_id = self.kwargs.get('project_id')
        project_permalink = self.kwargs.get('project_permalink')
        if isinstance(project_id, int):
            queryset = Project.objects.filter(id = project_id)
        elif isinstance(project_permalink, str):
            queryset = Project.objects.filter(permalink = project_permalink)
        else:
            queryset = Project.objects.none()

        # Filter by visibility based on authentication
        if not isinstance(self.request.user, Profile):
            queryset = queryset.filter(visible=True)

        if queryset.exists():
            project = queryset.first()
            if isinstance(self.request.user, Profile):
                return project.projectImage.all()
            else:
                return project.projectImage.filter(visible=True)

        return queryset.none()

    def get_object(self):
        """ Look up project by id or permalink. """

        id = self.kwargs.get('id')
        queryset = self.get_queryset()
        return queryset.get(id=int(id))
