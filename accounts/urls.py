
from django.urls import path
from accounts import views

urlpatterns = [
    path('', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),
]
