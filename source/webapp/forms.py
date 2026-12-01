from django import forms

from accounts.forms import BootstrapFormMixin
from webapp.models import Post


class PostForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
