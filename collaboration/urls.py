from django.urls import path
from . import views

urlpatterns = [
    path('', views.workspace_list, name='workspace_list'),
    path('<int:pk>/', views.workspace_detail, name='workspace_detail'),
]