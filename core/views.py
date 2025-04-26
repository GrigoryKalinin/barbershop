from django.shortcuts import render
from django.http import HttpResponse
from .data import *
from django.contrib.auth.decorators import login_required
from .models import Master, Review, Service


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
    return render(request, 'core/orders_list.html', {
        'orders': orders, 'title': 'Список заказов'
    })

@login_required
def order_detail(request, order_id: int):
    try:
        order = [o for o in orders if o["id"] == order_id][0]
    except IndexError:
        return HttpResponse(status=404)
    return render(request, "core/order_detail.html", {"title": f"Заказ №{order_id}", "order": order})