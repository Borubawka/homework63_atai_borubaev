from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import Profile

User = get_user_model()

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Email",
    )

    class Meta:
        model = User
        fields = (
            "username",
            "first_name",
            "email",
            "password1",
            "password2",
        )
        labels = {
            "username": "Логин",
            "first_name": "Имя",
        }

class ProfileRegisterForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = (
            "avatar",
            "about",
            "phone",
            "gender",
        )
        labels = {
            "about": "Информация о пользователе",
            "phone": "Номер телефона",
            "gender": "Пол",
        }

class UserForm(forms.ModelForm):
    email = forms.EmailField(
        required=True,
        label="Email",
    )

    class Meta:
        model = User
        fields = (
            "username",
            "first_name",
            "email",
        )
        labels = {
            "username": "Логин",
            "first_name": "Имя",
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = (
            "avatar",
            "about",
            "phone",
            "gender",
        )
        labels = {
            "about": "Информация о пользователе",
            "phone": "Номер телефона",
            "gender": "Пол",
        }