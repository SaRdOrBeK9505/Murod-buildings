from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class ActivityLog(models.Model):
    ACTION_CHOICES = [
        ('create', 'Yaratish'),
        ('update', 'Yangilash'),
        ('delete', 'O\'chirish'),
        ('login', 'Tizimga kirish'),
        ('logout', 'Tizimdan chiqish'),
        ('register', 'Ro\'yxatdan o\'tish'),
        ('bid_submit', 'Taklif yuborish'),
        ('bid_approve', 'Taklifni tasdiqlash'),
        ('bid_reject', 'Taklifni rad etish'),
        ('tender_publish', 'Tender e\'lon qilish'),
        ('tender_close', 'Tenderni yopish'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Foydalanuvchi')
    action = models.CharField(max_length=20, choices=ACTION_CHOICES, verbose_name='Harakat')
    description = models.TextField(verbose_name='Tavsif')
    object_type = models.CharField(max_length=50, verbose_name='Obyekt turi')
    object_id = models.PositiveIntegerField(verbose_name='Obyekt ID')
    ip_address = models.GenericIPAddressField(null=True, blank=True, verbose_name='IP manzil')
    user_agent = models.TextField(blank=True, null=True, verbose_name='User Agent')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    
    class Meta:
        verbose_name = 'Faoliyat logi'
        verbose_name_plural = 'Faoliyat loglari'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.user.username} - {self.get_action_display()}"


class Notification(models.Model):
    TYPE_CHOICES = [
        ('info', 'Ma\'lumot'),
        ('success', 'Muvaffaqiyat'),
        ('warning', 'Ogohlantirish'),
        ('error', 'Xato'),
        ('bid_received', 'Yangi taklif'),
        ('tender_published', 'Yangi tender'),
        ('bid_approved', 'Taklif tasdiqlandi'),
        ('bid_rejected', 'Taklif rad etildi'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Foydalanuvchi')
    title = models.CharField(max_length=200, verbose_name='Sarlavha')
    message = models.TextField(verbose_name='Xabar')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='info', verbose_name='Turi')
    is_read = models.BooleanField(default=False, verbose_name='O\'qilgan')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    
    class Meta:
        verbose_name = 'Bildirishnoma'
        verbose_name_plural = 'Bildirishnomalar'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.user.username} - {self.title}"


class SystemSetting(models.Model):
    key = models.CharField(max_length=100, unique=True, verbose_name='Kalit')
    value = models.TextField(verbose_name='Qiymat')
    description = models.TextField(blank=True, null=True, verbose_name='Tavsif')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')
    
    class Meta:
        verbose_name = 'Tizim sozlamasi'
        verbose_name_plural = 'Tizim sozlamalari'
        
    def __str__(self):
        return f"{self.key} = {self.value}"
