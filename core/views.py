from django.shortcuts import render
from django.http import HttpResponse
from .data import *
from django.contrib.auth.decorators import login_required
from .models import Master, Review, Service, Order
from django.shortcuts import get_object_or_404


# Create your views here.
def landing(request):
    services = Service.objects.all()
    masters = Master.objects.all()
    reviews = Review.objects.all()

    context = {
        'title': 'Бруталь',
        'services': services,
        'masters': masters,
        'reviews': reviews,
    }
    return render(request, 'core/landing.html', context)

def thanks(request):
    return render(request, 'core/thanks.html', {'title': 'Спасибо за заказ!'})

@login_required
def orders_list(request):  
    if request.method == 'GET':

        all_orders = (
            Order.objects.select_related('master').prefetch_related('services').all()
        )

        context = {
        "title": "Заказы",
        "orders": all_orders,
        }

        return render(request, "core/orders_list.html", context)
    # orders = Order.objects.all()
    # return render(request, 'core/orders_list.html', {
    #     'orders': orders, 'title': 'Список заказов'
    # })

@login_required
def order_detail(request, order_id: int):
    order = get_object_or_404(Order, id=order_id)

    # Если заказ не найден, возвращаем 404 - данные не найдены

    context = {"title": f"Заказ №{order_id}", "order": order}

    return render(request, "core/order_detail.html", context)