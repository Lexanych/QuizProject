# Generated for quiz authoring and quiz attempts.
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ("Quiz", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name="quiz",
            name="is_published",
            field=models.BooleanField(default=True, verbose_name="Опубліковано"),
        ),
        migrations.AlterField(
            model_name="userprofile",
            name="nickname",
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.AlterField(
            model_name="userprofile",
            name="first_name",
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.AlterField(
            model_name="userprofile",
            name="date_of_birth",
            field=models.DateField(blank=True, null=True),
        ),
        migrations.AlterField(
            model_name="profile",
            name="country",
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.CreateModel(
            name="QuizQuestion",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("text", models.TextField(verbose_name="Текст запитання")),
                ("option_a", models.CharField(max_length=255, verbose_name="Варіант A")),
                ("option_b", models.CharField(max_length=255, verbose_name="Варіант B")),
                ("option_c", models.CharField(max_length=255, verbose_name="Варіант C")),
                ("option_d", models.CharField(max_length=255, verbose_name="Варіант D")),
                ("correct_answer", models.CharField(choices=[("A", "Варіант A"), ("B", "Варіант B"), ("C", "Варіант C"), ("D", "Варіант D")], max_length=1, verbose_name="Правильна відповідь")),
                ("explanation", models.TextField(blank=True, verbose_name="Пояснення (необов'язково)")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
                ("quiz", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="questions", to="Quiz.quiz", verbose_name="Вікторина")),
            ],
            options={
                "verbose_name": "Запитання",
                "verbose_name_plural": "Запитання",
                "ordering": ["order", "id"],
            },
        ),
        migrations.CreateModel(
            name="QuizAttempt",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("score", models.PositiveIntegerField(verbose_name="Набрано балів")),
                ("total", models.PositiveIntegerField(verbose_name="Усього запитань")),
                ("submitted_at", models.DateTimeField(auto_now_add=True, verbose_name="Дата проходження")),
                ("quiz", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="attempts", to="Quiz.quiz", verbose_name="Вікторина")),
                ("user", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="quiz_attempts", to=settings.AUTH_USER_MODEL, verbose_name="Користувач")),
            ],
            options={
                "verbose_name": "Результат проходження",
                "verbose_name_plural": "Результати проходження",
                "ordering": ["-submitted_at"],
            },
        ),
    ]
