from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms


class RegisterForm(UserCreationForm):

    ROLE_CHOICES = (
        ('STUDENT', 'Student'),
        ('PROFESSOR', 'Professor'),
    )

    role = forms.ChoiceField(choices=ROLE_CHOICES)

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'role',
            'password1',
            'password2'
        ]