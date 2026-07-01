from django.db import models
from accounts.models import User

class Job(models.Model):
    LEVEL_CHOICES = [
        ('Beginner Level', 'Beginner Level'),
        ('Intermediate Level', 'Intermediate Level'),
        ('Senior Level', 'Senior Level'),
    ]
    CATEGORY_CHOICES = [
        ('Programming', 'Programming'),
        ('Data Science', 'Data Science'),
        ('Designing', 'Designing'),
        ('Marketing', 'Marketing'),
        ('Management', 'Management'),
        ('Networking', 'Networking'),
        ('Cybersecurity', 'Cybersecurity'),
    ]
    recruiter   = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jobs')
    title       = models.CharField(max_length=200)
    description = models.TextField()
    category    = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    location    = models.CharField(max_length=100)
    level       = models.CharField(max_length=50, choices=LEVEL_CHOICES)
    salary      = models.CharField(max_length=100)
    created_at  = models.DateTimeField(auto_now_add=True)
    is_visible = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Application(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]
    job        = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    applicant  = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    resume     = models.FileField(upload_to='resumes/')
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('job', 'applicant')

    def __str__(self):
        return f"{self.applicant.name} - {self.job.title}"