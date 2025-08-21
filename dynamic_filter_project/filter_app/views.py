

# Create your views here.
from django.shortcuts import render
from django.db.models import Q
from .models import Product

def product_list(request):
    queryset = Product.objects.all()

    # Get filters from query params
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    name = request.GET.get('name')
    size = request.GET.get('size')

    # Apply dynamic filters with Q
    q = Q()
    if min_price:
        q &= Q(price__gte=min_price)
    if max_price:
        q &= Q(price__lte=max_price)
    if name:
        q &= Q(name__icontains=name)
    if size:
        q &= Q(size=size)

    queryset = queryset.filter(q)

    return render(request, 'filter_app/product_list.html', {'products': queryset})
