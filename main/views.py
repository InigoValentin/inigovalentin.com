from django.utils.translation import gettext
from django.shortcuts import render
from .models.project import Project
from .models.profile import Profile


def home(request):
    """ Handles requests for the home page.

    Args:
        request (HttpRequest): Received request.
    Returns:
        [HttpResponse] Renderized response.
    """
    profile = Profile.objects.first()
    projects = Project.objects.all()[:3]
    host = request.scheme + "://" + request.get_host()
    context = {
      "profile": profile,
      "projects": projects,
      "meta": {
        "host": host,
        "canonical": host,
        "site_name": profile.display_name,
        "title": profile.get_full_name() + " - " + profile.get_text("TAGLINE"),
        "description": profile.get_text("HOME_DESCRIPTION"),
        "image": host + profile.get_main_image().image.name
      }
    }
    return render(request, "main/home.html", context)


def profile(request):
    """ Handles requests for the profile page.

    Args:
        request (HttpRequest): Received request.
    Returns:
        [HttpResponse] Renderized response.
    """
    profile = Profile.objects.first()
    host = request.scheme + "://" + request.get_host()
    context = {
      "profile": profile,
      "meta": {
        "host": host + "/",
        "canonical": host + "/profile/",
        "site_name": profile.display_name,
        "title": gettext("About me") + " - " + profile.get_full_name(),
        "description": profile.get_text("PROFILE_DESCRIPTION"),
        "image": host + profile.get_main_image().image.name
      }
    }
    return render(request, "main/profile.html", context)


def projects(request):
    """ Handles requests for the project list page.

    Args:
        request (HttpRequest): Received request.
    Returns:
        [HttpResponse] Renderized response.
    """
    profile = Profile.objects.first()
    projects = Project.objects.all()
    host = request.scheme + "://" + request.get_host()
    context = {
      "profile": profile,
      "projects": projects,
      "meta": {
        "host": host,
        "canonical": host + "/projects/",
        "site_name": profile.display_name,
        "title": gettext("Projects") + " - " + profile.get_full_name(),
        "description": profile.get_text("PROJECTS_DESCRIPTION"),
        "image": host + profile.get_main_image().image.name
      }
    }
    return render(request, "main/projects.html", context)

def project(request, pk):
    """ Handles requests for the project detail page.

    Args:
        request (HttpRequest): Received request.
        pk (str): Project permalink.
    Returns:
        [HttpResponse] Renderized response.
    """
    profile = Profile.objects.first()
    project = Project.objects.get(permalink = pk)
    host = request.scheme + "://" + request.get_host()
    context = {
      "profile": profile,
      "project": project,
      "meta": {
        "host": host,
        "canonical": host + "/projects/" + pk,
        "site_name": profile.display_name,
        "title": project.name + " - " + profile.get_full_name(),
        "description": project.header,
        "image": host + project.icon.name
      }
    }
    return render(request, "main/project.html", context)