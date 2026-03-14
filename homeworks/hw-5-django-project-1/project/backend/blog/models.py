from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    pass


class Post(models.Model):
    title = models.CharField(max_length=167, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Текст поста")
    # при удалении автора удаляются его посты
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_posts', blank=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    text = models.TextField(verbose_name="Текст комментария")
    # при удалении автора удаляются его комментарии
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_comments', blank=True)

    def __str__(self):
        return f"Комментарий от {self.author.username}"

