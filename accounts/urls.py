from django.urls import path
from . import views

urlpatterns = [
    path('recruiter/register/',     views.recruiter_register,       name='recruiter_register'),
    path('recruiter/login/',        views.recruiter_login,          name='recruiter_login'),
    path('seeker/register/',        views.seeker_register,          name='seeker_register'),
    path('seeker/login/',           views.seeker_login,             name='seeker_login'),
    path('logout/',                 views.user_logout,              name='logout'),
    path('profile/',                views.profile,                  name='profile'),
    path('profile/update/',         views.update_profile,           name='update_profile'),
]