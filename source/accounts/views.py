from django.contrib.auth import get_user_model, login, update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views import View
from django.views.generic import CreateView, DetailView, ListView, UpdateView
from accounts.forms import MyUserCreationForm, ProfileForm, UserChangeForm, PasswordChangeForm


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


class UserChangeView(LoginRequiredMixin, UpdateView):
    model = get_user_model()
    form_class = UserChangeForm
    template_name = 'user_change.html'
    context_object_name = 'user_obj'

    def get_object(self, queryset=None):
        return self.request.user

    def get_context_data(self, **kwargs):
        if 'profile_form' not in kwargs:
            kwargs['profile_form'] = self.get_profile_form()
        return super().get_context_data(**kwargs)

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.get_form()
        profile_form = self.get_profile_form()
        if form.is_valid() and profile_form.is_valid():
            return self.form_valid(form, profile_form)
        return self.form_invalid(form, profile_form)

    def form_valid(self, form, profile_form):
        response = super().form_valid(form)
        profile_form.save()
        return response

    def form_invalid(self, form, profile_form):
        context = self.get_context_data(form=form, profile_form=profile_form)
        return self.render_to_response(context)

    def get_profile_form(self):
        form_kwargs = {'instance': self.object.profile}
        if self.request.method == 'POST':
            form_kwargs['data'] = self.request.POST
            form_kwargs['files'] = self.request.FILES
        return ProfileForm(**form_kwargs)

    def get_success_url(self):
        return reverse('accounts:detail', kwargs={'pk': self.object.pk})


class UserPasswordChangeView(LoginRequiredMixin, UpdateView):
    model = get_user_model()
    form_class = PasswordChangeForm
    template_name = 'user_password_change.html'
    context_object_name = 'user_obj'

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        user = form.save()
        update_session_auth_hash(self.request, user)
        return HttpResponseRedirect(self.get_success_url())

    def get_success_url(self):
        return reverse('accounts:detail', kwargs={'pk': self.object.pk})
