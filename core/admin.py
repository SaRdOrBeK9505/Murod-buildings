from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import ActivityLog, Notification, SystemSetting


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'object_type', 'description', 'ip_address', 'created_at')
    list_filter = ('action', 'object_type', 'created_at')
    search_fields = ('user__username', 'description', 'object_type')
    ordering = ('-created_at',)
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('user', 'action', 'description')}),
        (_('Obyekt ma\'lumotlari'), {'fields': ('object_type', 'object_id')}),
        (_('Texnik ma\'lumotlar'), {'fields': ('ip_address', 'user_agent')}),
        (_('Muhim sanalar'), {'fields': ('created_at',)}),
    )
    
    readonly_fields = ('created_at',)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'type', 'is_read', 'created_at')
    list_filter = ('type', 'is_read', 'created_at')
    search_fields = ('user__username', 'title', 'message')
    ordering = ('-created_at',)
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('user', 'title', 'message')}),
        (_('Holat'), {'fields': ('type', 'is_read')}),
        (_('Muhim sanalar'), {'fields': ('created_at',)}),
    )
    
    readonly_fields = ('created_at',)


@admin.register(SystemSetting)
class SystemSettingAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'description', 'updated_at')
    search_fields = ('key', 'description')
    ordering = ('key',)
    
    fieldsets = (
        (_('Asosiy ma\'lumotlar'), {'fields': ('key', 'value')}),
        (_('Tavsif'), {'fields': ('description',)}),
        (_('Muhim sanalar'), {'fields': ('created_at', 'updated_at')}),
    )
    
    readonly_fields = ('created_at', 'updated_at')
