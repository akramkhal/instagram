from django import forms

from accounts.forms import BootstrapFormMixin
from webapp.models import Post, Comment


class PostForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.TextInput(attrs={'placeholder': 'Добавьте комментарий...',
                                           'class': 'form-control border-0 shadow-none px-0 small'}),
        }
        labels = {'text': ''}
