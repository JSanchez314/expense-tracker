"""
Domain exceptions for the expense management system.

These exceptions represent business rule violations and domain-specific errors
that can occur during expense operations.
"""

class ExpenseError(Exception):
    """Base exception for all expense-related domain errors."""
    
    def __init__(self, message=None):
        if message is None:
            message = "An error has occurred in the expense domain."
        super().__init__(message)

class ExpenseNotFound(ExpenseError):
    """Raised when trying to access an expense that doesn't exist."""
    
    def __init__(self, message=None):
        if message is None:
            message = "Expense not found."
        super().__init__(message)

class InvalidExpenseData(ExpenseError):
    """Raised when expense data violates business rules."""
    
    def __init__(self, message=None):
        if message is None:
            message = "Invalid or missing expense data."
        super().__init__(message)

class UnauthorizedAction(ExpenseError):
    """Raised when a user tries to perform an unauthorized action."""
    
    def __init__(self, message=None):
        if message is None:
            message = "You are not authorized to perform this action."
        super().__init__(message)