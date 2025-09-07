from django.shortcuts import render
from .models import Product 


def product(request):
    return render(request,'product/product.html')

def products(request):
    pro = Product.objects.all()
    x={'pro':pro.order_by('price')}
    a={'pro',pro.filter(name__exact='iphone12')}
    b={'pro':pro.filter(name__contains='iphone')}
    c={'pro':pro.filter(price__in=[100,200,350,850])}
    d={'pro':pro.filter(price__range=[100,200,350,850])}
    
    
    return render(request,"product/products.html",x)




def all_products(request):
    products = Product.objects.all()
    
    # فلترة حسب الفئة
    category = request.GET.get('category')
    if category and category != 'all':
        products = products.filter(category=category)
    
    # فلترة حسب السعر
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    categories = Product.objects.values_list('category', flat=True).distinct()
    
    context = {
        'products': products,
        'categories': categories,
        'selected_category': category or 'all',
        'min_price': min_price or '',
        'max_price': max_price or '',
    }
    return render(request, 'product/all_products.html', context)


