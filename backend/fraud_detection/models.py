from django.db import models
from transactions.models import Transaction

class FraudAlert(models.Model):
    transaction = models.ForeignKey(Transaction, on_delete=models.CASCADE, related_name='fraud_alerts')
    risk_score = models.FloatField()
    is_fraudulent = models.BooleanField(default=False)
    detection_method = models.CharField(max_length=50, default='Rule-based')
    details = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'fraud_alerts'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Fraud Alert for {self.transaction.transaction_id} - Score: {self.risk_score}"