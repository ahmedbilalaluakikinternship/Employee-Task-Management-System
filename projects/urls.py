
from django.urls import path
from . import views

urlpatterns = [
    path('', views.project_list, name='project_list'),

    path('add/', views.project_add, name='project_add'),

    path('detail/<int:pk>/', views.project_detail, name='project_detail'),

    path('edit/<int:pk>/', views.project_edit, name='project_edit'),
    
    path('delete/<int:pk>/', views.project_delete, name='project_delete'),
]
