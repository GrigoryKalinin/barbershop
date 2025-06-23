from django.shortcuts import redirect, render
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.template.defaulttags import comment
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.db.models import Q, Prefetch, F
from django.views.generic import TemplateView, ListView, DetailView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin  
from .forms import ServiceForm, OrderForm, ReviewForm
from .data import *
from .models import Master, Review, Service, Order

# Create your views here.

class LandingPageView(TemplateView):
    template_name = 'core/landing.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Бруталь'
        context['services'] = Service.objects.all()
        context['masters'] = Master.objects.filter(is_active=True)
        context['reviews'] = Review.objects.filter(is_published=True)
        return context

class ThanksView(TemplateView):
    template_name = 'core/thanks.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        thanks_type = self.request.GET.get('type', 'default')

        if thanks_type == 'review':
            context['title'] = 'Отзыв принят'
            context['message'] = "Мы будем рады Вас видеть снова!"
        elif thanks_type == 'order':
            context['title'] = 'Заявка принята'
            context['message'] = "Мы свяжемся с Вами в ближайшее время!"
        else:
            context['title'] = 'Спасибо!'
            context['message'] = "Благодорим Вас, что выбрали наш сервис!"

        return context
    
class StaffRequiredMixin(UserPassesTestMixin):
    """
    Миксин для проверки, является ли пользователь сотрудником (is_staff).
    Если проверка не пройдена, пользователь перенаправляется на главную страницу
    с сообщением об ошибке.
    """

    def test_func(self):
        """Проверяет, аутентифицирован ли пользователь и является ли сотрудником."""
        return self.request.user.is_authenticated and self.request.user.is_staff

    def handle_no_permission(self):
        """Обрабатывает отсутствие прав доступа, показывая сообщение об ошибке."""
        messages.error(self.request, "У вас нет доступа к этому разделу.")
        return redirect("landing")

class OrderListView(StaffRequiredMixin, ListView):
    template_name = 'core/orders_list.html'
    model = Order
    context_object_name = 'orders'

    def get_queryset(self):
        queryset = Order.objects.select_related('master').prefetch_related('services').all()
        search_query = self.request.GET.get('search', None)

        if search_query:
            check_boxes = self.request.GET.getlist('search_in')
            filters = Q()

            if 'phone' in check_boxes:
                filters |= Q(phone__icontains=search_query)

            if 'name' in check_boxes:
                filters |= Q(client_name__icontains=search_query)
            
            if 'comment' in check_boxes:
                filters |= Q(comment__icontains=search_query)
            
            if filters:
                queryset = queryset.filter(filters)

        return queryset
        
class OrderDetailView(LoginRequiredMixin, StaffRequiredMixin, DetailView):
    model = Order
    template_name = 'core/order_detail.html'
    pk_url_kwarg = 'order_id'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('users:login')

        if not request.user.is_staff:
            messages.error(request, "У вас нет доступа к этой странице.")
            return redirect("landing")
        return super().dispatch(request, *args, **kwargs)

@login_required
def service_create(request):
    if request.method == "GET":
        form = ServiceForm()
        context = {
            "title": "Создание услуги",
            "form": form,
        }
        return render(request, "core/service_create.html", context)

    elif request.method == "POST":
        form = ServiceForm(request.POST)

        # Если форма валидна:
        if form.is_valid():
            # Получаем данные из формы
            name = form.cleaned_data.get("name")
            description = form.cleaned_data.get("description")
            price = form.cleaned_data.get("price")

            # Создаем новую услугу
            Service.objects.create(
                name=name,
                description=description,
                price=price,
            )

            return HttpResponse(
                f"Услуга {name} успешно создана!"
            )
        
        context = {
            "title": "Создание услуги",
            "form": form,
        }
        return render(request, "core/service_create.html", context)
    
def create_review(request):
    if request.method == 'GET':
        master_id = request.GET.get('master_id')
        if master_id:
            form = ReviewForm(initial={'master': master_id})
        else:
            form = ReviewForm()
            
        context = {
            'title': 'Оставить отзыв',
            'form': form,
            'button_text': 'Отправить',
        }
        return render(request, 'core/review_form.html', context)
    
    elif request.method == 'POST':
        form = ReviewForm(request.POST, request.FILES)

        if form.is_valid():
            review = form.save(commit=False)
            review.is_published = False
            review.save()

            return HttpResponseRedirect('/thanks/?type=review')
        
        context = {
            'title': 'Оставить отзыв',
            'form': form,
            'button_text': 'Отправить',
        }
        return render(request, 'core/review_form.html', context)

class MasterDetailView(DetailView):
    model = Master
    template_name = 'core/master_detail.html'
    context_object_name = 'master'
    pk_url_kwarg = 'master_id'

    def get_queryset(self):
        return Master.objects.prefetch_related(
            'services', 
            Prefetch('review_set', queryset=Review.objects.filter(is_published=True).order_by('-create_at'))
        )
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Получаем отзывы мастера (опубликованные, отсортированные по дате создания)
        master_reviews = Review.objects.filter(
            master=self.object, 
            is_published=True
        ).order_by('-create_at')
        
        context['master_reviews'] = master_reviews
        context['reviews'] = master_reviews  # оставляем для обратной совместимости
        context['services'] = self.object.services.all()
        context['title'] = f"Мастер {self.object.name}"  # используем name вместо first_name + last_name
        
        return context
        

def master_detail(request, master_id):
    master = get_object_or_404(Master, id=master_id)

    master_reviews = Review.objects.filter(master=master, is_published=True).order_by('-create_at')

    context = {
        "title": f"Мастер {master.name}",
        "master": master,
        'master_reviews': master_reviews,
    }

    return render(request, "core/master_detail.html", context)

def get_master_info(request):
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        master_id = request.GET.get('master_id')
        if master_id:
            try:
                master = Master.objects.get(pk=master_id)
                master_data = {
                    'id': master.id,
                    'experience': master.experience,
                    'services': list(master.services.values('id', 'name', 'price')),
                }
                return JsonResponse({'success': True, 'master': master_data})
            except Master.DoesNotExist:
                return JsonResponse({'success': False, 'error': 'Мастер не найден'})
        return JsonResponse({'success': False, 'error': 'Не указан ID мастера'})
    return JsonResponse({'success': False, 'error': 'Недопустимый запрос'})

def order_create(request):
    if request.method == 'GET':
        master_id = request.GET.get('master_id')
        if master_id:
            form = OrderForm(initial={'master': master_id})
        else:
            form = OrderForm()
        context = {
            'title': 'Записаться',
            'form': form,
            'button_text': 'Записаться',
        }
        return render(request, 'core/order_form.html', context)
    
    elif request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/thanks/?type=order')
        
        context = {
            'title': 'Записаться',
            'form': form,
            'button_text': 'Записаться',
        }
        return render(request, 'core/order_form.html', context)
    

def get_services_by_master(request, master_id):
    if request.method == 'GET':
        try:
            services = Service.objects.filter(masters__id=master_id).values('id', 'name', 'price', 'duration')
            return JsonResponse(list(services), safe=False)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Invalid request method'}, status=405)

