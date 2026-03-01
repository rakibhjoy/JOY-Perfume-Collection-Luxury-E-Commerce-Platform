# ============================================================
# CART - Models
# Shopping cart for authenticated and anonymous users
# ============================================================

from django.db import models
from django.conf import settings
from products.models import Product


class Cart(models.Model):
    """Shopping cart model."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='cart_items', null=True, blank=True
    )
    session_key = models.CharField(max_length=40, blank=True, null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [
            ('user', 'product'),
        ]

    def __str__(self):
        owner = self.user.username if self.user else self.session_key
        return f'{owner} - {self.product.name} x{self.quantity}'

    @property
    def subtotal(self):
        """Calculate line item subtotal."""
        return self.product.effective_price * self.quantity
