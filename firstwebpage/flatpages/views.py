from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    # Первоначальная версия с текстом
    # return HttpResponse(u'Привет, Мир!', content_type="text/plain")
    
    # После создания шаблонов:
    return render(request, 'index.html')

def hello(request):
    # Без указания типа ответа
    return HttpResponse(u'Привет, Мир!')