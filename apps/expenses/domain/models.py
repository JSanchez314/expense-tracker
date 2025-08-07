from datetime import datetime

class Expense:
    """
    Domain model representing an expense entity.
    
    This is a pure domain object that contains the business logic
    and rules for expenses, independent of any infrastructure concerns.
    """
    
    def __init__(self, user_id, amount, category, date=None):
        """
        Initialize an expense instance.
        
        Args:
            user_id (int): ID of the user who owns this expense
            amount (Decimal): Amount of money spent
            category (str): Category of the expense (e.g., 'Food', 'Transport')
            date (datetime, optional): When the expense occurred. Defaults to now.
        """
        self.user_id = user_id
        self.amount = amount
        self.category = category
        self.date = date or datetime.now()
