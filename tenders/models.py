from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Tender(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Qoralama'),
        ('published', 'E\'lon qilingan'),
        ('closed', 'Yopilgan'),
        ('awarded', 'G\'olib chiqarilgan'),
    ]
    
    PROJECT_TYPE_CHOICES = [
        ('building', 'Bino qurilishi'),
        ('renovation', 'Ta\'mirlash'),
        ('infrastructure', 'Infratuzilma'),
        ('other', 'Boshqa'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Sarlavha')
    description = models.TextField(verbose_name='Tavsif')
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPE_CHOICES, verbose_name='Loyiha turi')
    estimated_budget = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Taxminiy byudjet')
    deadline = models.DateField(verbose_name='Muddati')
    location = models.CharField(max_length=300, verbose_name='Manzil')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', verbose_name='Holati')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Yaratuvchi')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')
    
    class Meta:
        verbose_name = 'Tender'
        verbose_name_plural = 'Tenderlar'
        ordering = ['-created_at']
        
    def __str__(self):
        return self.title


class TenderDocument(models.Model):
    tender = models.ForeignKey(Tender, on_delete=models.CASCADE, related_name='documents', verbose_name='Tender')
    file = models.FileField(upload_to='tender_documents/', verbose_name='Fayl')
    filename = models.CharField(max_length=255, verbose_name='Fayl nomi')
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name='Yuklangan vaqti')
    
    class Meta:
        verbose_name = 'Tender hujjati'
        verbose_name_plural = 'Tender hujjatlari'
        
    def __str__(self):
        return f"{self.tender.title} - {self.filename}"


class Bid(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ko\'rib chiqilmoqda'),
        ('accepted', 'Qabul qilingan'),
        ('rejected', 'Rad etilgan'),
    ]
    
    tender = models.ForeignKey(Tender, on_delete=models.CASCADE, related_name='bids', verbose_name='Tender')
    supplier = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Yetkazib beruvchi')
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Narx')
    delivery_period = models.IntegerField(verbose_name='Yetkazib berish muddati (kun)')
    comment = models.TextField(blank=True, null=True, verbose_name='Izoh')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='Holati')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')
    
    class Meta:
        verbose_name = 'Taklif'
        verbose_name_plural = 'Takliflar'
        ordering = ['-created_at']
        unique_together = ['tender', 'supplier']
        
    def __str__(self):
        return f"{self.supplier.username} - {self.tender.title}"


class BidDocument(models.Model):
    bid = models.ForeignKey(Bid, on_delete=models.CASCADE, related_name='documents', verbose_name='Taklif')
    file = models.FileField(upload_to='bid_documents/', verbose_name='Fayl')
    filename = models.CharField(max_length=255, verbose_name='Fayl nomi')
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name='Yuklangan vaqti')
    
    class Meta:
        verbose_name = 'Taklif hujjati'
        verbose_name_plural = 'Taklif hujjatlari'
        
    def __str__(self):
        return f"{self.bid.supplier.username} - {self.filename}"
