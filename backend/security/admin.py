from django.contrib import admin
from .models import AuditLog

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action_type', 'timestamp', 'ip_address')
    list_filter = ('action_type', 'timestamp')
    search_fields = ('user__username', 'description')
    readonly_fields = ('timestamp', 'signature')
    
    def has_add_permission(self, request):
        return False  # Prevent manual creation