# ============================================================
# PRODUCTS - Views
# Homepage, Shop, Product Detail, Wishlist, Newsletter
# ============================================================

from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from django.views.decorators.http import require_POST

from .models import (
    Product, Category, Brand, Review,
    Wishlist, NewsletterSubscriber, RecentlyViewed
)


def home(request):
    """Homepage with featured products, bestsellers, and categories."""
    featured_products = Product.objects.filter(
        is_featured=True, is_available=True
    ).select_related('brand', 'category')[:8]

    bestsellers = Product.objects.filter(
        is_bestseller=True, is_available=True
    ).select_related('brand', 'category')[:10]

    new_arrivals = Product.objects.filter(
        badge='new', is_available=True
    ).select_related('brand', 'category')[:6]

    categories = Category.objects.all()[:6]
    brands = Brand.objects.all()[:8]

    context = {
        'featured_products': featured_products,
        'bestsellers': bestsellers,
        'new_arrivals': new_arrivals,
        'categories': categories,
        'brands': brands,
    }
    return render(request, 'home.html', context)


def shop(request):
    """Shop page with filtering, sorting, and pagination."""
    products = Product.objects.filter(is_available=True).select_related('brand', 'category')
    categories = Category.objects.all()
    brands = Brand.objects.all()

    # Search
    query = request.GET.get('q', '')
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(brand__name__icontains=query)
        )

    # Filter by category
    category_slug = request.GET.get('category', '')
    if category_slug:
        products = products.filter(category__slug=category_slug)

    # Filter by brand
    brand_slug = request.GET.get('brand', '')
    if brand_slug:
        products = products.filter(brand__slug=brand_slug)

    # Filter by gender
    gender = request.GET.get('gender', '')
    if gender:
        products = products.filter(gender=gender)

    # Filter by fragrance type
    fragrance = request.GET.get('fragrance', '')
    if fragrance:
        products = products.filter(fragrance_type=fragrance)

    # Filter by price range
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Sorting
    sort = request.GET.get('sort', '-created_at')
    sort_options = {
        'price_low': 'price',
        'price_high': '-price',
        'newest': '-created_at',
        'name': 'name',
        'bestselling': '-is_bestseller',
    }
    products = products.order_by(sort_options.get(sort, '-created_at'))

    # Pagination
    paginator = Paginator(products, 12)
    page = request.GET.get('page', 1)
    products_page = paginator.get_page(page)

    context = {
        'products': products_page,
        'categories': categories,
        'brands': brands,
        'current_category': category_slug,
        'current_brand': brand_slug,
        'current_gender': gender,
        'current_fragrance': fragrance,
        'current_sort': sort,
        'query': query,
        'min_price': min_price,
        'max_price': max_price,
        'gender_choices': Product.GENDER_CHOICES,
        'fragrance_choices': Product.FRAGRANCE_CHOICES,
    }
    return render(request, 'shop.html', context)


def product_detail(request, slug):
    """Product detail page with reviews and related products."""
    product = get_object_or_404(
        Product.objects.select_related('brand', 'category'),
        slug=slug, is_available=True
    )

    # Track recently viewed
    if request.user.is_authenticated:
        RecentlyViewed.objects.update_or_create(
            user=request.user, product=product
        )
    elif request.session.session_key:
        RecentlyViewed.objects.update_or_create(
            session_key=request.session.session_key, product=product
        )

    # Reviews
    reviews = product.reviews.select_related('user').all()

    # Related products (same category or brand)
    related = Product.objects.filter(
        Q(category=product.category) | Q(brand=product.brand),
        is_available=True
    ).exclude(id=product.id).distinct()[:6]

    # Recently viewed
    recently_viewed = []
    if request.user.is_authenticated:
        recently_viewed = Product.objects.filter(
            recentlyviewed__user=request.user
        ).exclude(id=product.id)[:6]

    # Check wishlist
    in_wishlist = False
    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(
            user=request.user, product=product
        ).exists()

    context = {
        'product': product,
        'reviews': reviews,
        'related_products': related,
        'recently_viewed': recently_viewed,
        'in_wishlist': in_wishlist,
    }
    return render(request, 'product_detail.html', context)


@login_required
@require_POST
def add_review(request, slug):
    """Add a review for a product."""
    product = get_object_or_404(Product, slug=slug)

    # Check if user already reviewed
    if Review.objects.filter(product=product, user=request.user).exists():
        messages.warning(request, 'You have already reviewed this product.')
        return redirect('products:product_detail', slug=slug)

    rating = int(request.POST.get('rating', 5))
    title = request.POST.get('title', '')
    comment = request.POST.get('comment', '')

    Review.objects.create(
        product=product,
        user=request.user,
        rating=rating,
        title=title,
        comment=comment,
    )
    messages.success(request, 'Thank you for your review!')
    return redirect('products:product_detail', slug=slug)


@login_required
def toggle_wishlist(request, product_id):
    """Toggle product in/out of wishlist (AJAX)."""
    product = get_object_or_404(Product, id=product_id)
    wishlist_item, created = Wishlist.objects.get_or_create(
        user=request.user, product=product
    )

    if not created:
        wishlist_item.delete()
        return JsonResponse({'status': 'removed', 'message': 'Removed from wishlist'})

    return JsonResponse({'status': 'added', 'message': 'Added to wishlist'})


@login_required
def wishlist_view(request):
    """Display user's wishlist."""
    items = Wishlist.objects.filter(user=request.user).select_related('product', 'product__brand')
    return render(request, 'wishlist.html', {'wishlist_items': items})


@require_POST
def newsletter_subscribe(request):
    """Subscribe to newsletter (AJAX)."""
    email = request.POST.get('email', '')
    if email:
        _, created = NewsletterSubscriber.objects.get_or_create(email=email)
        if created:
            return JsonResponse({'status': 'success', 'message': 'Successfully subscribed!'})
        return JsonResponse({'status': 'exists', 'message': 'You are already subscribed.'})
    return JsonResponse({'status': 'error', 'message': 'Invalid email address.'})


def search(request):
    """Search products."""
    query = request.GET.get('q', '')
    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query) |
        Q(brand__name__icontains=query),
        is_available=True
    ).select_related('brand', 'category')

    paginator = Paginator(products, 12)
    page = request.GET.get('page', 1)
    products_page = paginator.get_page(page)

    context = {
        'products': products_page,
        'query': query,
    }
    return render(request, 'search_results.html', context)
