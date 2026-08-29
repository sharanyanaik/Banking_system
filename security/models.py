from django.db import models
from accounts.models import User

class AuditLog(models.Model):
    ACTION_TYPES = [
        ('LOGIN', 'Login'),
        ('LOGOUT', 'Logout'),
        ('TRANSACTION', 'Transaction'),
        ('PROFILE_UPDATE', 'Profile Update'),
        ('PASSWORD_CHANGE', 'Password Change'),
        ('2FA_ENABLE', '2FA Enable'),
        ('2FA_DISABLE', '2FA Disable'),
        ('ACCOUNT_LOCK', 'Account Lock'),
        ('ACCOUNT_UNLOCK', 'Account Unlock'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='audit_logs')
    action_type = models.CharField(max_length=20, choices=ACTION_TYPES)
    description = models.TextField()
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    signature = models.TextField()
    
    class Meta:
        db_table = 'audit_logs'
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.user.username} - {self.action_type} at {self.timestamp}"
