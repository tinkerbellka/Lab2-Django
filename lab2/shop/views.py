from django.shortcuts import render

from .models import Cart


def cart_list(request):
    carts = Cart.objects.select_related('buyer').prefetch_related('products').all()
    return render(request, 'shop/carts.html', {'carts': carts})
