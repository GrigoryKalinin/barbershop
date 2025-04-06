from django.shortcuts import render
from django.http import HttpResponse
from .data import *


# Create your views here.
def landing(request):
    masters_html = "<h2>Наши мастера:</h2><ul>"
    for master in masters:
        masters_html += f"<li>{master['name']}</li>"
    masters_html += "</ul>"

    services_html = "<h2>Наши услуги:</h2><ul>"
    for service in services:
        services_html += f"<li>{service}</li>"
    services_html += "</ul>"

    html_content = f"""
    <h1>Brutal</h1>
    {masters_html}
    {services_html}
    """
    
    return HttpResponse(html_content)

def thanks(request):
    return render(request, 'core/thanks.html')

def orders_list(request):  
    context = {
        'orders': orders, 'title': 'Список заказов'
    }
    return render(request, 'core/orders_list.html', context)

def order_detail(request, order_id: int):
    try:
        order = [o for o in orders if o["id"] == order_id][0]
    except IndexError:
        return HttpResponse(status=404)

    context = {"title": f"Заказ №{order_id}", "order": order}

    return render(request, "core/order_detail.html", context)