from django.views.generic.edit import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.shortcuts import redirect, render
from django.contrib.auth import login
from django.contrib import messages
from .forms import UserRegisterForm, UserLoginForm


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
    
def profile_detail(request, pk):
    return render(request, 'users/profile_detail.html', {'pk': pk})