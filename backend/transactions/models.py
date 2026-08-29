from django.db import models
from accounts.models import Account
import uuid

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('DEPOSIT', 'Deposit'),
        ('WITHDRAWAL', 'Withdrawal'),
        ('TRANSFER', 'Transfer'),
        ('PAYMENT', 'Payment'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PROCESSING', 'Processing'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
        ('FLAGGED', 'Flagged'),
        ('REVERSED', 'Reversed'),
    ]
    
    transaction_id = models.CharField(max_length=50, unique=True, default=uuid.uuid4)
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    source_account = models.ForeignKey(Account, on_delete=models.PROTECT, 
                                       related_name='outgoing_transactions', null=True, blank=True)
    destination_account = models.ForeignKey(Account, on_delete=models.PROTECT,
                                           related_name='incoming_transactions', null=True, blank=True)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    description = models.TextField(null=True, blank=True)
    reference = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    risk_score = models.FloatField(default=0.0)
    fraud_indicators = models.JSONField(default=dict)
    is_fraudulent = models.BooleanField(default=False)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    location = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'transactions'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.transaction_id} - {self.transaction_type} - {self.amount}"