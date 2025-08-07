"""
URL configuration for expense management endpoints.

This module defines the URL patterns for expense CRUD operations
and summary analytics within the /expenses/ namespace.
"""

from django.urls import path
from .adapters.input.views import ExpenseView, SummaryView

urlpatterns = [
    # Expense CRUD operations: GET /expenses/ (list), POST /expenses/ (create)
    path('', ExpenseView.as_view(), name='expenses-list-create'),
    
    # Expense summary and analytics: GET /expenses/summary/
    path('summary/', SummaryView.as_view(), name='expenses-summary'),
]
