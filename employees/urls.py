
from django.urls import path
from django.shortcuts import render
from employees import views

urlpatterns = [
    path('', views.employee_list, name='employee_list'),

    path('add/', views.employee_add, name='employee_add'),

    path('detail/<int:pk>/', views.employee_detail, name='employee_detail'),

    path('edit/<int:pk>/', views.employee_edit, name='employee_edit'),
    
    path('delete/<int:pk>/', views.employee_delete, name='employee_delete'),
]
