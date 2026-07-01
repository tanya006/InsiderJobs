from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Job, Application
from django.core.paginator import Paginator
from django.db.models import Q
from django.urls import reverse

def home(request):
    jobs = Job.objects.filter(is_visible=True).order_by('-created_at')

    # Search
    search = request.GET.get('search', '')
    location = request.GET.get('location', '')

    if search:
        jobs = jobs.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search) |
            Q(category__icontains=search)
        )

    if location:
        jobs = jobs.filter(location__icontains=location)

    # Category filter
    selected_categories = [
        c for c in request.GET.getlist('category')
        if c
    ]
    if selected_categories:
        jobs = jobs.filter(category__in=selected_categories)

    # Location filter
    selected_locations = [
        l for l in request.GET.getlist('location_search')
        if l
    ]
    if selected_locations:
        jobs = jobs.filter(location__in=selected_locations)

    print("CATEGORY:", selected_categories)
    print("LOCATION:", selected_locations)

    # Pagination — 6 per page
    paginator = Paginator(jobs, 6)
    page_number = request.GET.get('page')
    jobs = paginator.get_page(page_number)

    context = {
        'jobs': jobs,
        'categories': ['Programming','Data Science','Designing','Networking','Management','Marketing','Cybersecurity'],
        'locations': ['Bangalore','Washington','Hyderabad','Mumbai','California','Chennai','New York'],
        'selected_categories': selected_categories,
        'selected_locations': selected_locations,
        'search': search,
        'location': location,
    }
    return render(request, 'home.html', context)

def job_detail(request, job_id):
    job          = get_object_or_404(Job, id=job_id)
    more_jobs    = Job.objects.filter(recruiter=job.recruiter).exclude(id=job_id)[:3]
    has_applied  = False
    if request.user.is_authenticated and request.user.role == 'job_seeker':
        has_applied = Application.objects.filter(job=job, applicant=request.user).exists()
    return render(request, 'job_detail.html', {
        'job': job,
        'more_jobs': more_jobs,
        'has_applied': has_applied,
    })

@login_required
def apply_job(request, job_id):
    if request.user.role != 'job_seeker':
        return redirect('home')
    job = get_object_or_404(Job, id=job_id)
    if not Application.objects.filter(job=job, applicant=request.user).exists():
        resume = request.FILES.get('resume')
        Application.objects.create(job=job, applicant=request.user, resume=resume)
    return redirect('job_detail', job_id=job_id)

@login_required
def recruiter_dashboard(request):
    if request.user.role != 'recruiter':
        return redirect('home')

    jobs = Job.objects.filter(
        recruiter=request.user
    ).order_by('-created_at')

    applications = Application.objects.filter(
        job__recruiter=request.user
    ).order_by('-applied_at')

    context = {
        'jobs': jobs,
        'applications': applications,
        'total_jobs': jobs.count(),
        'total_applications': applications.count(),
        'pending_count': applications.filter(status='pending').count(),
        'accepted_count': applications.filter(status='accepted').count(),
        'rejected_count': applications.filter(status='rejected').count(),
    }

    return render(
        request,
        'recruiter_dashboard.html',
        context
    )

@login_required
def add_job(request):
    if request.user.role != 'recruiter':
        return redirect('home')
    if request.method == 'POST':
        Job.objects.create(
            recruiter   = request.user,
            title       = request.POST['title'],
            description = request.POST['description'],
            category    = request.POST['category'],
            location    = request.POST['location'],
            level       = request.POST['level'],
            salary      = request.POST['salary'],
        )
        return redirect(f"{reverse('recruiter_dashboard')}?tab=manage")
    return redirect('recruiter_dashboard')

@login_required
def update_application(request, app_id):
    if request.user.role != 'recruiter':
        return redirect('home')
    app    = get_object_or_404(Application, id=app_id)
    status = request.POST.get('status')
    if status in ['accepted', 'rejected']:
        app.status = status
        app.save()
    return redirect('/dashboard/?tab=apps')

@login_required
def my_applications(request):
    if request.user.role != 'job_seeker':
        return redirect('home')
    applications = Application.objects.filter(applicant=request.user).order_by('-applied_at')
    return render(request, 'applications.html', {'applications': applications})

@login_required
def toggle_visibility(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    job.is_visible = not job.is_visible
    job.save()

    return redirect('/dashboard/?tab=manage')

@login_required
def delete_job(request, job_id):
    if request.user.role != 'recruiter':
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    job.delete()

    return redirect('/dashboard/?tab=manage')