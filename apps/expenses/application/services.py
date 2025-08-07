"""
Application layer services for expense management.

This module contains the business logic and use cases for expense operations.
It orchestrates domain objects and repository interactions while enforcing
business rules and validations.
"""

from apps.expenses.domain.models import Expense
from apps.expenses.domain.exceptions import InvalidExpenseData, ExpenseNotFound
from decimal import Decimal

class ExpenseService:
    """
    Service class that handles expense-related business operations.
    
    This service acts as the application layer, coordinating between
    the domain layer (business logic) and the infrastructure layer (database).
    """
    
    def __init__(self, expense_repository):
        """
        Initialize the service with a repository dependency.
        
        Args:
            expense_repository: Repository interface for expense persistence
        """
        self.expense_repository = expense_repository    

    def create_expense(self, user_id, data):
        """
        Create a new expense with validation.
        
        Args:
            user_id (int): ID of the user creating the expense
            data (dict): Expense data containing 'amount' and 'category'
            
        Returns:
            Expense: The created expense domain object
            
        Raises:
            InvalidExpenseData: If validation fails
        """
        if 'category' not in data or not data['category']:
            raise InvalidExpenseData("Category is required")
        
        if 'amount' not in data:
            raise InvalidExpenseData("Amount is required")
        
        amount = Decimal(str(data['amount']))
        if amount <= 0:
            raise InvalidExpenseData("Amount must be positive")
        
        expense = Expense(user_id, amount, data['category'])
        return self.expense_repository.save(expense)

    def list_expenses(self, user_id):
        """
        Retrieve all expenses for a specific user.
        
        Args:
            user_id (int): ID of the user whose expenses to retrieve
            
        Returns:
            list[Expense]: List of expense domain objects
            
        Raises:
            ExpenseNotFound: If no expenses exist for the user
        """
        expenses = self.expense_repository.get_by_user_id(user_id)
        if not expenses:
            raise ExpenseNotFound("No expenses found for this user")
        return expenses

    def get_summary(self, user_id):
        """
        Generate expense summary with totals and category breakdown.
        
        Args:
            user_id (int): ID of the user whose summary to generate
            
        Returns:
            dict: Summary containing 'total' and 'categories' breakdown
            
        Raises:
            ExpenseNotFound: If no expenses exist for the user
        """
        expenses = self.expense_repository.get_by_user_id(user_id)
        if not expenses:
            raise ExpenseNotFound("No expenses found for this user")
        
        total = sum(expense.amount for expense in expenses)
        categories = {}
        for expense in expenses:
            categories[expense.category] = categories.get(expense.category, 0) + expense.amount
            
        return {
            "total": float(total), 
            "categories": {k: float(v) for k, v in categories.items()}
        }
