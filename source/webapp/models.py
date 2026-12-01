from django.contrib.auth import get_user_model
from django.db import models


class Post(models.Model):
    author = models.ForeignKey(get_user_model(), related_name='posts', on_delete=models.CASCADE,
                               verbose_name='Автор')
    image = models.ImageField(upload_to='posts', verbose_name='Картинка')
    description = models.TextField(max_length=2000, verbose_name='Описание')
    likes_count = models.PositiveIntegerField(default=0, verbose_name='Лайков')
    comments_count = models.PositiveIntegerField(default=0, verbose_name='Комментариев')
    liked_by = models.ManyToManyField(get_user_model(), related_name='liked_posts', blank=True,
                                      verbose_name='Лайкнули')
    liked_by = models.ManyToManyField(get_user_model(), related_name='liked_posts', blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'{self.author.username}: {self.description[:20]}'

    class Meta:
        verbose_name = 'Публикация'
        verbose_name_plural = 'Публикации'


class Comment(models.Model):
    post = models.ForeignKey('webapp.Post', related_name='comments', on_delete=models.CASCADE,
                             verbose_name='Публикация')
    author = models.ForeignKey(get_user_model(), related_name='comments', on_delete=models.CASCADE,
                               verbose_name='Автор')
    text = models.TextField(max_length=1000, verbose_name='Текст')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'{self.author.username}: {self.text[:20]}'

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

