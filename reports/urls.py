
from django.urls import path
from . import views

urlpatterns = [
    path('', views.report_dashboard, name='report_dashboard'),

    path(
        'export/employees/',
        views.export_employee_csv,
        name='export_employee_csv'
    ),

    path(
        'export/tasks/',
        views.export_task_csv,
        name='export_task_csv'
    ),
]
