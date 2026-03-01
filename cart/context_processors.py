# ============================================================
# CART - Context Processor
# Makes cart data available in all templates
# ============================================================

from .models import Cart


def cart_context(request):
    """Add cart count and items to template context."""
    cart_count = 0
    cart_total = 0
    cart_items = []

    if request.user.is_authenticated:
        cart_items = Cart.objects.filter(user=request.user).select_related('product')
    else:
        session_key = request.session.session_key
        if session_key:
            cart_items = Cart.objects.filter(session_key=session_key).select_related('product')

    cart_count = sum(item.quantity for item in cart_items)
    cart_total = sum(item.subtotal for item in cart_items)

    return {
        'cart_count': cart_count,
        'cart_total': cart_total,
        'cart_items_nav': cart_items[:5],  # Show first 5 in dropdown
    }
