from rest_framework import serializers

from webapp.models import Post


class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Post
        fields = ['id', 'author', 'image', 'description', 'likes_count', 'comments_count', 'created_at']
        read_only_fields = ['likes_count', 'comments_count']
