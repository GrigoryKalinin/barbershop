from django.shortcuts import render
from django.http import HttpResponse
from .data import *


# Create your views here.
def landing(request):
    return HttpResponse("""<h1>Brutal</h1>
                        <p>Тут будут мастера и услуги</p>""")

def thanks(request):
    return render(request, 'core/thanks.html')

def orders_list(request):  
    context = {
        'orders': orders, 'title': 'Список заказов'
    }
    return render(request, 'core/orders_list.html', context)

def order_detail(request):
    return render(request, 'core/order_detail.html')