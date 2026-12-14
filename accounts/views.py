
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_POST



def user_login(request):

    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        elif hasattr(request.user, 'employee_profile'):
            return redirect('employee_dashboard')

        logout(request)

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_staff:
                login(request, user)
                return redirect('admin_dashboard')

            elif hasattr(user, 'employee_profile'):
                login(request, user)
                return redirect('employee_dashboard')

            else:
                messages.error(
                    request,
                    'You are not authorized to access this system.'
                )

        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'accounts/login.html')



@require_POST
def user_logout(request):
    logout(request)
    return redirect('login')
