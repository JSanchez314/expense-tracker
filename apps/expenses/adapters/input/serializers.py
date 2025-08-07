"""
Serializers for expense API input/output validation and formatting.

This module handles the conversion between JSON data and Python objects
for expense-related API operations.
"""

from rest_framework import serializers
from decimal import Decimal

class ExpenseInputSerializer(serializers.Serializer):
    """
    Serializer for validating expense creation input.
    
    Validates that the expense data meets business requirements
    before passing it to the application layer.
    """
    
    amount = serializers.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        min_value=Decimal('0.01'),
        help_text="Amount spent (must be positive, up to 99,999,999.99)"
    )
    
    category = serializers.CharField(
        max_length=255, 
        min_length=1,
        help_text="Category of the expense (e.g., Food, Transport)"
    )

    def validate_category(self, value):
        """
        Custom validation for category field.
        
        Ensures the category is not just whitespace.
        
        Args:
            value (str): The category value to validate
            
        Returns:
            str: The cleaned category value
            
        Raises:
            ValidationError: If category is empty or whitespace only
        """
        if not value.strip():
            raise serializers.ValidationError("Category cannot be empty")
        return value.strip()

class ExpenseOutputSerializer(serializers.Serializer):
    """
    Serializer for formatting expense data in API responses.
    
    Converts expense domain objects to JSON format for API consumers.
    """
    
    amount = serializers.DecimalField(
        max_digits=10, 
        decimal_places=2,
        help_text="Amount spent"
    )
    
    category = serializers.CharField(
        help_text="Category of the expense"
    )
    
    date = serializers.DateTimeField(
        help_text="When the expense was recorded"
    )
