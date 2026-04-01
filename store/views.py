from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from django.core.paginator import Paginator,EmptyPage,PageNotAnInteger
from django.http import HttpResponse
from django.db.models import Q

def store(request, category_slug=None):
    categories = None
    products = None
    
    if category_slug is not None:
        category = get_object_or_404(Category, slug=category_slug)
        products = Product.objects.filter(category=category, is_availability=True)
        paginator = Paginator(products, 2)
        page=request.GET.get('page')
        paged_product=paginator.get_page(page)
        product_count = products.count()
    else:
        
        products = Product.objects.all().filter(is_availability=True).order_by('id')
        paginator = Paginator(products, 4)
        page=request.GET.get('page')
        paged_product=paginator.get_page(page)
        product_count = products.count()

    context = {
        'products': paged_product,
        'product_count': product_count,   
    }

    return render(request, 'store/store.html', context)


def product_detail(request, category_slug, product_slug):
    single_product = get_object_or_404(
        Product,
        category__slug=category_slug,
        slug=product_slug,
        is_availability=True
    )

    return render(request, 'store/product_detail.html', {
        'single_product': single_product
    })

    




def search(request):
    products = Product.objects.none()  
    product_count = 0 # default empty queryset

    if 'keyword' in request.GET:
        keyword = request.GET.get('keyword')
        if keyword:
            products = Product.objects.filter(
                Q(description__icontains=keyword) |
                Q(product_name__icontains=keyword)
            ).order_by('-created_date')
            product_count = products.count()

    context = {
        'products': products,
        "product_count":product_count
    }
    return render(request, 'store/store.html', context)
    

