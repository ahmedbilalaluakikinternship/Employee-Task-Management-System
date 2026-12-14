
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Task
from .forms import TaskForm
from django.core.paginator import Paginator
from projects.models import Project
from django.db.models import Q


def admin_required(user):
    return user.is_authenticated and user.is_staff




# =====================================
# TASK LIST - SEARCH, FILTER & PAGINATION
# =====================================

@login_required
def task_list(request):

    # Base queryset
    if request.user.is_staff:
        all_tasks = Task.objects.select_related(
            'project',
            'assigned_to__user',
            'assigned_by'
        ).all().order_by('-created_at')

    else:
        all_tasks = Task.objects.select_related(
            'project',
            'assigned_to__user',
            'assigned_by'
        ).filter(
            assigned_to__user=request.user
        ).order_by('-created_at')

    # Summary counts - before applying filters
    total_tasks = all_tasks.count()
    completed_tasks = all_tasks.filter(status='Completed').count()
    in_progress_tasks = all_tasks.filter(status='In Progress').count()
    pending_tasks = all_tasks.filter(status='Pending').count()

    # Search
    search_query = request.GET.get('search', '').strip()

    if search_query:
        all_tasks = all_tasks.filter(
        Q(title__icontains=search_query) |
        Q(project__project_name__icontains=search_query) |
        Q(assigned_to__user__first_name__icontains=search_query) |
        Q(assigned_to__user__last_name__icontains=search_query) |
        Q(assigned_to__user__username__icontains=search_query)
    )

    # Status filter
    selected_status = request.GET.get('status', '')

    if selected_status in dict(Task.STATUS_CHOICES):
        all_tasks = all_tasks.filter(status=selected_status)
    else:
        selected_status = ''

    # Priority filter
    selected_priority = request.GET.get('priority', '')

    if selected_priority in dict(Task.PRIORITY_CHOICES):
        all_tasks = all_tasks.filter(priority=selected_priority)
    else:
        selected_priority = ''

    # Project filter
    selected_project = request.GET.get('project', '')

    if selected_project.isdigit():
        all_tasks = all_tasks.filter(project_id=int(selected_project))
    else:
        selected_project = ''

    # Pagination - 10 tasks per page
    paginator = Paginator(all_tasks, 10)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'tasks/task_list.html', {
        'tasks': page_obj,
        'page_obj': page_obj,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'in_progress_tasks': in_progress_tasks,
        'pending_tasks': pending_tasks,

        # Search and filter values
        'search_query': search_query,
        'selected_status': selected_status,
        'selected_priority': selected_priority,
        'selected_project': selected_project,

        # Dropdown data
        'status_choices': Task.STATUS_CHOICES,
        'priority_choices': Task.PRIORITY_CHOICES,
        'projects': Project.objects.all().order_by('project_name'),
    })
# =====================================
# TASK ADD
# =====================================

@login_required
@user_passes_test(admin_required)
def task_add(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)
            task.assigned_by = request.user
            task.save()

            messages.success(
                request,
                'Task created successfully!'
            )

            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'page_title': 'Add Task',
    })

# =====================================
# TASK DETAIL
# =====================================

@login_required
def task_detail(request, pk):

    task = get_object_or_404(
        Task.objects.select_related(
            'project',
            'assigned_to__user',
            'assigned_by'
        ),
        pk=pk
    )

    # Employee can only view their own assigned task
    if not request.user.is_staff:

        if task.assigned_to.user != request.user:

            messages.error(
                request,
                'You are not authorized to view this task.'
            )

            return redirect('task_list')

    return render(request, 'tasks/task_detail.html', {
        'task': task,
    })


# =====================================
# TASK EDIT
# =====================================

@login_required
@user_passes_test(admin_required)
def task_edit(request, pk):

    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Task updated successfully!'
            )

            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'task': task,
        'page_title': 'Edit Task',
    })


# =====================================
# TASK DELETE
# =====================================

@login_required
@user_passes_test(admin_required)
def task_delete(request, pk):

    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':

        task.delete()

        messages.success(
            request,
            'Task deleted successfully!'
        )

    return redirect('task_list')


# =====================================
# EMPLOYEE TASK STATUS UPDATE
# =====================================

@login_required
@require_POST
def update_task_status(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        assigned_to__user=request.user
    )

    allowed_transitions = {
        'Pending': 'In Progress',
        'In Progress': 'Submitted',
        'Revision Required': 'In Progress',
    }

    next_status = allowed_transitions.get(task.status)

    if next_status:

        task.status = next_status

        # Clear old feedback when employee starts revision
        if task.status == 'In Progress':
            task.admin_feedback = None

        task.save(
            update_fields=[
                'status',
                'admin_feedback',
                'updated_at'
            ]
        )

        messages.success(
            request,
            f'Task status updated to {next_status} successfully!'
        )

    else:

        messages.error(
            request,
            'You cannot update the status of this task.'
        )

    return redirect('task_detail', pk=task.pk)


# =====================================
# ADMIN APPROVE TASK
# =====================================

@login_required
@user_passes_test(admin_required)
@require_POST
def approve_task(request, pk):

    task = get_object_or_404(Task, pk=pk)

    if task.status == 'Submitted':

        task.status = 'Completed'

        task.save(
            update_fields=[
                'status',
                'updated_at'
            ]
        )

        messages.success(
            request,
            'Task approved successfully!'
        )

    else:

        messages.error(
            request,
            'Only submitted tasks can be approved.'
        )

    return redirect('task_detail', pk=task.pk)


# =====================================
# ADMIN REQUEST TASK REVISION
# =====================================

@login_required
@user_passes_test(admin_required)
@require_POST
def request_task_revision(request, pk):

    task = get_object_or_404(Task, pk=pk)

    feedback = request.POST.get('admin_feedback', '').strip()

    if task.status == 'Submitted':

        if not feedback:

            messages.error(
                request,
                'Please provide feedback before requesting revision.'
            )

        else:

            task.status = 'Revision Required'
            task.admin_feedback = feedback

            task.save(
                update_fields=[
                    'status',
                    'admin_feedback',
                    'updated_at'
                ]
            )

            messages.success(
                request,
                'Task revision requested successfully!'
            )

    else:

        messages.error(
            request,
            'Only submitted tasks can be sent for revision.'
        )

    return redirect('task_detail', pk=task.pk)
