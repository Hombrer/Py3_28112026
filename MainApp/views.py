from django.shortcuts import render
from MainApp.models import Item
from django.core.exceptions import ObjectDoesNotExist

def home(request):
    context = {
        "name": "Иванов Иван Николаевич",
        "email": "my_mail@mail.ru"
    }
    return render(request, "index.html", context=context)


def about(request):
    author = {
        "name": "Иван",
        "middle_name": "Петрович",
        "last_name": "Иванов",
        "phone": "8-923-600-01-02",
        "email": "vasya@mail.ru",
    }
    context = {
        "author": author
    }
    return render(request, "about.html", context)


def get_item(request, item_id: int):
    """Get item by id from db."""
    try:
        item = Item.objects.get(id=item_id) # поиск элемента по колонке id
    except ObjectDoesNotExist: # Item.DoesNotExist 
        return render(request, "errors.html", {'errors': [f"Item with id={item_id} not found."]})
    else:
        colors = []
        if item.colors.exists(): # есть ли хотя бы одно значение
            colors = item.colors.all()
        context = {
            "item": item,
            "colors": colors
        }
        return render(request, "item_page.html", context)
    

def get_items(request):
    """Get all items from db."""
    items = Item.objects.all()
    context = { "items": items }
    return render(request, "items_list.html", context)