from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

class Profile(models.Model):
    GENDER_CHOICES = [
        ("M", "Мужской"),
        ("F", "Женский"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="Пользователь",
    )
    avatar = models.ImageField(
        upload_to="avatars/",
        blank=True,
        null=True,
        verbose_name="Аватар",
    )
    about = models.TextField(
        blank=True,
        verbose_name="Информация о пользователе",
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Номер телефона",
    )
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        blank=True,
        verbose_name="Пол",
    )
    publications_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Количество публикаций",
    )
    followers_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Количество подписчиков",
    )
    following_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Количество подписок",
    )

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профили"

    def __str__(self):
        if self.user.first_name:
            return self.user.first_name
        return self.user.username