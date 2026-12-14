
from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),

    path('add/', views.task_add, name='task_add'),

    path('detail/<int:pk>/', views.task_detail, name='task_detail'),

    path('edit/<int:pk>/', views.task_edit, name='task_edit'),

    path('delete/<int:pk>/', views.task_delete, name='task_delete'),

    path(
        'update-status/<int:pk>/',
        views.update_task_status,
        name='update_task_status'
    ),
    path(
    'approve/<int:pk>/',
    views.approve_task,
    name='approve_task'
),

path(
    'request-revision/<int:pk>/',
    views.request_task_revision,
    name='request_task_revision'
),
]
