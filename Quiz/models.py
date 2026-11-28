from django.db import models
from django.contrib.auth.models import User


class Quiz(models.Model):
    title = models.CharField(max_length=100, verbose_name="Назва вікторини")
    description = models.TextField(verbose_name="Опис")
    date = models.DateField(verbose_name="Дата публікування")
    time = models.TimeField(verbose_name="Час проходження")
    text = models.CharField(max_length=200, verbose_name="Тема вікторини")
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="created_quiz",
        verbose_name="Автор"
    )
    participants = models.ManyToManyField(
        User, blank=True, related_name="joined_quiz", verbose_name="Учасники"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True, verbose_name="Опубліковано")

    class Meta:
        ordering = ["-date"]
        verbose_name = "Вікторина"
        verbose_name_plural = "Вікторини"

    def __str__(self):
        return self.title


class QuizQuestion(models.Model):
    ANSWER_CHOICES = [
        ("A", "Варіант A"),
        ("B", "Варіант B"),
        ("C", "Варіант C"),
        ("D", "Варіант D"),
    ]
    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="questions",
        verbose_name="Вікторина"
    )
    text = models.TextField(verbose_name="Текст запитання")
    option_a = models.CharField(max_length=255, verbose_name="Варіант A")
    option_b = models.CharField(max_length=255, verbose_name="Варіант B")
    option_c = models.CharField(max_length=255, verbose_name="Варіант C")
    option_d = models.CharField(max_length=255, verbose_name="Варіант D")
    correct_answer = models.CharField(
        max_length=1, choices=ANSWER_CHOICES, verbose_name="Правильна відповідь"
    )
    explanation = models.TextField(blank=True, verbose_name="Пояснення (необов'язково)")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Запитання"
        verbose_name_plural = "Запитання"

    def __str__(self):
        return f"{self.order + 1}. {self.text[:70]}"


class QuizAttempt(models.Model):
    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="attempts",
        verbose_name="Вікторина"
    )
    user = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="quiz_attempts", verbose_name="Користувач"
    )
    score = models.PositiveIntegerField(verbose_name="Набрано балів")
    total = models.PositiveIntegerField(verbose_name="Усього запитань")
    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата проходження")

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name = "Результат проходження"
        verbose_name_plural = "Результати проходження"

    def __str__(self):
        name = self.user.username if self.user else "Гість"
        return f"{self.quiz.title} — {name}: {self.score}/{self.total}"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nickname = models.CharField(max_length=100, blank=True)
    first_name = models.CharField(max_length=100, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)


class Profile(models.Model):
    avatar = models.ImageField(upload_to="ava_profile/", blank=True, null=True)
    bio = models.TextField(max_length=200, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)


class Like(models.Model):
    post = models.OneToOneField(Quiz, on_delete=models.CASCADE)
