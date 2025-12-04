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

def projects(request):
    socials = Social.objects.all().order_by('priority')
    profile = Profile.objects.first()
    projects = Project.objects.all().order_by('priority')
    context = {
        "profile": profile,
        "socials": socials,
        "projects": projects
    }
    return render(request, "main/projects.html", context)

def project(request, pk):
    socials = Social.objects.all().order_by('priority')
    profile = Profile.objects.first()
    project = Project.objects.get(permalink=pk)
    context = {
        "profile": profile,
        "socials": socials,
        "project": project
    }
    return render(request, "main/project.html", context)