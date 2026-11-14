
from django.views.generic import ListView, DetailView, CreateView, View
from django.shortcuts import redirect, render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView

from .models import Quiz


# Список усіх тестів
class QuizListView(ListView):
    model = Quiz
    template_name = 'quizlist.html'
    context_object_name = 'quizs'


# Детальна інформація про тест
class QuizDetailView(DetailView):
    model = Quiz
    template_name = 'quizdetail.html'
    context_object_name = 'quiz'


# Реєстрація користувача
class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'register.html'
    success_url = reverse_lazy('quiz:quiz_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


# Авторизація користувача
class UserLoginView(LoginView):
    template_name = 'login.html'
    authentication_form = AuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('quiz:quiz_list')


# Вихід із системи
class UserLogoutView(LogoutView):
    next_page = reverse_lazy('quiz:quiz_list')
