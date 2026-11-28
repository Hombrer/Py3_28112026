from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def home(request):
    # from pprint import pprint # pretty print - красивый(вертикальный) вывод больших списков, словарей
    print("Я начала работать!")
    print(type(request))
    # pprint(vars(request)) # __dict__ - instance dict
    print(vars(request)['environ']['SERVER_NAME']) # __dict__ - instance dict
    print(vars(request)['environ']['SERVER_PORT']) # __dict__ - instance dict

    text = """
    <h1> "Изучаем django" </h1>
    <strong> Автор</strong>: <i> Иванов И.И. </i> 
    """
    return HttpResponse(text)