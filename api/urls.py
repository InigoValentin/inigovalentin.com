from django.urls import path
from api.views import ProjectListCreate, ProjectDetail, ProjectImageListCreate, ProjectImageDetail, MessageListCreate

urlpatterns = [
    path('projects/', ProjectListCreate.as_view(), name='project-list'),
    path('projects/<int:pk>/', ProjectDetail.as_view(), name='project-detail'),
    path('projects/<str:permalink>/', ProjectDetail.as_view(), name='project-detail'),
    path('projects/<int:project_id>/images/', ProjectImageListCreate.as_view(), name='project-image-list'),
    path('projects/<str:project_permalink>/images/', ProjectImageListCreate.as_view(), name='project-image-list'),
    path('projects/<int:project_id>/images/<int:id>/', ProjectImageDetail.as_view(), name='project-image-detail'),
    path('projects/<str:project_permalink>/images/<int:id>/', ProjectImageDetail.as_view(), name='project-image-detail'),
    path('messages/', MessageListCreate.as_view(), name='message-list'),
]
