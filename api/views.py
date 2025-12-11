from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django.contrib.auth.models import AnonymousUser
from inigovalentin_com.middleware.authentication import APIKeyAuthentication
from main.models import Project, Profile
from .serializers import ProjectSerializer

class ProjectListCreate(generics.ListCreateAPIView):
    serializer_class = ProjectSerializer
    authentication_classes = [APIKeyAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        """Filter projects: authenticated users see all, anonymous see only visible."""
        print("REQ USER: " + str(self.request.user))
        #if self.request.user != None and self.request.user.is_anonymous == False:
        if isinstance(self.request.user, Profile):
            return Project.objects.all()
        return Project.objects.filter(visible=True)

class ProjectDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Filter projects: authenticated users see all, anonymous see only visible."""
        if self.request.user.is_authenticated:
            return Project.objects.all()
        return Project.objects.filter(visible=True)