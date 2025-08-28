from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    # URLs existantes...
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('projects/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('projects/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),
    path('projects/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),
    path('projects/<int:pk>/add-task/', views.TaskCreateView.as_view(), name='add_task'),
    path('projects/task/<int:pk>/edit/', views.TaskUpdateView.as_view(), name='edit_task'),
    path('projects/task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='delete_task'),
    path('projects/request/', views.request_project_creation, name='request_project_creation'),
    path('projects/requests/', views.pending_project_requests, name='pending_project_requests'),
    path('projects/requests/<int:request_id>/review/', views.review_project_request, name='review_project_request'),
    
    # URLs pour la gestion des idées
    path('ideas/', views.IdeaListView.as_view(), name='idea_list'),
    path('ideas/new/', views.IdeaCreateView.as_view(), name='idea_create'),
    path('ideas/<int:pk>/', views.IdeaDetailView.as_view(), name='idea_detail'),
    path('ideas/<int:pk>/update/', views.IdeaUpdateView.as_view(), name='idea_update'),
    path('ideas/<int:pk>/delete/', views.IdeaDeleteView.as_view(), name='idea_delete'),
    path('ideas/<int:pk>/review/', views.review_idea, name='idea_review'),
    
    # Autres URLs...
    path('my-projects/', views.MyProjectsView.as_view(), name='my_projects'),
    path('projects/<int:project_id>/chat/', views.ProjectChatView.as_view(), name='project_chat'),
    path('api/<int:project_id>/send-message/', views.send_message, name='send_message'),
    path('api/<int:project_id>/get-messages/', views.get_messages, name='get_messages'),
]
