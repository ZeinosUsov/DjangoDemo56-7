from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Request


class CustomUserCreationForm(UserCreationForm):
    fio = forms.CharField(max_length=100, label="ФИО")
    phone = forms.CharField(max_length=20, label="Телефон")

    class Meta:
        model = User
        fields = ["username", "fio", "phone"]


class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Введите название заявки'}),
            'description': forms.Textarea(attrs={'placeholder': 'Опишите вашу заявку', 'rows': 5}),
        }