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


class UserChangeForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = get_user_model()
        fields = ['first_name', 'email']
        labels = {'first_name': 'Имя', 'email': 'Email'}

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError('Email обязателен.')
        users = get_user_model().objects.filter(email__iexact=email).exclude(pk=self.instance.pk)
        if users.exists():
            raise forms.ValidationError('Пользователь с таким email уже существует.')
        return email


class PasswordChangeForm(BootstrapFormMixin, forms.ModelForm):
    old_password = forms.CharField(label='Старый пароль', strip=False, widget=forms.PasswordInput)
    password = forms.CharField(label='Новый пароль', strip=False, widget=forms.PasswordInput)
    password_confirm = forms.CharField(label='Подтвердите пароль', strip=False, widget=forms.PasswordInput)

    class Meta:
        model = get_user_model()
        fields = ['old_password', 'password', 'password_confirm']

    def clean_old_password(self):
        old_password = self.cleaned_data.get('old_password')
        if not self.instance.check_password(old_password):
            raise forms.ValidationError('Старый пароль неправильный!')
        return old_password

    def clean_password_confirm(self):
        password = self.cleaned_data.get('password')
        password_confirm = self.cleaned_data.get('password_confirm')
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError('Пароли не совпадают!')
        return password_confirm

    def save(self, commit=True):
        user = self.instance
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

