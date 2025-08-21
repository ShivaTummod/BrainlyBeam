# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Product

def product_list(request):
    # Get filter values from request (if any)
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    min_size = request.GET.get('min_size')
    max_size = request.GET.get('max_size')

    products = Product.objects.all()

    # Apply filters dynamically
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    if min_size:
        products = products.filter(size__gte=min_size)
    if max_size:
        products = products.filter(size__lte=max_size)

    return render(request, 'products.html', {
        'products': products,
        'min_price': min_price,
        'max_price': max_price,
        'min_size': min_size,
        'max_size': max_size,
    })
