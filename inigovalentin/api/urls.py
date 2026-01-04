from django.urls import path
from api.views import \
  ProjectListCreate, ProjectDetail, ProjectImageListCreate, ProjectImageDetail, \
  ProjectURLListCreate, ProjectURLDetail, MessageListCreate, MessageDetail, \
  TagListCreate, TagDetail, LicenseListCreate, LicenseDetail, ProfileDetail


urlpatterns = [
    path("tags/", TagListCreate.as_view(), name="tag-list"),
    path("tags/<int:pk>/", TagDetail.as_view(), name="tag-details"),
    path("licenses/", LicenseListCreate.as_view(), name="tag-list"),
    path("licenses/<int:pk>/", LicenseDetail.as_view(), name="tag-details"),
    path("projects/", ProjectListCreate.as_view(), name="project-list"),
    path("projects/<int:pk>/", ProjectDetail.as_view(), name="project-detail"),
    path("projects/<str:permalink>/", ProjectDetail.as_view(), name="project-detail"),
    path(
      "projects/<int:project_id>/images/",
      ProjectImageListCreate.as_view(), name="project-image-list"
    ),
    path(
      "projects/<str:project_permalink>/images/",
      ProjectImageListCreate.as_view(), name="project-image-list"
    ),
    path(
      "projects/<int:project_id>/images/<int:id>/",
      ProjectImageDetail.as_view(), name="project-image-detail"
    ),
    path(
      "projects/<str:project_permalink>/images/<int:id>/",
      ProjectImageDetail.as_view(), name="project-image-detail"
    ),
    path(
      "projects/<int:project_id>/urls/",
      ProjectURLListCreate.as_view(), name="project-url-list"
    ),
    path(
      "projects/<str:project_permalink>/urls/",
      ProjectURLListCreate.as_view(), name="project-url-list"
    ),
    path(
      "projects/<int:project_id>/urls/<int:id>/",
      ProjectURLDetail.as_view(), name="project-url-detail"
    ),
    path(
      "projects/<str:project_permalink>/urls/<int:id>/",
      ProjectURLDetail.as_view(), name="project-url-detail"
    ),
    path("messages/", MessageListCreate.as_view(), name="message-list"),
    path("messages/<int:pk>", MessageDetail.as_view(), name="message-list"),
    path("profile/", ProfileDetail.as_view(), name="profile-detail"),
]
""" API endpoints. """
