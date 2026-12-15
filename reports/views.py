
from datetime import date

from django.shortcuts import render, redirect
from django.contrib import messages

from employees.models import EmployeeProfile
from projects.models import Project
from tasks.models import Task
import csv

from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required


@staff_member_required
def report_dashboard(request):

    # =====================================
    # DATE FILTER
    # =====================================

    start_date_input = request.GET.get('start_date', '')
    end_date_input = request.GET.get('end_date', '')

    start_date = None
    end_date = None
    valid_filter = True

    try:
        if start_date_input:
            start_date = date.fromisoformat(start_date_input)

        if end_date_input:
            end_date = date.fromisoformat(end_date_input)

        if start_date and end_date and start_date > end_date:
            valid_filter = False
            messages.error(
                request,
                'Start date cannot be later than end date.'
            )

    except ValueError:
        valid_filter = False
        messages.error(request, 'Please enter valid dates.')

    # =====================================
    # BASE QUERYSETS
    # =====================================

    employees = EmployeeProfile.objects.select_related('user').all()
    projects = Project.objects.all()
    tasks = Task.objects.select_related(
        'project',
        'assigned_to__user',
        'assigned_by'
    ).all()

    # =====================================
    # APPLY DATE FILTER
    # =====================================

    if valid_filter:

        if start_date:
            employees = employees.filter(
                joining_date__gte=start_date
            )

            projects = projects.filter(
                created_at__date__gte=start_date
            )

            tasks = tasks.filter(
                created_at__date__gte=start_date
            )

        if end_date:
            employees = employees.filter(
                joining_date__lte=end_date
            )

            projects = projects.filter(
                created_at__date__lte=end_date
            )

            tasks = tasks.filter(
                created_at__date__lte=end_date
            )

    # =====================================
    # SUMMARY CARDS
    # =====================================

    total_employees = employees.count()
    total_projects = projects.count()
    total_tasks = tasks.count()

    pending_tasks = tasks.filter(status='Pending').count()
    completed_tasks = tasks.filter(status='Completed').count()
    in_progress_tasks = tasks.filter(status='In Progress').count()
    submitted_tasks = tasks.filter(status='Submitted').count()
    revision_tasks = tasks.filter(status='Revision Required').count()

    # =====================================
    # TASK STATUS PERCENTAGES
    # =====================================

    if total_tasks:

        completed_percentage = round(
            completed_tasks / total_tasks * 100
        )

        in_progress_percentage = round(
            in_progress_tasks / total_tasks * 100
        )

        pending_percentage = round(
            pending_tasks / total_tasks * 100
        )

        submitted_percentage = round(
            submitted_tasks / total_tasks * 100
        )

        revision_percentage = round(
            revision_tasks / total_tasks * 100
        )

    else:
        completed_percentage = 0
        in_progress_percentage = 0
        pending_percentage = 0
        submitted_percentage = 0
        revision_percentage = 0

    # =====================================
    # PROJECT PROGRESS
    # =====================================

    project_reports = []

    for project in projects.order_by('-created_at'):

        project_tasks = tasks.filter(project=project)

        project_total_tasks = project_tasks.count()

        project_completed_tasks = project_tasks.filter(
            status='Completed'
        ).count()

        if project_total_tasks:
            progress = round(
                project_completed_tasks / project_total_tasks * 100
            )
        else:
            progress = 0

        project_reports.append({
            'project': project,
            'total_tasks': project_total_tasks,
            'completed_tasks': project_completed_tasks,
            'progress': progress,
        })

    # =====================================
    # EMPLOYEE PERFORMANCE
    # =====================================

    employee_reports = []

    for employee in employees.order_by('employee_id'):

        employee_tasks = tasks.filter(
            assigned_to=employee
        )

        assigned_count = employee_tasks.count()

        employee_completed = employee_tasks.filter(
            status='Completed'
        ).count()

        employee_pending = employee_tasks.filter(
            status='Pending'
        ).count()

        if assigned_count:
            performance = round(
                employee_completed / assigned_count * 100
            )
        else:
            performance = 0

        full_name = employee.user.get_full_name().strip()

        employee_name = (
            full_name if full_name else employee.user.username
        )

        initials = ''.join(
            part[0].upper()
            for part in employee_name.split()[:2]
        )

        employee_reports.append({
            'name': employee_name,
            'initials': initials,
            'department': employee.department,
            'assigned': assigned_count,
            'completed': employee_completed,
            'pending': employee_pending,
            'performance': performance,
        })

    # =====================================
    # RECENT TASK REPORT
    # =====================================

    recent_tasks = tasks.order_by('-created_at')[:10]

    # =====================================
    # CONTEXT
    # =====================================

    context = {
        'start_date': start_date_input if valid_filter else '',
        'end_date': end_date_input if valid_filter else '',

        # Summary
        'total_employees': total_employees,
        'total_projects': total_projects,
        'total_tasks': total_tasks,
        'pending_tasks': pending_tasks,

        # Task status
        'completed_tasks': completed_tasks,
        'in_progress_tasks': in_progress_tasks,
        'submitted_tasks': submitted_tasks,
        'revision_tasks': revision_tasks,

        # Percentages
        'completed_percentage': completed_percentage,
        'in_progress_percentage': in_progress_percentage,
        'pending_percentage': pending_percentage,
        'submitted_percentage': submitted_percentage,
        'revision_percentage': revision_percentage,

        # Reports
        'project_reports': project_reports,
        'employee_reports': employee_reports,
        'recent_tasks': recent_tasks,
    }

    return render(
        request,
        'reports/reports.html',
        context
    )


