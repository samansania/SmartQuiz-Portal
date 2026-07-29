from django.shortcuts import render, redirect
from .forms import RegisterForm
from .models import Profile
from django.contrib.auth import authenticate, login, logout

def home(request):
    return render(request, 'index.html')

def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            role = form.cleaned_data['role']

            Profile.objects.create(
                user=user,
                role=role
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


def login_user(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            profile = Profile.objects.get(user=user)

            if profile.role == 'PROFESSOR':
                return redirect('professor_dashboard')

            else:
                return redirect('student_dashboard')

    return render(request, 'login.html')

def professor_dashboard(request):
    return render(request,
                  'professor_dashboard.html')


def student_dashboard(request):
    return render(request,
                  'student_dashboard.html')
def logout_user(request):
    logout(request)
    return redirect('home')


def dashboard(request):
    return render(request, 'dashboard.html')