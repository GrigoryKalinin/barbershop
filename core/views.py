from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def landing(request):
    return HttpResponse("""<h1>Brutal</h1>
                        <p>Тут будут мастера и услуги</p>""")

def thanks(request):
    return render(request, 'core/thanks.html')