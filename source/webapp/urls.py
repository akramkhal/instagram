from django.urls import path

from webapp.views import IndexView, PostCreateView, PostDetailView, CommentCreateView

app_name = 'webapp'

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('posts/add/', PostCreateView.as_view(), name='post_create'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('posts/<int:pk>/comments/add/', CommentCreateView.as_view(), name='comment_create'),
]
