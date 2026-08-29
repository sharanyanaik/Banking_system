from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'transaction_type', 'amount', 'status', 'created_at')
    search_fields = ('transaction_id', 'reference', 'description')
    list_filter = ('transaction_type', 'status', 'created_at')
    readonly_fields = ('transaction_id', 'created_at')
    
    fieldsets = (
        ('Transaction Info', {
            'fields': ('transaction_id', 'transaction_type', 'amount', 'currency')
        }),
        ('Accounts', {
            'fields': ('source_account', 'destination_account')
        }),
        ('Status', {
            'fields': ('status', 'description', 'reference')
        }),
        ('Fraud Detection', {
            'fields': ('risk_score', 'is_fraudulent', 'fraud_indicators')
        }),
    )