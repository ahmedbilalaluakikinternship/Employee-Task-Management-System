
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

from .models import Project, ProjectMembership
from .forms import ProjectForm
from tasks.models import Task


def admin_required(user):
    return user.is_authenticated and user.is_staff


@login_required
@user_passes_test(admin_required)
def project_list(request):
    projects = Project.objects.all().order_by('-created_at')

    total_projects = projects.count()
    active_projects = projects.filter(status='Active').count()
    completed_projects = projects.filter(status='Completed').count()
    hold_projects = projects.filter(status='On Hold').count()

    return render(request, 'projects/project_list.html', {
        'projects': projects,
        'total_projects': total_projects,
        'active_projects': active_projects,
        'completed_projects': completed_projects,
        'hold_projects': hold_projects,
    })


@login_required
@user_passes_test(admin_required)
def project_add(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.created_by = request.user
            project.save()

            messages.success(request, 'Project created successfully!')
            return redirect('project_list')
    else:
        form = ProjectForm()

    return render(request, 'projects/project_form.html', {
        'form': form,
        'page_title': 'Add Project'
    })


@login_required
@user_passes_test(admin_required)
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            messages.success(request, 'Project updated successfully!')
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)

    return render(request, 'projects/project_form.html', {
        'form': form,
        'project': project,
        'page_title': 'Edit Project'
    })


@login_required
@user_passes_test(admin_required)
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)

    # Project ke tasks
    project_tasks = Task.objects.filter(project=project)

    total_tasks = project_tasks.count()
    completed_tasks = project_tasks.filter(status='Completed').count()
    pending_tasks = project_tasks.filter(status='Pending').count()

    # Task completion percentage
    if total_tasks > 0:
        progress = round((completed_tasks / total_tasks) * 100)
    else:
        progress = 0

    # Project ke assigned team members
    team_members = ProjectMembership.objects.filter(
        project=project
    ).select_related('employee__user')

    team_member_count = team_members.count()

    return render(request, 'projects/project_detail.html', {
        'project': project,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'progress': progress,
        'team_members': team_members,
        'team_member_count': team_member_count,
    })


@login_required
@user_passes_test(admin_required)
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted successfully!')

    return redirect('project_list')
