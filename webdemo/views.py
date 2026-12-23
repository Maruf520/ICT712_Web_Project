from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache

from .forms import ContactForm, RegisterForm


def home(request):
    return render(request, 'webdemo/home.html')


def session_demo(request):
    # each browser has its own session, so count will be different.
    count = request.session.get('visit_count', 0) + 1
    request.session['visit_count'] = count
    return render(request, 'webdemo/session_demo.html', {'count': count})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Login successful.')
            return redirect('protected')
    else:
        form = AuthenticationForm()
    return render(request, 'webdemo/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')


@never_cache
@login_required
def protected_view(request):
    return render(request, 'webdemo/protected.html')


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Thank you, your message was sent.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'webdemo/contact.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration complete. Please log in.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'webdemo/register.html', {'form': form})
