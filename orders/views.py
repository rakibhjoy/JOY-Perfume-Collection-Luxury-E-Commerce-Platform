# ============================================================
# ORDERS - Views
# Checkout, Coupon, Order Confirmation
# ============================================================

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone

from cart.models import Cart
from products.models import Coupon
from .models import Order, OrderItem


@login_required
def checkout(request):
    """Checkout page with billing/shipping form."""
    cart_items = Cart.objects.filter(user=request.user).select_related('product', 'product__brand')

    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:cart_view')

    subtotal = sum(item.subtotal for item in cart_items)
    shipping = 0 if subtotal >= 100 else 10
    discount = 0
    coupon_id = request.session.get('coupon_id')
    if coupon_id:
        try:
            coupon = Coupon.objects.get(id=coupon_id)
            if coupon.is_valid:
                discount = (subtotal * coupon.discount_percentage) / 100
        except Coupon.DoesNotExist:
            pass
    total = subtotal + shipping - discount

    if request.method == 'POST':
        # Create order
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            address=request.POST.get('address', ''),
            city=request.POST.get('city', ''),
            state=request.POST.get('state', ''),
            zip_code=request.POST.get('zip_code', ''),
            country=request.POST.get('country', 'United States'),
            subtotal=subtotal,
            shipping_cost=shipping,
            total_price=total,
            payment_method=request.POST.get('payment_method', 'cod'),
            note=request.POST.get('note', ''),
        )

        # Apply coupon from session if exists
        coupon_id = request.session.get('coupon_id')
        if coupon_id:
            try:
                coupon = Coupon.objects.get(id=coupon_id)
                if coupon.is_valid:
                    discount = (subtotal * coupon.discount_percentage) / 100
                    order.coupon = coupon
                    order.discount_amount = discount
                    order.total_price = total - discount
                    order.save()
                    coupon.used_count += 1
                    coupon.save()
            except Coupon.DoesNotExist:
                pass
            del request.session['coupon_id']

        # Create order items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.effective_price,
            )
            # Update stock
            item.product.stock -= item.quantity
            item.product.save()

        # Clear cart
        cart_items.delete()

        messages.success(request, 'Order placed successfully!')
        return redirect('orders:order_confirmation', order_number=order.order_number)

    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'discount': discount,
        'total': total,
        'user': request.user,
    }
    return render(request, 'checkout.html', context)


@login_required
@require_POST
def apply_coupon(request):
    """Apply coupon code (AJAX)."""
    code = request.POST.get('coupon_code', '').strip().upper()

    try:
        coupon = Coupon.objects.get(code=code)
        if coupon.is_valid:
            request.session['coupon_id'] = coupon.id
            return JsonResponse({
                'status': 'success',
                'message': f'Coupon applied! {coupon.discount_percentage}% off',
                'discount_percentage': coupon.discount_percentage,
            })
        else:
            return JsonResponse({
                'status': 'error',
                'message': 'This coupon has expired or reached its usage limit.',
            })
    except Coupon.DoesNotExist:
        return JsonResponse({
            'status': 'error',
            'message': 'Invalid coupon code.',
        })


@login_required
def order_confirmation(request, order_number):
    """Order confirmation page."""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, 'order_confirmation.html', {'order': order})
