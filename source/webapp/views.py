from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.views.generic import ListView, CreateView, DetailView
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from webapp.forms import PostForm, CommentForm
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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.order_by('created_at')
        context['comment_form'] = CommentForm()
        context['is_liked'] = self.object.liked_by.filter(pk=self.request.user.pk).exists()
        return context


class LikeView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        post = get_object_or_404(Post, pk=kwargs['pk'])
        if not post.liked_by.filter(pk=request.user.pk).exists():
            post.liked_by.add(request.user)
            post.likes_count += 1
            post.save()
        return redirect('webapp:post_detail', pk=post.pk)


class CommentCreateView(LoginRequiredMixin, CreateView):
    form_class = CommentForm

    def dispatch(self, request, *args, **kwargs):
        self.post_obj = get_object_or_404(Post, pk=kwargs['pk'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.post = self.post_obj
        form.instance.author = self.request.user
        response = super().form_valid(form)
        self.post_obj.comments_count += 1
        self.post_obj.save()
        return response

    def form_invalid(self, form):
        return redirect('webapp:post_detail', pk=self.post_obj.pk)

    def get_success_url(self):
        return reverse('webapp:post_detail', kwargs={'pk': self.post_obj.pk})
