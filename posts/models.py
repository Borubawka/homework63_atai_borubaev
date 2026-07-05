from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

class Post(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posts",
        verbose_name="Автор",
    )
    image = models.ImageField(
        upload_to="posts/",
        verbose_name="Изображение",
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )
    likes_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Количество лайков",
    )
    comments_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Количество комментариев",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания",
    )

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.author.username} - {self.created_at:%d.%m.%Y %H:%M}"