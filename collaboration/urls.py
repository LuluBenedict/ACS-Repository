from django.urls import path
from . import views

urlpatterns = [
    path('', views.workspace_list, name='workspace_list'),
    path('create/', views.create_workspace, name='create_workspace'),
    path('<int:pk>/', views.workspace_detail, name='workspace_detail'),
    path('<int:pk>/upload/', views.upload_document, name='upload_document'),
    path('<int:pk>/invite/', views.invite_member, name='invite_member'),
    path('<int:workspace_id>/comments/<int:document_id>/', views.add_comment, name='add_comment'),
    path('<int:workspace_id>/comments/<int:document_id>/<int:comment_id>/delete/', views.delete_comment, name='delete_comment'),
]