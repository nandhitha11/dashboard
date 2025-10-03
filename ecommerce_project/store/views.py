from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Offer
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Home Page
def home(request):
    categories = Category.objects.all()
    featured_products = Product.objects.filter(is_featured=True, available=True)
    offers = Offer.objects.filter(active=True)
    return render(request, 'store/home.html', {
        'categories': categories,
        'featured_products': featured_products,
        'offers': offers
    })

# Product Detail Page
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'store/product_detail.html', {'product': product})

# Category Page
def category_view(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category, available=True)
    return render(request, 'store/category.html', {'products': products, 'category': category})

# Offers Page
def offers_view(request):
    offers = Offer.objects.filter(active=True)
    return render(request, 'store/offers.html', {'offers': offers})

# Search
def search(request):
    query = request.GET.get('q')
    results = Product.objects.filter(
        Q(name__icontains=query) | Q(description__icontains=query),
        available=True
    )
    categories = Category.objects.all()
    return render(request, 'store/search_results.html', {'products': results, 'categories': categories, 'query': query})

# Cart Simulation
@login_required(login_url='login')
def cart_view(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0
    for product_id, qty in cart.items():
        product = get_object_or_404(Product, id=product_id)
        products.append({'product': product, 'quantity': qty, 'subtotal': product.get_price()*qty})
        total += product.get_price()*qty
    return render(request, 'store/cart.html', {'products': products, 'total': total})

@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1
    request.session['cart'] = cart
    return redirect('cart')

@login_required(login_url='login')
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('cart')
