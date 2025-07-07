from django.views.generic.edit import CreateView, UpdateView
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView
from django.urls import reverse_lazy
from django.shortcuts import redirect, render
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView
from .forms import UserRegisterForm, UserLoginForm, UserPasswordChangeForm, UserProfileUpdateForm, CustomSetPasswordForm
from .models import User

class CustumPasswordResetView(PasswordResetView):
    template_name = 'users/password_reset_form.html'
    email_template_name = 'users/password_reset_email.html'
    success_url = reverse_lazy('users:password_reset_done')

class CustomPasswordResetDoneView(PasswordResetDoneView):
    """Кастомная реализация подтверждения сброса пароля."""
    template_name = 'users/password_reset_done.html'

class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    """Кастомная реализация подтверждения сброса пароля."""
    template_name = 'users/password_reset_confirm.html'
    form_class = CustomSetPasswordForm
    success_url = reverse_lazy('users:password_reset_complete')

class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    """Кастомная реализация страницы успешного сброса пароля."""
    template_name = 'users/password_reset_complete.html'

class UserRegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('landing')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('landing')
        return super().dispatch(request, *args, **kwargs)
    
    def form_valid(self, form):
        response = super().form_valid(form)
        user = self.object
        login(self.request, user)
        messages.success(self.request, f'{user.username}, вы успешно зарегистрировались!')
        return response
    
    def form_invalid(self, form):
        messages.error(self.request, 'Ошибка при регистрации. Пожалуйста, проверьте правильность введенных данных.')
        return super().form_invalid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Регистрация'
        return context
    
class UserLoginView(LoginView):
    template_name = 'users/login.html'
    form_class = UserLoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        messages.success(self.request, 'Вы успешно вошли в систему.')
        next_url = self.request.GET.get('next')
        return next_url or reverse_lazy('landing')
    
    def form_invalid(self, form):
        messages.error(self.request, 'Не верный логин или пароль.')
        return super().form_invalid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Авторизация'
        return context
    
class UserLogoutView(LogoutView):
    next_page = reverse_lazy('landing')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.success(request, 'Вы вышли из системы.')
        return super().dispatch(request, *args, **kwargs)

class UserProfileDetailView(LoginRequiredMixin, DetailView):
    model = User
    template_name = 'users/profile_detail.html'
    context_object_name = 'user_profile'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f'Профиль пользователя {self.object.username}'
        context['is_own_profile'] = self.request.user == self.object
        return context
    
class UserPasswordChangeView(LoginRequiredMixin, PasswordChangeView):
    """Представление для смены пароля пользователя."""

    template_name = "users/password_change_form.html"
    form_class = UserPasswordChangeForm

    def get_success_url(self):
        """Определяет URL для перенаправления после успешной смены пароля."""
        messages.success(self.request, "Ваш пароль был успешно изменен.")
        return reverse_lazy("users:profile_detail", kwargs={"pk": self.request.user.pk})

    def form_invalid(self, form):
        """Обрабатывает невалидную форму: выводит сообщение об ошибке."""
        messages.error(self.request, "Пожалуйста, исправьте ошибки при смене пароля.")
        return super().form_invalid(form)

    def get_context_data(self, **kwargs):
        """Добавляет заголовок страницы в контекст."""
        context = super().get_context_data(**kwargs)
        context["title"] = "Смена пароля"
        return context
    
class UserProfileUpdateView(LoginRequiredMixin, UpdateView):
    """Представление для обновления профиля пользователя."""

    model = User
    form_class = UserProfileUpdateForm
    template_name = "users/profile_update_form.html"

    def get_object(self, queryset=None):
        """Возвращает текущего аутентифицированного пользователя для редактирования."""
        return self.request.user

    def get_success_url(self):
        """Определяет URL для перенаправления после успешного обновления профиля."""
        messages.success(self.request, "Ваш профиль успешно обновлен.")
        return reverse_lazy("users:profile_detail", kwargs={"pk": self.request.user.pk})

    def form_invalid(self, form):
        """Обрабатывает невалидную форму: выводит сообщение об ошибке."""
        messages.error(self.request, "Пожалуйста, исправьте ошибки в форме.")
        return super().form_invalid(form)

    def get_context_data(self, **kwargs):
        """Добавляет заголовок страницы в контекст."""
        context = super().get_context_data(**kwargs)
        context["title"] = "Редактирование профиля"
        return context