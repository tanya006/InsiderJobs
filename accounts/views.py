from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import User
from django.contrib.auth.decorators import login_required

def recruiter_register(request):
    if request.method == 'POST':
        name     = request.POST['company_name']
        email    = request.POST['email']
        password = request.POST['password']
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return redirect('/')
        user = User.objects.create_user(
            email=email, password=password,
            name=name, company_name=name, role='recruiter'
        )
        login(request, user)
        return redirect('recruiter_dashboard')
    return redirect('/')

def recruiter_login(request):
    if request.method == 'POST':
        email    = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, email=email, password=password)
        if user and user.role == 'recruiter':
            login(request, user)
            return redirect('recruiter_dashboard')
        messages.error(request, 'Invalid credentials')
    return redirect('/')

def seeker_register(request):
    if request.method == 'POST':
        name     = request.POST['name']
        email    = request.POST['email']
        password = request.POST['password']
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return redirect('/')
        user = User.objects.create_user(
            email=email, password=password,
            name=name, role='job_seeker'
        )
        login(request, user)
        return redirect('home')
    return redirect('/')

def seeker_login(request):
    if request.method == 'POST':
        email    = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, email=email, password=password)
        if user and user.role == 'job_seeker':
            login(request, user)
            return redirect('home')
        messages.error(request, 'Invalid credentials')
    return redirect('/')

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def profile(request):
    return render(request, 'profile.html')

@login_required
def update_profile(request):

    if request.method == 'POST':

        user = request.user

        user.name = request.POST.get('name', '')

        user.phone = request.POST.get('phone', '')

        user.location = request.POST.get('location', '')

        user.education = request.POST.get('education', '')

        user.skills = request.POST.get('skills', '')

        user.bio = request.POST.get('bio', '')

        user.linkedin = request.POST.get('linkedin', '')

        user.github = request.POST.get('github', '')

        user.college_name = request.POST.get('college_name', '')

        user.graduation_year = request.POST.get('graduation_year', '')

        user.cgpa = request.POST.get('cgpa', '')

        if request.FILES.get('profile_photo'):
            user.profile_photo = request.FILES['profile_photo']

        user.avatar = request.POST.get('avatar', '')

        user.save()

    return redirect('profile')