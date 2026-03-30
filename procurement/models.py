from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class ProcurementRequest(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Qoralama'),
        ('submitted', 'Yuborilgan'),
        ('approved', 'Tasdiqlangan'),
        ('rejected', 'Rad etilgan'),
        ('completed', 'Bajarilgan'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Sarlavha')
    description = models.TextField(verbose_name='Tavsif')
    requested_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='So\'rov yuboruvchi')
    department = models.CharField(max_length=100, verbose_name='Bo\'lim')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', verbose_name='Holati')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')
    
    class Meta:
        verbose_name = 'Xarid so\'rovi'
        verbose_name_plural = 'Xarid so\'rovlari'
        ordering = ['-created_at']
        
    def __str__(self):
        return self.title


class ProcurementItem(models.Model):
    procurement_request = models.ForeignKey(ProcurementRequest, on_delete=models.CASCADE, related_name='items', verbose_name='Xarid so\'rovi')
    item_name = models.CharField(max_length=200, verbose_name='Mahsulot nomi')
    description = models.TextField(blank=True, null=True, verbose_name='Tavsif')
    quantity = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Miqdori')
    unit = models.CharField(max_length=50, verbose_name='Birligi')
    estimated_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Taxminiy narx')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Jami narx')
    
    class Meta:
        verbose_name = 'Xarid mahsuloti'
        verbose_name_plural = 'Xarid mahsulotlari'
        
    def __str__(self):
        return f"{self.item_name} - {self.procurement_request.title}"


class PurchaseOrder(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Qoralama'),
        ('sent', 'Yuborilgan'),
        ('approved', 'Tasdiqlangan'),
        ('rejected', 'Rad etilgan'),
        ('completed', 'Bajarilgan'),
    ]
    
    procurement_request = models.ForeignKey(ProcurementRequest, on_delete=models.CASCADE, verbose_name='Xarid so\'rovi')
    supplier = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Yetkazib beruvchi')
    order_number = models.CharField(max_length=50, unique=True, verbose_name='Buyurtma raqami')
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Jami summa')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', verbose_name='Holati')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')
    
    class Meta:
        verbose_name = 'Xarid buyurtmasi'
        verbose_name_plural = 'Xarid buyurtmalari'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.order_number} - {self.supplier.username}"


class PurchaseOrderItem(models.Model):
    purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.CASCADE, related_name='items', verbose_name='Xarid buyurtmasi')
    procurement_item = models.ForeignKey(ProcurementItem, on_delete=models.CASCADE, verbose_name='Xarid mahsuloti')
    quantity = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Miqdori')
    unit_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Birlik narxi')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Jami narx')
    
    class Meta:
        verbose_name = 'Buyurtma mahsuloti'
        verbose_name_plural = 'Buyurtma mahsulotlari'
        
    def __str__(self):
        return f"{self.procurement_item.item_name} - {self.purchase_order.order_number}"
