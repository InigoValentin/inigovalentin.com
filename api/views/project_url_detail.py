from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Project, Profile
from api.serializers import ProjectURLSerializer


class ProjectURLDetail(generics.RetrieveUpdateDestroyAPIView):
    """ View for projects URL details and edition. """

    serializer_class = ProjectURLSerializer
    """ The serializer for the view. """

    authentication_classes = [APIKeyAuthentication]
    """ Authentication methods: API key. """

    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Permissions: All can read, authenticated can alter. """

    def get_queryset(self):
        """ Filter project URLs.

        Authenticated users see all, non authenticated see only visible URLs
        from visible projects. Also, the project can be filtered by id or
        permalink.

        Returns:
            [ProjectURL]: The accessible project URLs.
        """

        project_id = self.kwargs.get("project_id")
        project_permalink = self.kwargs.get("project_permalink")
        if isinstance(project_id, int):
            queryset = Project.objects.filter(id = project_id)
        elif isinstance(project_permalink, str):
            queryset = Project.objects.filter(permalink = project_permalink)
        else:
            queryset = Project.objects.none()

        # Filter projects by visibility based on authentication
        if not isinstance(self.request.user, Profile):
            queryset = queryset.filter(visible = True)

        # Filter URLs by visibility based on authentication.
        if queryset.exists():
            project = queryset.first()
            if isinstance(self.request.user, Profile):
                return project.projectURL.all()
            else:
                return project.projectURL.filter(visible = True)

        return queryset.none()

    def get_object(self):
        """ Look up project URL by it's ID.

        Returns:
            Project | None: The requested project URL.
        """

        id = self.kwargs.get("id")
        queryset = self.get_queryset()
        return queryset.get(id=int(id))
