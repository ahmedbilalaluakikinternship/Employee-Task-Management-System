
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'project',
        'assigned_to',
        'assigned_by',
        'priority',
        'status',
        'deadline',
    )

    search_fields = (
        'title',
        'project__project_name',
        'assigned_to__employee_id',
        'assigned_to__user__username',
    )

    list_filter = (
        'status',
        'priority',
        'deadline',
    )

    ordering = ('-created_at',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ('Task Information', {
            'fields': (
                'title',
                'description',
                'project',
                'assigned_to',
                'assigned_by',
            )
        }),
        ('Task Management', {
            'fields': (
                'priority',
                'status',
                'deadline',
                'admin_feedback',
            )
        }),
        ('Timestamps', {
            'fields': (
                'created_at',
                'updated_at',
            )
        }),
    )
