
from django.db import models
from django.contrib.auth.models import User


class Quiz(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name="Назва вікторини"
    )
    description = models.TextField(
        verbose_name="Опис"
    )
    date = models.DateField(
        verbose_name="Дата публікування"
    )
    time = models.TimeField(
        verbose_name="Час проходження"
    )
    text = models.CharField(
        max_length=200,
        verbose_name="тема вікторини"
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_quiz",
        verbose_name="Автор"
    )
    participants = models.ManyToManyField(
        User,
        blank=True,
        related_name="joined_quiz",
        verbose_name="Учасники"
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["user", "quiz"]
        verbose_name = "Вікторина"
        verbose_name_plural = "Вікторина"

    def __str__(self):
        return self.title
