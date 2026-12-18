
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.csrf import ensure_csrf_cookie

from .forms import RegisterForm, ApplicationForm
from .models import Application


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})


@ensure_csrf_cookie
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {'form': form})


@login_required
def dashboard(request):
    applications = Application.objects.filter(
        user=request.user
    ).order_by('-applied_date')

    context = {
        'applications': applications,
        'total_count': applications.count(),
        'applied_count': applications.filter(status='Applied').count(),
        'interview_count': applications.filter(status='Interview').count(),
        'offered_count': applications.filter(status='Offered').count(),
        'rejected_count': applications.filter(status='Rejected').count(),
    }

    return render(request, 'applications/dashboard.html', context)


def user_logout(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')


@login_required
def add_application(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            return redirect('dashboard')
    else:
        form = ApplicationForm()

    return render(
        request,
        'applications/add_application.html',
        {'form': form}
    )
