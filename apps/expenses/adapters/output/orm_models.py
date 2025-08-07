"""
Django ORM models for expense persistence.

This module defines the database schema and ORM models used to persist
expense data in PostgreSQL.
"""

from django.db import models
from django.contrib.auth.models import User

class ExpenseModel(models.Model):
    """
    Django ORM model representing an expense in the database.
    
    This model defines the database schema for expenses and handles
    the persistence layer concerns like foreign keys and constraints.
    """
    
    # Foreign key to Django's built-in User model
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        help_text="User who owns this expense"
    )
    
    # Decimal field for precise monetary calculations
    amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        help_text="Amount spent (up to 99,999,999.99)"
    )
    
    # Category of the expense
    category = models.CharField(
        max_length=255,
        help_text="Category of the expense (e.g., Food, Transport)"
    )
    
    # Timestamp when the expense was created
    date = models.DateTimeField(
        auto_now_add=True,
        help_text="When the expense was recorded"
    )

    class Meta:
        db_table = 'expenses_expense'
        ordering = ['-date']  # Default ordering by date (newest first)
        
    def __str__(self):
        """String representation of the expense."""
        return f"{self.user.username} - {self.category}: ${self.amount}"