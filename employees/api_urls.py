
from django.urls import path
from .api_views import EmployeeListAPIView

urlpatterns = [
    path('employees/', EmployeeListAPIView.as_view(), name='api_employee_list'),
]
