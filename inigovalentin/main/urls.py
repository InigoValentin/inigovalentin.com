from django.urls import path
from main import views

urlpatterns = [
    path("", views.home, name = "main"),
    path("profile/", views.profile, name = "profile"),
    path("projects/", views.projects, name = "projects"),
    path("projects/<str:pk>/", views.project, name = "project"),
]
""" URLs for the main app. """