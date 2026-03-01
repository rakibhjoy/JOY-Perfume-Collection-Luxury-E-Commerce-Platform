# ============================================================
# CART - Views
# Add, update, remove cart items (supports AJAX)
# ============================================================

from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages

from products.models import Product
from .models import Cart


def _get_cart_items(request):
    """Helper to get cart items for current user or session."""
    if request.user.is_authenticated:
        return Cart.objects.filter(user=request.user).select_related('product', 'product__brand')
    else:
        if not request.session.session_key:
            request.session.create()
        return Cart.objects.filter(
            session_key=request.session.session_key
        ).select_related('product', 'product__brand')


def cart_view(request):
    """Display cart page."""
    cart_items = _get_cart_items(request)
    subtotal = sum(item.subtotal for item in cart_items)
    shipping = 0 if subtotal >= 100 else 10
    total = subtotal + shipping

    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    }
    return render(request, 'cart.html', context)


@require_POST
def add_to_cart(request):
    """Add product to cart (AJAX)."""
    product_id = request.POST.get('product_id')
    quantity = int(request.POST.get('quantity', 1))

    product = get_object_or_404(Product, id=product_id, is_available=True)

    if not product.in_stock:
        return JsonResponse({
            'status': 'error',
            'message': 'Product is out of stock.'
        })

    if request.user.is_authenticated:
        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
    else:
        if not request.session.session_key:
            request.session.create()
        cart_item, created = Cart.objects.get_or_create(
            session_key=request.session.session_key,
            product=product,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()

    # Get updated cart count
    cart_items = _get_cart_items(request)
    cart_count = sum(item.quantity for item in cart_items)
    cart_total = sum(item.subtotal for item in cart_items)

    return JsonResponse({
        'status': 'success',
        'message': f'{product.name} added to cart!',
        'cart_count': cart_count,
        'cart_total': float(cart_total),
    })


@require_POST
def update_cart(request):
    """Update cart item quantity (AJAX)."""
    item_id = request.POST.get('item_id')
    quantity = int(request.POST.get('quantity', 1))

    try:
        if request.user.is_authenticated:
            cart_item = Cart.objects.get(id=item_id, user=request.user)
        else:
            cart_item = Cart.objects.get(
                id=item_id, session_key=request.session.session_key
            )

        if quantity <= 0:
            cart_item.delete()
        else:
            cart_item.quantity = quantity
            cart_item.save()

        # Recalculate
        cart_items = _get_cart_items(request)
        cart_count = sum(item.quantity for item in cart_items)
        subtotal = sum(item.subtotal for item in cart_items)
        shipping = 0 if subtotal >= 100 else 10
        total = subtotal + shipping

        return JsonResponse({
            'status': 'success',
            'cart_count': cart_count,
            'subtotal': float(subtotal),
            'shipping': float(shipping),
            'total': float(total),
            'item_subtotal': float(cart_item.subtotal) if quantity > 0 else 0,
        })

    except Cart.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Item not found.'})


@require_POST
def remove_from_cart(request):
    """Remove item from cart (AJAX)."""
    item_id = request.POST.get('item_id')

    try:
        if request.user.is_authenticated:
            cart_item = Cart.objects.get(id=item_id, user=request.user)
        else:
            cart_item = Cart.objects.get(
                id=item_id, session_key=request.session.session_key
            )
        cart_item.delete()

        # Recalculate
        cart_items = _get_cart_items(request)
        cart_count = sum(item.quantity for item in cart_items)
        subtotal = sum(item.subtotal for item in cart_items)
        shipping = 0 if subtotal >= 100 else 10
        total = subtotal + shipping

        return JsonResponse({
            'status': 'success',
            'message': 'Item removed from cart.',
            'cart_count': cart_count,
            'subtotal': float(subtotal),
            'shipping': float(shipping),
            'total': float(total),
        })

    except Cart.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Item not found.'})
