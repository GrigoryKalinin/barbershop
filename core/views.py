from calendar import c
from re import search
from django.shortcuts import redirect, render
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.template.defaulttags import comment
from .data import *
from django.contrib.auth.decorators import login_required
from .models import Master, Review, Service, Order
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .forms import ServiceForm, OrderForm, ReviewForm

# Create your views here.
def landing(request):
    services = Service.objects.all()
    masters = Master.objects.filter(is_active=True)
    reviews = Review.objects.filter(is_published=True)

    context = {
        'title': 'Бруталь',
        'services': services,
        'masters': masters,
        'reviews': reviews,
    }
    return render(request, 'core/landing.html', context)

def thanks(request):
    thanks_type = request.GET.get('type', 'default')

    if thanks_type == 'review':
        title = 'Отзыв принят'
        message = "Мы будем рады Вас видеть снова!"

    else:
        title = 'Заявка принята'
        message = "Мы свяжемся с Вами в ближайшее время!"

    context = {
        'title': title,
        'message': message,
    }

    return render(request, 'core/thanks.html', context)

@login_required
def orders_list(request):  
    if request.method == 'GET':

        all_orders = (
            Order.objects.select_related('master').prefetch_related('services').all()
        )

        search_query = request.GET.get('search', None)

        if search_query:
            check_boxes = request.GET.getlist('search_in')

            filters = Q()

            if 'phone' in check_boxes:
                filters |= Q(phone__icontains=search_query)

            if 'name' in check_boxes:
                filters |= Q(client_name__icontains=search_query)

            if 'comment' in check_boxes:
                filters |= Q(comment__icontains=search_query)

            if filters:
                all_orders = all_orders.filter(filters)

        context = {
        "title": "Заказы",
        "orders": all_orders,
        }

        return render(request, "core/orders_list.html", context)

@login_required
def order_detail(request, order_id: int):
    order = get_object_or_404(Order, id=order_id)

    context = {"title": f"Заказ №{order_id}", "order": order}

    return render(request, "core/order_detail.html", context)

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
            order = form.save(commit=False)
            order.is_published = False
            order.save()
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

