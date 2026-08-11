from django.shortcuts import render
from django.http import HttpRequest

from .models import *

def all_menu(request: HttpRequest):
    all_product = Products.objects.all()
    categorys = Category.objects.all()
    context = {
        'product': all_product,
        'cat': categorys,
        'active_cat': None,
    }
    return render(request, 'main/index.html', context)


def category_filter(request: HttpRequest, cat_id: int):
    category = Category.objects.get(pk=cat_id)
    products = Products.objects.filter(category=category)
    categorys = Category.objects.all()
    context = {
        'product': products,
        'cat': categorys,
        'active_cat': category,
    }
    return render(request, 'main/index.html', context)


def one_product(request: HttpRequest, pr_id: int):
    product = Products.objects.get(pk=pr_id)
    similar = Products.objects.filter(category=product.category).exclude(id=product.id)
    context = {
        'pr': product,
        'similar': similar,
    }
    return render(request, 'main/detail.html', context)
