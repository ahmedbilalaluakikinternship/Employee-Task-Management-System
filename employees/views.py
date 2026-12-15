
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import user_passes_test
from django.db import transaction

from .models import EmployeeProfile
from .forms import EmployeeCreationForm
from django.shortcuts import get_object_or_404
from .forms import EmployeeCreationForm, EmployeeUpdateForm
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

DEPARTMENTS = [
    'Development',
    'Design',
    'Human Resources',
    'Marketing',
    'Finance',
]

@user_passes_test(lambda user: user.is_authenticated and user.is_staff)
def employee_list(request):
    employees = EmployeeProfile.objects.select_related('user').all().order_by('id')

    return render(request, 'employees/employee_list.html', {
        'employees': employees,
        'total_employees': employees.count(),
    })

@user_passes_test(lambda user: user.is_authenticated and user.is_staff)
def employee_edit(request, pk):

    employee = get_object_or_404(
        EmployeeProfile.objects.select_related('user'),
        pk=pk
    )

    if request.method == 'POST':

        form = EmployeeUpdateForm(
            request.POST,
            employee=employee
        )

        if form.is_valid():

            with transaction.atomic():

                employee.user.first_name = form.cleaned_data['first_name']
                employee.user.last_name = form.cleaned_data['last_name']
                employee.user.email = form.cleaned_data['email']
                employee.user.save()

                employee.employee_id = form.cleaned_data['employee_id']
                employee.phone = form.cleaned_data['phone']
                employee.department = form.cleaned_data['department']
                employee.designation = form.cleaned_data['designation']
                employee.save()

            messages.success(
                request,
                'Employee details updated successfully!'
            )

            return redirect('employee_detail', pk=employee.pk)

    else:

        form = EmployeeUpdateForm(
            employee=employee,
            initial={
                'first_name': employee.user.first_name,
                'last_name': employee.user.last_name,
                'email': employee.user.email,
                'employee_id': employee.employee_id,
                'phone': employee.phone,
                'department': employee.department,
                'designation': employee.designation,
            }
        )

    return render(request, 'employees/employee_form.html', {
        'page_title': 'Edit Employee',
        'is_edit': True,
        'form': form,
        'employee': employee,
        'departments': DEPARTMENTS,
    })
@user_passes_test(lambda user: user.is_authenticated and user.is_staff)
@require_POST
def employee_delete(request, pk):

    employee = get_object_or_404(
        EmployeeProfile.objects.select_related('user'),
        pk=pk
    )

    employee_name = employee.user.get_full_name()

    with transaction.atomic():
        employee.user.delete()

    messages.success(
        request,
        f'{employee_name} has been deleted successfully.'
    )

    return redirect('employee_list')


@login_required
def employee_detail(request, pk):

    employee = get_object_or_404(
        EmployeeProfile.objects.select_related('user'),
        pk=pk
    )

    # Employee can only access their own profile
    if not request.user.is_staff and employee.user_id != request.user.id:
        return redirect('employee_dashboard')

    return render(request, 'employees/employee_detail.html', {
        'employee': employee,
    })


@user_passes_test(lambda user: user.is_authenticated and user.is_staff)
def employee_add(request):

    if request.method == 'POST':
        form = EmployeeCreationForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():

                    user = User.objects.create_user(
                        username=form.cleaned_data['username'],
                        password=form.cleaned_data['password'],
                        first_name=form.cleaned_data['first_name'],
                        last_name=form.cleaned_data['last_name'],
                        email=form.cleaned_data['email']
                    )

                    EmployeeProfile.objects.create(
                        user=user,
                        employee_id=form.cleaned_data['employee_id'],
                        phone=form.cleaned_data['phone'],
                        department=form.cleaned_data['department'],
                        designation=form.cleaned_data['designation']
                    )

                messages.success(
                    request,
                    'Employee created successfully!'
                )

                return redirect('employee_list')

            except Exception as e:
                print("EMPLOYEE CREATION ERROR:", repr(e))
            messages.error(request, 'Unable to create employee. Please try again.')

    else:
        form = EmployeeCreationForm()

    return render(request, 'employees/employee_form.html', {
        'page_title': 'Add Employee',
        'is_edit': False,
        'form': form,
        'departments': DEPARTMENTS,
    })
