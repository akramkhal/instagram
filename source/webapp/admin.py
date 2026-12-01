from django.contrib import admin
from webapp.models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'author', 'description', 'likes_count', 'comments_count', 'created_at']
    filter_horizontal = ['liked_by']

