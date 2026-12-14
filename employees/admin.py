
from django.contrib import admin
from .models import EmployeeProfile


@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'employee_id',
        'user',
        'department',
        'designation',
        'joining_date',
    )

    search_fields = (
        'employee_id',
        'user__username',
        'department',
        'designation',
    )

    list_filter = (
        'department',
        'designation',
        'joining_date',
    )
