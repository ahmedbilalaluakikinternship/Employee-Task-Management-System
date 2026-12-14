
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import EmployeeProfile


class EmployeeCreationForm(forms.Form):

    username = forms.CharField(max_length=150)
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField()

    password = forms.CharField(
        widget=forms.PasswordInput,
        validators=[validate_password]
    )


class EmployeeUpdateForm(forms.Form):

    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField()

    employee_id = forms.CharField(max_length=20)
    phone = forms.CharField(max_length=15)
    department = forms.CharField(max_length=100)
    designation = forms.CharField(max_length=100)

    def __init__(self, *args, employee=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.employee = employee

    def clean_employee_id(self):
        employee_id = self.cleaned_data['employee_id']

        existing = EmployeeProfile.objects.filter(
            employee_id=employee_id
        )

        if self.employee:
            existing = existing.exclude(pk=self.employee.pk)

        if existing.exists():
            raise ValidationError("This Employee ID already exists.")

        return employee_id


    employee_id = forms.CharField(max_length=20)
    phone = forms.CharField(max_length=15)
    department = forms.CharField(max_length=100)
    designation = forms.CharField(max_length=100)

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username=username).exists():
            raise ValidationError("This username already exists.")

        return username

    def clean_employee_id(self):
        employee_id = self.cleaned_data['employee_id']

        if EmployeeProfile.objects.filter(employee_id=employee_id).exists():
            raise ValidationError("This Employee ID already exists.")

        return employee_id
