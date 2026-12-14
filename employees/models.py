
from django.db import models
from django.contrib.auth.models import User


class EmployeeProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="employee_profile"
    )

    employee_id = models.CharField(
        max_length=20,
        unique=True
    )

    phone = models.CharField(max_length=15)

    department = models.CharField(max_length=100)

    designation = models.CharField(max_length=100)

    joining_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.employee_id
