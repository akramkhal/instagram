from django.db import models
from django.contrib.auth import get_user_model

class Profile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Мужской'),
        ('female', 'Женский'),
    ]

    user = models.OneToOneField(get_user_model(), related_name='profile', on_delete=models.CASCADE,
                                verbose_name='Пользователь')
    avatar = models.ImageField(null=True, blank=True, upload_to='avatars', verbose_name='Аватар')
    about = models.TextField(max_length=500, null=True, verbose_name='Информация о пользователе')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Номер телефона')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, verbose_name='Пол')
    subscriptions = models.ManyToManyField(get_user_model(), related_name='subscribers', blank=True,
                                           verbose_name='Подписки')
    posts_count = models.PositiveIntegerField(default=0, verbose_name='Публикации')
    subscriptions_count = models.PositiveIntegerField(default=0, verbose_name='Подписки')
    subscribers_count = models.PositiveIntegerField(default=0, verbose_name='Подписчики')

    def __str__(self):
        return f'Профиль {self.user.username}'

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'



