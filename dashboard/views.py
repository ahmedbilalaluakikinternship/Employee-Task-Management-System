from django.shortcuts import render
from django.contrib.auth.decorators import login_required,user_passes_test
from django.utils import timezone

from employees.models import EmployeeProfile
from projects.models import Project
from tasks.models import Task
from django.utils import timezone


@user_passes_test(lambda user: user.is_staff)
def admin_dashboard(request):

    # Only Admin can access this dashboard
    if not request.user.is_staff:
        return employee_dashboard(request)

    # Employee Statistics
    total_employees = EmployeeProfile.objects.count()

    # Project Statistics
    total_projects = Project.objects.count()
    active_projects = Project.objects.filter(status='Active').count()
    completed_projects = Project.objects.filter(status='Completed').count()
    hold_projects = Project.objects.filter(status='On Hold').count()

    # Task Statistics
    total_tasks = Task.objects.count()
    completed_tasks = Task.objects.filter(status='Completed').count()
    pending_tasks = Task.objects.filter(status='Pending').count()
    in_progress_tasks = Task.objects.filter(status='In Progress').count()
    submitted_tasks = Task.objects.filter(status='Submitted').count()
    revision_tasks = Task.objects.filter(status='Revision Required').count()

    # Recent Tasks
    recent_tasks = Task.objects.select_related(
        'project',
        'assigned_to__user'
    ).order_by('-created_at')[:5]

    # Upcoming Deadlines
    upcoming_tasks = Task.objects.select_related(
        'project',
        'assigned_to__user'
    ).filter(
        deadline__gte=timezone.localdate()
    ).exclude(
        status='Completed'
    ).order_by('deadline')[:5]

    context = {
        'total_employees': total_employees,

        'total_projects': total_projects,
        'active_projects': active_projects,
        'completed_projects': completed_projects,
        'hold_projects': hold_projects,

        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'in_progress_tasks': in_progress_tasks,
        'submitted_tasks': submitted_tasks,
        'revision_tasks': revision_tasks,

        'recent_tasks': recent_tasks,
        'upcoming_tasks': upcoming_tasks,
    }

    return render(
        request,
        'dashboard/admin_dashboard.html',
        context
    )


@login_required
def employee_dashboard(request):

    from django.db.models import Count, Q
    from projects.models import ProjectMembership

    # Only employee's assigned tasks
    my_tasks = Task.objects.filter(
        assigned_to__user=request.user
    )

    # Task Statistics
    total_tasks = my_tasks.count()
    completed_tasks = my_tasks.filter(status='Completed').count()
    pending_tasks = my_tasks.filter(status='Pending').count()
    in_progress_tasks = my_tasks.filter(status='In Progress').count()
    submitted_tasks = my_tasks.filter(status='Submitted').count()
    revision_tasks = my_tasks.filter(status='Revision Required').count()

    # Overall Progress
    progress_percentage = (
        round((completed_tasks / total_tasks) * 100)
        if total_tasks > 0 else 0
    )

    # Upcoming Deadlines
    today = timezone.localdate()

    upcoming_tasks = my_tasks.select_related(
        'project'
    ).filter(
        deadline__gte=today
    ).exclude(
        status='Completed'
    ).order_by('deadline')[:5]

    # Recent Assigned Tasks
    recent_tasks = my_tasks.select_related(
        'project'
    ).order_by('-created_at')[:5]

    # Employee's Assigned Projects
    my_projects = Project.objects.filter(
        memberships__employee__user=request.user
    ).annotate(
        total_project_tasks=Count('tasks', distinct=True),
        completed_project_tasks=Count(
            'tasks',
            filter=Q(tasks__status='Completed'),
            distinct=True
        )
    ).distinct()

    # Calculate project progress
    for project in my_projects:
        project.progress = (
            round(
                (project.completed_project_tasks / project.total_project_tasks) * 100
            )
            if project.total_project_tasks > 0 else 0
        )

    context = {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'in_progress_tasks': in_progress_tasks,
        'submitted_tasks': submitted_tasks,
        'revision_tasks': revision_tasks,

        'progress_percentage': progress_percentage,

        'recent_tasks': recent_tasks,
        'upcoming_tasks': upcoming_tasks,
        'my_projects': my_projects,
    }

    return render(
        request,
        'dashboard/employee_dashboard.html',
        context
    )