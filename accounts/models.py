from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('manager', 'Manager'),
        ('procurement_officer', 'Xarid bo\'limi'),
        ('supplier', 'Yetkazib beruvchi'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='supplier', verbose_name='Rol')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='Telefon')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')
    
    class Meta:
        verbose_name = 'Foydalanuvchi'
        verbose_name_plural = 'Foydalanuvchilar'
        
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Foydalanuvchi')
    company_name = models.CharField(max_length=200, blank=True, null=True, verbose_name='Kompaniya nomi')
    address = models.TextField(blank=True, null=True, verbose_name='Manzil')
    tin = models.CharField(max_length=15, blank=True, null=True, verbose_name='STIR')
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0, verbose_name='Reyting')
    is_approved = models.BooleanField(default=False, verbose_name='Tasdiqlangan')
    
    class Meta:
        verbose_name = 'Foydalanuvchi profili'
        verbose_name_plural = 'Foydalanuvchi profillari'
        
    def __str__(self):
        return f"{self.user.username} profili"
