"""
Serializers for user authentication API operations.

This module handles validation and formatting for user registration
and login requests.
"""

from rest_framework import serializers
from django.contrib.auth.models import User

class RegisterSerializer(serializers.Serializer):
    """
    Serializer for user registration validation.
    
    Validates username uniqueness and password strength requirements.
    """
    
    username = serializers.CharField(
        max_length=150,
        help_text="Unique username for the account"
    )
    
    password = serializers.CharField(
        min_length=8, 
        write_only=True,
        help_text="Password must be at least 8 characters long"
    )

    def validate_username(self, value):
        """
        Validate that the username is unique.
        
        Args:
            value (str): The username to validate
            
        Returns:
            str: The validated username
            
        Raises:
            ValidationError: If username already exists
        """
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists")
        return value

class LoginSerializer(serializers.Serializer):
    """
    Serializer for user login validation.
    
    Simple validation for username and password fields.
    """
    
    username = serializers.CharField(
        help_text="Username for authentication"
    )
    
    password = serializers.CharField(
        write_only=True,
        help_text="User password"
    )
