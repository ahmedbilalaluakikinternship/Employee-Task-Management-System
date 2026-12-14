from django.contrib import admin
from .models import Project, ProjectMembership


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'project_name',
        'status',
        'start_date',
        'end_date',
        'created_by',
        'created_at',
    )
    search_fields = ('project_name', 'description')
    list_filter = ('status', 'start_date', 'created_at')
    ordering = ('-created_at',)


@admin.register(ProjectMembership)
class ProjectMembershipAdmin(admin.ModelAdmin):
    list_display = ('id', 'project', 'employee', 'assigned_at')
    search_fields = (
        'project__project_name',
        'employee__employee_id',
        'employee__user__username',
    )
    list_filter = ('project', 'assigned_at')