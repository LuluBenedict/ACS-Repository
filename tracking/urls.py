from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create/', views.create_milestone, name='create_milestone'),
    path('<int:pk>/update/', views.update_milestone_status, name='update_milestone'),
    path('<int:pk>/delete/', views.delete_milestone, name='delete_milestone'),
    # Report URLs
    path('report/', views.generate_report_html, name='report_html'),
    path('report/csv/', views.generate_report_csv, name='report_csv'),
    path('report/json/', views.generate_report_json, name='report_json'),
]