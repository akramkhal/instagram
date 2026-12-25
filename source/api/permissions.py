from rest_framework.permissions import BasePermission


class IsAuthor(BasePermission):
    message = 'Изменять и удалять можно только свои записи.'

    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
