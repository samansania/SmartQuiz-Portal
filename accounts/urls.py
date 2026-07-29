from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/',
         views.register,
         name='register'),

    path('login/',
         views.login_user,
         name='login'),

    path('logout/',
         views.logout_user,
         name='logout'),

    path('professor-dashboard/',
         views.professor_dashboard,
         name='professor_dashboard'),

    path('student-dashboard/',
         views.student_dashboard,
         name='student_dashboard'),
]