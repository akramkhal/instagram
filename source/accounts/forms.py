from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from accounts.models import Profile


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs['class'] = 'form-select'
            else:
                field.widget.attrs['class'] = 'form-control'


class MyUserCreationForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(required=True, label='Email')

    class Meta(UserCreationForm.Meta):
        fields = ['username', 'email', 'password1', 'password2', 'first_name']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if get_user_model().objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Пользователь с таким email уже существует.')
        return email


class ProfileForm(BootstrapFormMixin, forms.ModelForm):
    avatar = forms.ImageField(label='Аватар')

    class Meta:
        model = Profile
        fields = ['avatar', 'about', 'phone', 'gender']
        widgets = {
            'about': forms.Textarea(attrs={'rows': 3}),
        }
