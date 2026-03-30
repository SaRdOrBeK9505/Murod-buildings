from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Supplier, SupplierDocument, SupplierRating


class SupplierDocumentInline(admin.TabularInline):
    model = SupplierDocument
    extra = 1


class SupplierRatingInline(admin.TabularInline):
    model = SupplierRating
    extra = 0
    readonly_fields = ('created_at',)


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'director_name', 'tin', 'phone', 'rating', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'rating', 'created_at')
    search_fields = ('company_name', 'director_name', 'tin', 'phone')
    ordering = ('-created_at',)
    inlines = [SupplierDocumentInline, SupplierRatingInline]
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('user', 'company_name', 'director_name', 'tin')}),
        (_('Kontakt ma\'lumotlari'), {'fields': ('phone', 'email', 'website', 'legal_address', 'actual_address')}),
        (_('Bank ma\'lumotlari'), {'fields': ('bank_account', 'bank_name')}),
        (_('Qo\'shimcha ma\'lumotlar'), {'fields': ('specialization', 'experience_years', 'rating', 'is_approved')}),
        (_('Muhim sanalar'), {'fields': ('created_at', 'updated_at')}),
    )
    
    readonly_fields = ('created_at', 'updated_at')


@admin.register(SupplierDocument)
class SupplierDocumentAdmin(admin.ModelAdmin):
    list_display = ('supplier', 'document_type', 'filename', 'uploaded_at')
    list_filter = ('document_type', 'uploaded_at')
    search_fields = ('supplier__company_name', 'filename', 'document_type')
    ordering = ('-uploaded_at',)
    readonly_fields = ('uploaded_at',)


@admin.register(SupplierRating)
class SupplierRatingAdmin(admin.ModelAdmin):
    list_display = ('supplier', 'tender', 'rating', 'rated_by', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('supplier__company_name', 'tender__title', 'rated_by__username')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
