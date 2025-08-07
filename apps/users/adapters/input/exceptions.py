"""
Custom exception handler for the expense tracker API.

This module provides centralized exception handling for domain-specific
errors, converting them to appropriate HTTP responses.
"""

from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from apps.expenses.domain.exceptions import InvalidExpenseData, ExpenseNotFound

def custom_exception_handler(exc, context):
    """
    Custom exception handler for domain-specific exceptions.
    
    This handler catches domain exceptions and converts them to
    appropriate HTTP responses with consistent error formatting.
    
    Args:
        exc: The exception instance that was raised
        context: Context information about the request
        
    Returns:
        Response: HTTP response with appropriate status code and error message
        None: If the exception should be handled by DRF's default handler
    """
    response = exception_handler(exc, context)

    if isinstance(exc, InvalidExpenseData):
        return Response(
            {"error": str(exc)}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if isinstance(exc, ExpenseNotFound):
        return Response(
            {"error": str(exc)}, 
            status=status.HTTP_404_NOT_FOUND
        )

    return response