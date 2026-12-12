from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.

def check_colors(color):
    lst = ['green', 'red', 'blue', 'white', 'black', 'pink', 'brow']
    if color not in lst:
        raise ValidationError("Bad value for color")
    return color


class Color(models.Model):
    name = models.CharField(max_length=32, validators=[check_colors])

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(**args, **kwargs)

    def __repr__(self):
        return f'{self.__class__.__name__}("{self.name}")'

    def __str__(self):
        return f'{self.name.capitalize()}'


class Item(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    count = models.PositiveIntegerField()
    description= models.TextField(max_length=300, default='Описание элемента')
    colors = models.ManyToManyField(to=Color)

    def __str__(self):
        return f'{self.name}({self.brand})'

    