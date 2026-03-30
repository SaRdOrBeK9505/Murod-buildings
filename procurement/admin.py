from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import ProcurementRequest, ProcurementItem, PurchaseOrder, PurchaseOrderItem


class ProcurementItemInline(admin.TabularInline):
    model = ProcurementItem
    extra = 1


@admin.register(ProcurementRequest)
class ProcurementRequestAdmin(admin.ModelAdmin):
    list_display = ('title', 'department', 'status', 'requested_by', 'created_at')
    list_filter = ('status', 'department', 'created_at')
    search_fields = ('title', 'description', 'requested_by__username')
    ordering = ('-created_at',)
    inlines = [ProcurementItemInline]
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('title', 'description', 'department')}),
        (_('Holat'), {'fields': ('status', 'requested_by')}),
        (_('Muhim sanalar'), {'fields': ('created_at', 'updated_at')}),
    )
    
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ProcurementItem)
class ProcurementItemAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'procurement_request', 'quantity', 'unit', 'estimated_price', 'total_price')
    list_filter = ('procurement_request', 'unit')
    search_fields = ('item_name', 'description')
    ordering = ('-procurement_request__created_at',)


class PurchaseOrderItemInline(admin.TabularInline):
    model = PurchaseOrderItem
    extra = 1


@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'procurement_request', 'supplier', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('order_number', 'supplier__username', 'procurement_request__title')
    ordering = ('-created_at',)
    inlines = [PurchaseOrderItemInline]
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('order_number', 'procurement_request', 'supplier')}),
        (_('Moliyaviy ma\'lumotlar'), {'fields': ('total_amount',)}),
        (_('Holat'), {'fields': ('status',)}),
        (_('Muhim sanalar'), {'fields': ('created_at', 'updated_at')}),
    )
    
    readonly_fields = ('created_at', 'updated_at')


@admin.register(PurchaseOrderItem)
class PurchaseOrderItemAdmin(admin.ModelAdmin):
    list_display = ('purchase_order', 'procurement_item', 'quantity', 'unit_price', 'total_price')
    list_filter = ('purchase_order',)
    search_fields = ('purchase_order__order_number', 'procurement_item__item_name')
    ordering = ('-purchase_order__created_at',)
