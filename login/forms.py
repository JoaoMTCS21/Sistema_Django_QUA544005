from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class NovoUsuarioForm(UserCreationForm):
    first_name = forms.CharField(
        label="Primeiro nome:",
        required=False,
    )
    last_name = forms.CharField(
        label="Sobrenome:",
        required=False,
    )
    email = forms.EmailField(
        label="E-mail:",
        required=True,
    )

    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "password1",
            "password2",
        ]
        labels = {
            "username": "Nome de usuário/Login:",
            "password1": "Senha:",
            "password2": "Confirme a senha:",
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user