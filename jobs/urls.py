from django.urls import path
from . import views

urlpatterns = [
    path('',                                        views.home,                         name='home'),
    path('job/<int:job_id>/',                       views.job_detail,                   name='job_detail'),
    path('job/<int:job_id>/apply/',                 views.apply_job,                    name='apply_job'),
    path('dashboard/',                              views.recruiter_dashboard,          name='recruiter_dashboard'),
    path('dashboard/add/',                          views.add_job,                      name='add_job'),
    path('application/<int:app_id>/update/',        views.update_application,           name='update_application'),
    path('my-applications/',                        views.my_applications,              name='my_applications'),
    path('toggle-visibility/<int:job_id>/',         views.toggle_visibility,            name='toggle_visibility'),
    path('delete-job/<int:job_id>/',                views.delete_job,                   name='delete_job'
),
]