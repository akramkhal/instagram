from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.views.generic import ListView, CreateView, DetailView

from webapp.forms import PostForm
from webapp.models import Post


class IndexView(LoginRequiredMixin, ListView):
    template_name = 'index.html'
    context_object_name = 'posts'

    def get_queryset(self):
        subscriptions = self.request.user.profile.subscriptions.all()
        return Post.objects.filter(author__in=subscriptions).order_by('-created_at')


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'post_create.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        response = super().form_valid(form)
        profile = self.request.user.profile
        profile.posts_count += 1
        profile.save()
        return response

    def get_success_url(self):
        return reverse('webapp:post_detail', kwargs={'pk': self.object.pk})


class PostDetailView(LoginRequiredMixin, DetailView):
    model = Post
    template_name = 'post_detail.html'
