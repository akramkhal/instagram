from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q


class EmailOrUsernameBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None or password is None:
            return None
        User = get_user_model()
        users = User.objects.filter(Q(username=username) | Q(email__iexact=username))
        for user in users:
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
        return None
