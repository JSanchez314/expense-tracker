"""
Unit tests for expense application services.

This module tests the business logic layer of the expense management system,
using mock repositories to isolate the service layer from database concerns.
"""

import pytest
from decimal import Decimal
from apps.expenses.application.services import ExpenseService
from apps.expenses.domain.exceptions import InvalidExpenseData, ExpenseNotFound
from apps.expenses.domain.models import Expense

# --- Mock repository for testing ---

class FakeRepo:
    """
    Mock repository implementation for testing purposes.
    
    This fake repository stores expenses in memory and implements
    the same interface as the real repository for testing isolation.
    """
    
    def __init__(self, expenses=None):
        """Initialize with optional pre-existing expenses."""
        self.expenses = expenses or []

    def save(self, expense):
        """Save an expense to the in-memory store."""
        self.expenses.append(expense)
        return expense

    def get_by_user_id(self, user_id):
        """Retrieve expenses for a specific user."""
        return [e for e in self.expenses if e.user_id == user_id]


# --- Service Layer Tests ---

def test_create_expense_success():
    """Test successful expense creation with valid data."""
    service = ExpenseService(FakeRepo())
    expense = service.create_expense(user_id=1, data={"amount": "10.50", "category": "Food"})
    
    # Verify the expense was created correctly
    assert expense.amount == Decimal("10.50")
    assert expense.category == "Food"
    assert expense.user_id == 1

def test_create_expense_missing_category():
    """Test that expense creation fails when category is missing."""
    service = ExpenseService(FakeRepo())
    
    with pytest.raises(InvalidExpenseData) as exc:
        service.create_expense(user_id=1, data={"amount": "10.0"})
    
    assert "Category is required" in str(exc.value)

def test_create_expense_empty_category():
    """Test that expense creation fails when category is empty string."""
    service = ExpenseService(FakeRepo())
    
    with pytest.raises(InvalidExpenseData) as exc:
        service.create_expense(user_id=1, data={"amount": "10.0", "category": ""})
    
    assert "Category is required" in str(exc.value)

def test_create_expense_negative_amount():
    """Test that expense creation fails with negative amounts."""
    service = ExpenseService(FakeRepo())
    
    with pytest.raises(InvalidExpenseData):
        service.create_expense(user_id=1, data={"category": "Food", "amount": "-100"})

def test_create_expense_zero_amount():
    """Test that expense creation fails with zero amount."""
    service = ExpenseService(FakeRepo())
    
    with pytest.raises(InvalidExpenseData):
        service.create_expense(user_id=1, data={"category": "Food", "amount": "0"})

def test_list_expenses_raises_if_empty():
    """Test that listing expenses raises exception when no expenses exist."""
    service = ExpenseService(FakeRepo())
    
    with pytest.raises(ExpenseNotFound):
        service.list_expenses(user_id=99)

def test_list_expenses_success():
    """Test successful expense listing with existing expenses."""
    # Setup test data
    expenses = [
        Expense(1, Decimal("10.0"), "Food"), 
        Expense(1, Decimal("20.0"), "Transport")
    ]
    service = ExpenseService(FakeRepo(expenses))
    
    # Test the service
    result = service.list_expenses(user_id=1)
    assert len(result) == 2

def test_get_summary_with_no_expenses():
    """Test that summary generation raises exception when no expenses exist."""
    service = ExpenseService(FakeRepo())
    
    with pytest.raises(ExpenseNotFound):
        service.get_summary(user_id=1)

def test_get_summary_success():
    """Test successful summary generation with expense categorization."""
    # Setup test data with multiple categories
    expenses = [
        Expense(1, Decimal("10.0"), "Food"), 
        Expense(1, Decimal("20.0"), "Transport"),
        Expense(1, Decimal("15.0"), "Food")  # Additional Food expense
    ]
    service = ExpenseService(FakeRepo(expenses))
    
    # Test summary calculation
    summary = service.get_summary(user_id=1)
    
    # Verify total calculation
    assert summary["total"] == 45.0
    
    # Verify category breakdown
    assert summary["categories"]["Food"] == 25.0  # 10.0 + 15.0
    assert summary["categories"]["Transport"] == 20.0
