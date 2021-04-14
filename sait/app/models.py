from django.db import models
from django.shortcuts import reverse
from django.contrib.auth.models import User
class Post(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
    )
    body = models.TextField()

    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return reverse('detail_post_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_post_url', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_post_url', kwargs={'pk': self.id})