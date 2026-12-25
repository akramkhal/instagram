from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, SAFE_METHODS
from rest_framework.response import Response
from rest_framework.views import APIView

from api.permissions import IsAuthor
from api.serializers import PostSerializer
from webapp.models import Post


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.order_by('-created_at')
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.request.method in SAFE_METHODS:
            return []
        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAuthor()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        post = serializer.save(author=self.request.user)
        profile = post.author.profile
        profile.posts_count += 1
        profile.save()

    def perform_destroy(self, instance):
        profile = instance.author.profile
        instance.delete()
        if profile.posts_count > 0:
            profile.posts_count -= 1
            profile.save()

    @action(detail=True, methods=['post', 'delete'])
    def like(self, request, pk=None):
        post = self.get_object()
        is_liked = post.liked_by.filter(pk=request.user.pk).exists()
        if request.method == 'POST' and not is_liked:
            post.liked_by.add(request.user)
            post.likes_count += 1
            post.save()
        elif request.method == 'DELETE' and is_liked:
            post.liked_by.remove(request.user)
            post.likes_count -= 1
            post.save()
        return Response({
            'likes_count': post.likes_count,
            'is_liked': post.liked_by.filter(pk=request.user.pk).exists(),
        })


class LogoutView(APIView):
    permission_classes = []

    def post(self, request, *args, **kwargs):
        user = request.user
        if user.is_authenticated:
            user.auth_token.delete()
        return Response({'status': 'ok'})
