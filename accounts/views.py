from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from utils.email_utils import send_welcome_email
from .models import Profile

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        role = request.POST.get('role')
        research_domain = request.POST.get('research_domain')
        institution = request.POST.get('institution', '')
        phone = request.POST.get('phone', '')
        
        # Validation
        if password != password2:
            messages.error(request, 'Passwords do not match')
            return redirect('/accounts/register/')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('/accounts/register/')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return redirect('/accounts/register/')
        
        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        
        # Update profile with role and domain
        profile = user.profile
        profile.role = role
        profile.research_domain = research_domain
        profile.institution = institution
        profile.phone = phone
        profile.save()
        
        # Send welcome email
        try:
            send_welcome_email(user)
        except Exception as e:
            print(f"Welcome email error: {e}")
        
        # Log the user in
        login(request, user)
        messages.success(request, f'Welcome {username}! Your account has been created. A welcome email has been sent to {email}')
        
        # Redirect based on role
        if role == 'MANAGER':
            return redirect('/admin/')
        else:
            return redirect('/')
    
    return render(request, 'accounts/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            
            # Redirect based on role
            if hasattr(user, 'profile') and user.profile.role == 'MANAGER':
                return redirect('/admin/')
            else:
                return redirect('/')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'Logged out successfully')
    return redirect('/accounts/login/')

@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html', {
        'user': request.user,
        'profile': request.user.profile
    })