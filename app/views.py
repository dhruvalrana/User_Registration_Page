"""
Views for user registration and authentication.
"""
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.views.generic import TemplateView


def register(request):
    """
    Handle user registration.
    
    GET: Display blank UserCreationForm
    POST: Validate form, save new user, redirect to login page
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    
    return render(request, 'register.html', {'form': form})


@login_required(login_url='login')
def profile(request):
    """
    Display user profile page.
    Only accessible to logged-in users.
    """
    return render(request, 'profile.html')


def home(request):
    """
    Display home page.
    """
    return render(request, 'home.html')
