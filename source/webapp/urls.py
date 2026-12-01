from django.urls import path
from django.views.generic import TemplateView

from webapp.views import PostCreateView, PostDetailView

app_name = 'webapp'

urlpatterns = [
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('posts/add/', PostCreateView.as_view(), name='post_create'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
]
