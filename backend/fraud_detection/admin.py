from django.contrib import admin
from .models import FraudAlert

@admin.register(FraudAlert)
class FraudAlertAdmin(admin.ModelAdmin):
    list_display = ('transaction', 'risk_score', 'is_fraudulent', 'detection_method', 'created_at')
    list_filter = ('is_fraudulent', 'detection_method', 'created_at')
    readonly_fields = ('created_at',)
    search_fields = ('transaction__transaction_id',)