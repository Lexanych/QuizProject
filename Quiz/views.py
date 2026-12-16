from django.views.generic import ListView, DetailView, CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Count, Exists, OuterRef, Value, BooleanField

from .models import Quiz, QuizAttempt


class QuizListView(ListView):
    model = Quiz
    template_name = "quizlist.html"
    context_object_name = "quizzes"

    def get_queryset(self):
        queryset = (Quiz.objects.filter(is_published=True)
                    .select_related("author")
                    .prefetch_related("questions")
                    .annotate(attempt_count=Count("attempts")))
        if self.request.user.is_authenticated:
            user_attempts = QuizAttempt.objects.filter(
                quiz_id=OuterRef("pk"), user=self.request.user
            )
            queryset = queryset.annotate(has_passed=Exists(user_attempts))
        else:
            queryset = queryset.annotate(
                has_passed=Value(False, output_field=BooleanField())
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = sorted({q.text for q in context["quizzes"] if q.text})
        if self.request.user.is_authenticated:
            context["my_attempts"] = QuizAttempt.objects.filter(user=self.request.user).count()
            context["my_completed"] = QuizAttempt.objects.filter(user=self.request.user).values("quiz").distinct().count()
        else:
            context["my_attempts"] = 0
            context["my_completed"] = 0
        context["total_questions"] = sum(q.questions.count() for q in context["quizzes"])
        return context


class QuizDetailView(DetailView):
    model = Quiz
    template_name = "quizdetail.html"
    context_object_name = "quiz"

    def get_queryset(self):
        return Quiz.objects.filter(is_published=True).select_related("author").prefetch_related("questions")

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        questions = list(self.object.questions.all())
        if not questions:
            return render(request, self.template_name, {
                "quiz": self.object,
                "error": "У цій вікторині ще немає запитань.",
            })

        score = 0
        answers = {}
        for question in questions:
            selected = request.POST.get(f"question_{question.pk}", "")
            answers[question.pk] = selected
            if selected == question.correct_answer:
                score += 1

        attempt = QuizAttempt.objects.create(
            quiz=self.object,
            user=request.user if request.user.is_authenticated else None,
            score=score,
            total=len(questions),
        )
        if request.user.is_authenticated:
            self.object.participants.add(request.user)

        return render(request, self.template_name, {
            "quiz": self.object,
            "result": {"score": score, "total": len(questions), "attempt": attempt},
            "answers": answers,
        })


class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = "register.html"
    success_url = reverse_lazy("quiz:quiz_list")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class UserLoginView(LoginView):
    template_name = "login.html"
    authentication_form = AuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("quiz:quiz_list")


class UserLogoutView(LogoutView):
    next_page = reverse_lazy("quiz:quiz_list")


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "profile.html"
    login_url = reverse_lazy("quiz:login")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        attempts = QuizAttempt.objects.filter(user=self.request.user).select_related("quiz")
        context["recent_attempts"] = attempts[:10]
        context["attempts_count"] = attempts.count()
        context["completed_count"] = attempts.values("quiz").distinct().count()
        context["average_score"] = round(sum((a.score / a.total * 100) for a in attempts if a.total) / attempts.count()) if attempts.exists() else 0
        return context
