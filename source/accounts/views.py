from django.contrib.auth import get_user_model, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import CreateView, DetailView, ListView
from accounts.forms import MyUserCreationForm, ProfileForm


class RegisterView(CreateView):
    model = get_user_model()
    form_class = MyUserCreationForm
    template_name = 'user_create.html'

    def get_context_data(self, **kwargs):
        if 'profile_form' not in kwargs:
            kwargs['profile_form'] = ProfileForm()
        return super().get_context_data(**kwargs)

    def post(self, request, *args, **kwargs):
        self.object = None
        form = self.get_form()
        profile_form = ProfileForm(data=request.POST, files=request.FILES)
        if form.is_valid() and profile_form.is_valid():
            user = form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request, user)
            return redirect('webapp:index')
        context = self.get_context_data(form=form, profile_form=profile_form)
        return self.render_to_response(context)


class UserDetailView(LoginRequiredMixin, DetailView):
    model = get_user_model()
    template_name = 'user_detail.html'
    context_object_name = 'user_obj'
    paginate_related_by = 9

    def get_context_data(self, **kwargs):
        posts = self.object.posts.order_by('-created_at')
        paginator = Paginator(posts, self.paginate_related_by)
        page = paginator.get_page(self.request.GET.get('page', 1))
        kwargs['page_obj'] = page
        kwargs['posts'] = page.object_list
        kwargs['is_paginated'] = page.has_other_pages()
        kwargs['is_subscribed'] = self.request.user.profile.subscriptions.filter(pk=self.object.pk).exists()
        return super().get_context_data(**kwargs)


class SubscribeView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        target = get_object_or_404(get_user_model(), pk=kwargs['pk'])
        me = request.user.profile
        if target != request.user:
            if me.subscriptions.filter(pk=target.pk).exists():
                me.subscriptions.remove(target)
                me.subscriptions_count -= 1
                target.profile.subscribers_count -= 1
            else:
                me.subscriptions.add(target)
                me.subscriptions_count += 1
                target.profile.subscribers_count += 1
            me.save()
            target.profile.save()
        return redirect('accounts:detail', pk=target.pk)


class UserSearchView(LoginRequiredMixin, ListView):
    model = get_user_model()
    template_name = 'user_search.html'
    context_object_name = 'users'

    def get_queryset(self):
        query = self.request.GET.get('q', '').strip()
        if not query:
            return get_user_model().objects.none()
        return get_user_model().objects.filter(
            Q(username__icontains=query) | Q(email__icontains=query) | Q(first_name__icontains=query)
        ).order_by('username')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '').strip()
        return context
