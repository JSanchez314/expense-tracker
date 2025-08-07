import pytest
from rest_framework.test import APIRequestFactory
from rest_framework.response import Response
from rest_framework import status
from apps.users.adapters.input.exceptions import custom_exception_handler
from apps.expenses.domain.exceptions import InvalidExpenseData, ExpenseNotFound

def test_custom_exception_handler_invalid_expense_data():
    factory = APIRequestFactory()
    request = factory.get('/')
    
    exc = InvalidExpenseData("Test error message")
    response = custom_exception_handler(exc, {'request': request})
    
    assert isinstance(response, Response)
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.data == {"error": "Test error message"}

def test_custom_exception_handler_expense_not_found():
    factory = APIRequestFactory()
    request = factory.get('/')
    
    exc = ExpenseNotFound("Expense not found")
    response = custom_exception_handler(exc, {'request': request})
    
    assert isinstance(response, Response)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.data == {"error": "Expense not found"}

def test_custom_exception_handler_other_exception():
    factory = APIRequestFactory()
    request = factory.get('/')
    
    exc = ValueError("Some other error")
    response = custom_exception_handler(exc, {'request': request})
    
    # Should return None for non-custom exceptions, letting DRF handle them
    assert response is None