from django.contrib.auth import get_user_model, login
from django.shortcuts import redirect
from django.views.generic import CreateView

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
