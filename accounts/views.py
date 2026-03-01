# ============================================================
# ACCOUNTS - Views
# Register, Login, Logout, Profile, Order History
# ============================================================

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages

from .forms import RegisterForm, LoginForm, ProfileForm
from orders.models import Order
from cart.models import Cart
from products.models import Wishlist, Review


def register_view(request):
    """User registration view."""
    if request.user.is_authenticated:
        return redirect('products:home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Merge session cart to user cart
            session_key = request.session.session_key
            if session_key:
                Cart.objects.filter(session_key=session_key).update(
                    user=user, session_key=None
                )
            login(request, user)
            messages.success(request, f'Welcome to LUXE, {user.first_name}!')
            return redirect('products:home')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """User login view."""
    if request.user.is_authenticated:
        return redirect('products:home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            # Merge session cart to user cart
            session_key = request.session.session_key
            login(request, user)
            if session_key:
                session_items = Cart.objects.filter(session_key=session_key)
                for item in session_items:
                    existing = Cart.objects.filter(user=user, product=item.product).first()
                    if existing:
                        existing.quantity += item.quantity
                        existing.save()
                        item.delete()
                    else:
                        item.user = user
                        item.session_key = None
                        item.save()
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'products:home')
            return redirect(next_url)
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    """User logout view."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('products:home')


@login_required
def profile_view(request):
    """User profile dashboard."""
    recent_orders = Order.objects.filter(user=request.user)[:5]
    total_orders = Order.objects.filter(user=request.user).count()
    wishlist_count = Wishlist.objects.filter(user=request.user).count()
    review_count = Review.objects.filter(user=request.user).count()

    context = {
        'recent_orders': recent_orders,
        'total_orders': total_orders,
        'wishlist_count': wishlist_count,
        'review_count': review_count,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def edit_profile(request):
    """Edit user profile."""
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('accounts:profile')
    else:
        form = ProfileForm(instance=request.user)

    return render(request, 'accounts/edit_profile.html', {'form': form})


@login_required
def change_password(request):
    """Change user password."""
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password changed successfully!')
            return redirect('accounts:profile')
    else:
        form = PasswordChangeForm(request.user)

    # Style the form fields
    for field in form.fields.values():
        field.widget.attrs['class'] = 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-lg text-white focus:outline-none focus:border-gold transition-all duration-300'

    return render(request, 'accounts/change_password.html', {'form': form})


@login_required
def order_history(request):
    """View all orders."""
    orders = Order.objects.filter(user=request.user)
    return render(request, 'accounts/order_history.html', {'orders': orders})


@login_required
def order_detail(request, order_number):
    """View single order detail."""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, 'accounts/order_detail.html', {'order': order})
