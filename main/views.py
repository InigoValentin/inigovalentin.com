from django.shortcuts import render
from main.models.social import Social
from main.models.project import Project
from main.models.profile import Profile

def home(request):
    socials = Social.objects.all().order_by('priority')
    projects = Project.objects.all().order_by('priority')[:3]
    profile = Profile.objects.first()
    context = {
        "profile": profile,
        "socials": socials,
        "projects": projects
    }
    return render(request, "main/home.html", context)

def project(request, pk):
    project = Project.objects.get(permalink=pk)
    context = {"project": project}
    return render(request, "main/project.html", context)