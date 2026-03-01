# ============================================================
# ORDERS - URL Configuration
# ============================================================

from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('apply-coupon/', views.apply_coupon, name='apply_coupon'),
    path('confirmation/<str:order_number>/', views.order_confirmation, name='order_confirmation'),
]
