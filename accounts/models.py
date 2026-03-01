# ============================================================
# ACCOUNTS - Custom User Model
# Extended user with profile fields
# ============================================================

from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    """Extended user model for perfume store."""
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    zip_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, blank=True, default='United States')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.username

    @property
    def full_address(self):
        parts = [self.address, self.city, self.state, self.zip_code, self.country]
        return ', '.join(p for p in parts if p)