def get_report_date_filtered_data(request):
    """
    Returns employees and tasks using the same
    date-filter logic as the report dashboard.
    """

    start_date_input = request.GET.get('start_date', '')
    end_date_input = request.GET.get('end_date', '')

    start_date = None
    end_date = None

    try:
        if start_date_input:
            start_date = date.fromisoformat(start_date_input)

        if end_date_input:
            end_date = date.fromisoformat(end_date_input)

        if start_date and end_date and start_date > end_date:
            return None, None

    except ValueError:
        return None, None

    employees = EmployeeProfile.objects.select_related('user').all()

    tasks = Task.objects.select_related(
        'project',
        'assigned_to__user',
        'assigned_by'
    ).all()

    if start_date:
        employees = employees.filter(
            joining_date__gte=start_date
        )

        tasks = tasks.filter(
            created_at__date__gte=start_date
        )

    if end_date:
        employees = employees.filter(
            joining_date__lte=end_date
        )

        tasks = tasks.filter(
            created_at__date__lte=end_date
        )

    return employees, tasks


@staff_member_required
def export_employee_csv(request):

    employees, tasks = get_report_date_filtered_data(request)

    if employees is None:
        messages.error(request, 'Please select a valid date range.')
        return redirect('report_dashboard')

    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response.write('\ufeff')

    response['Content-Disposition'] = (
        'attachment; filename="employee_performance_report.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Employee ID',
        'Employee Name',
        'Department',
        'Assigned Tasks',
        'Completed Tasks',
        'Pending Tasks',
        'Performance (%)'
    ])

    for employee in employees.order_by('employee_id'):

        employee_tasks = tasks.filter(assigned_to=employee)

        assigned = employee_tasks.count()

        completed = employee_tasks.filter(
            status='Completed'
        ).count()

        pending = employee_tasks.filter(
            status='Pending'
        ).count()

        performance = round(
            completed / assigned * 100
        ) if assigned else 0

        full_name = employee.user.get_full_name().strip()

        employee_name = (
            full_name if full_name else employee.user.username
        )

        writer.writerow([
            employee.employee_id,
            employee_name,
            employee.department,
            assigned,
            completed,
            pending,
            performance
        ])

    return response


@staff_member_required
def export_task_csv(request):

    employees, tasks = get_report_date_filtered_data(request)

    if tasks is None:
        messages.error(request, 'Please select a valid date range.')
        return redirect('report_dashboard')

    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response.write('\ufeff')

    response['Content-Disposition'] = (
        'attachment; filename="task_completion_report.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Task ID',
        'Task Title',
        'Project',
        'Assigned To',
        'Assigned By',
        'Due Date',
        'Priority',
        'Status',
        'Created At'
    ])

    for task in tasks.order_by('-created_at'):

        assigned_name = (
            task.assigned_to.user.get_full_name().strip()
            or task.assigned_to.user.username
        )

        assigned_by = (
            task.assigned_by.get_full_name().strip()
            or task.assigned_by.username
        ) if task.assigned_by else ''

        writer.writerow([
            task.id,
            task.title,
            task.project.project_name if task.project else '',
            assigned_name,
            assigned_by,
            task.deadline,
            task.priority,
            task.status,
            task.created_at
        ])

    return response
