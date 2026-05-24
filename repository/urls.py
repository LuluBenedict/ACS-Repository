from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_datasets, name='dataset_list'),  # lazima iwe 'list_datasets'
    path('upload/', views.upload_dataset, name='dataset_upload'),
    path('<int:pk>/', views.dataset_detail, name='dataset_detail'),
    path('<int:pk>/download/', views.download_dataset, name='dataset_download'),
]