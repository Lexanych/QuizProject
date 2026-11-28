from django.views.generic import ListView, DetailView, CreateView
from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from django.utils import timezone

from .models import Quiz, QuizAttempt


class QuizListView(ListView):
    model = Quiz
    template_name = "quizlist.html"
    context_object_name = "quiz"

    def get_queryset(self):
        return Quiz.objects.filter(is_published=True).prefetch_related("questions")


class QuizDetailView(DetailView):
    model = Quiz
    template_name = "quizdetail.html"
    context_object_name = "quiz"

    def get_queryset(self):
        return Quiz.objects.filter(is_published=True).prefetch_related("questions")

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
