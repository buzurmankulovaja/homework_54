from django.shortcuts import render, get_object_or_404, redirect
from webapp.models import Product, Category

def products_view(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'product_list.html', context)

def product_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

def category_add_view(request):
    if request.method == 'GET':
        return render(request, 'category_add.html')

    name = request.POST.get('name')
    description = request.POST.get('description')
    Category.objects.create(name=name, description=description)
    return redirect('products_view')

def product_add_view(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        context = {
            'categories': categories
        }
        return render(request, 'product_add.html', context)
    elif request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        price = request.POST.get('price')
        image = request.POST.get('image')
        category = get_object_or_404(Category, id=category_id)

        product = Product.objects.create(
            name=name,
            description=description,
            category=category,
            price=price,
            image=image
        )
        return redirect('product_view', pk=product.id)

