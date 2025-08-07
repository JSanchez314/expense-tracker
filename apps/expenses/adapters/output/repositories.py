"""
Output adapter for expense persistence using Django ORM.

This module implements the repository pattern to abstract database operations
and convert between domain objects and ORM models.
"""

from .orm_models import ExpenseModel
from apps.expenses.domain.models import Expense

class DjangoExpenseRepository:
    """
    Repository implementation using Django ORM for expense persistence.
    
    This class acts as an adapter between the domain layer and Django's ORM,
    handling the conversion between domain objects and database models.
    """
    
    def save(self, expense):
        """
        Persist an expense domain object to the database.
        
        Args:
            expense (Expense): Domain object to save
            
        Returns:
            Expense: Domain object with updated data from database
        """
        # Convert domain object to ORM model and save
        orm_obj = ExpenseModel.objects.create(
            user_id=expense.user_id,
            amount=expense.amount,
            category=expense.category
        )
        
        # Return a new domain object with the saved data (including auto-generated fields)
        return Expense(
            user_id=orm_obj.user_id,
            amount=orm_obj.amount,
            category=orm_obj.category,
            date=orm_obj.date
        )
    
    def get_by_user_id(self, user_id):
        """
        Retrieve all expenses for a specific user from the database.
        
        Args:
            user_id (int): ID of the user whose expenses to retrieve
            
        Returns:
            list[Expense]: List of expense domain objects ordered by date (newest first)
        """
        orm_expenses = ExpenseModel.objects.filter(user_id=user_id).order_by('-date')
        
        # Convert ORM models to domain objects
        return [
            Expense(
                user_id=exp.user_id,
                amount=exp.amount,
                category=exp.category,
                date=exp.date
            )
            for exp in orm_expenses
        ]
