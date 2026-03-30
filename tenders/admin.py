from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Tender, TenderDocument, Bid, BidDocument


class TenderDocumentInline(admin.TabularInline):
    model = TenderDocument
    extra = 1
    readonly_fields = ('uploaded_at',)


class BidInline(admin.TabularInline):
    model = Bid
    extra = 0
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Tender)
class TenderAdmin(admin.ModelAdmin):
    list_display = ('title', 'project_type', 'status', 'estimated_budget', 'deadline', 'created_by', 'created_at')
    list_filter = ('status', 'project_type', 'created_at', 'deadline')
    search_fields = ('title', 'description', 'location')
    ordering = ('-created_at',)
    inlines = [TenderDocumentInline, BidInline]
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('title', 'description', 'project_type')}),
        (_('Moliyaviy ma\'lumotlar'), {'fields': ('estimated_budget',)}),
        (_('Vaqt va manzil'), {'fields': ('deadline', 'location')}),
        (_('Holat'), {'fields': ('status', 'created_by')}),
        (_('Muhim sanalar'), {'fields': ('created_at', 'updated_at')}),
    )
    
    readonly_fields = ('created_at', 'updated_at')


@admin.register(TenderDocument)
class TenderDocumentAdmin(admin.ModelAdmin):
    list_display = ('tender', 'filename', 'uploaded_at')
    list_filter = ('uploaded_at',)
    search_fields = ('tender__title', 'filename')
    ordering = ('-uploaded_at',)
    readonly_fields = ('uploaded_at',)


class BidDocumentInline(admin.TabularInline):
    model = BidDocument
    extra = 1
    readonly_fields = ('uploaded_at',)


@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = ('tender', 'supplier', 'price', 'delivery_period', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('tender__title', 'supplier__username', 'comment')
    ordering = ('-created_at',)
    inlines = [BidDocumentInline]
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('tender', 'supplier')}),
        (_('Taklif ma\'lumotlari'), {'fields': ('price', 'delivery_period', 'comment')}),
        (_('Holat'), {'fields': ('status',)}),
        (_('Muhim sanalar'), {'fields': ('created_at', 'updated_at')}),
    )
    
    readonly_fields = ('created_at', 'updated_at')


@admin.register(BidDocument)
class BidDocumentAdmin(admin.ModelAdmin):
    list_display = ('bid', 'filename', 'uploaded_at')
    list_filter = ('uploaded_at',)
    search_fields = ('bid__tender__title', 'bid__supplier__username', 'filename')
    ordering = ('-uploaded_at',)
    readonly_fields = ('uploaded_at',)
