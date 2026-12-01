from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from accounts.views import (RegisterView, UserDetailView, SubscribeView, UserSearchView,
                            UserChangeView, UserPasswordChangeView)

app_name = 'accounts'

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    path('search/', UserSearchView.as_view(), name='search'),
    path('change/', UserChangeView.as_view(), name='change'),
    path('password-change/', UserPasswordChangeView.as_view(), name='password_change'),
    path('<int:pk>/', UserDetailView.as_view(), name='detail'),
    path('<int:pk>/subscribe/', SubscribeView.as_view(), name='subscribe'),
]
