from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Supplier(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Foydalanuvchi')
    company_name = models.CharField(max_length=200, verbose_name='Kompaniya nomi')
    legal_address = models.TextField(verbose_name='Yuridik manzil')
    actual_address = models.TextField(verbose_name='Haqiqiy manzil')
    tin = models.CharField(max_length=15, unique=True, verbose_name='STIR')
    bank_account = models.CharField(max_length=50, blank=True, null=True, verbose_name='Bank hisob raqami')
    bank_name = models.CharField(max_length=200, blank=True, null=True, verbose_name='Bank nomi')
    director_name = models.CharField(max_length=100, verbose_name='Direktor F.I.O')
    phone = models.CharField(max_length=20, verbose_name='Telefon')
    email = models.EmailField(verbose_name='Email')
    website = models.URLField(blank=True, null=True, verbose_name='Veb-sayt')
    specialization = models.TextField(verbose_name='Mutaxassislik')
    experience_years = models.IntegerField(verbose_name='Tajriba yillari')
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0, verbose_name='Reyting')
    is_approved = models.BooleanField(default=False, verbose_name='Tasdiqlangan')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')
    
    class Meta:
        verbose_name = 'Yetkazib beruvchi'
        verbose_name_plural = 'Yetkazib beruvchilar'
        
    def __str__(self):
        return self.company_name


class SupplierDocument(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='documents', verbose_name='Yetkazib beruvchi')
    document_type = models.CharField(max_length=50, verbose_name='Hujjat turi')
    file = models.FileField(upload_to='supplier_documents/', verbose_name='Fayl')
    filename = models.CharField(max_length=255, verbose_name='Fayl nomi')
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name='Yuklangan vaqti')
    
    class Meta:
        verbose_name = 'Yetkazib beruvchi hujjati'
        verbose_name_plural = 'Yetkazib beruvchi hujjatlari'
        
    def __str__(self):
        return f"{self.supplier.company_name} - {self.document_type}"


class SupplierRating(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='ratings', verbose_name='Yetkazib beruvchi')
    tender = models.ForeignKey('tenders.Tender', on_delete=models.CASCADE, verbose_name='Tender', null=True, blank=True)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], verbose_name='Baholash')
    comment = models.TextField(blank=True, null=True, verbose_name='Izoh')
    rated_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Baholovchi')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    
    class Meta:
        verbose_name = 'Yetkazib beruvchi bahosi'
        verbose_name_plural = 'Yetkazib beruvchi baholari'
        unique_together = ['supplier', 'tender', 'rated_by']
        
    def __str__(self):
        return f"{self.supplier.company_name} - {self.rating}/5"
