from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, Account

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone_number', 'password', 'is_verified', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            phone_number=validated_data.get('phone_number', ''),
            password=validated_data['password']
        )
        return user

class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ['id', 'account_number', 'account_type', 'balance', 'currency', 'status', 'created_at']
        read_only_fields = ['id', 'account_number', 'balance', 'created_at']