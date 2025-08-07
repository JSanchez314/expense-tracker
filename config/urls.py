"""
Main URL configuration for the Expense Tracker API.

This module defines the root URL patterns and includes app-specific
URL configurations for the expense management system.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin interface
    path('admin/', admin.site.urls),
    
    # User authentication endpoints (/auth/register/, /auth/login/)
    path('auth/', include('apps.users.urls')),
    
    # Expense management endpoints (/expenses/, /expenses/summary/)
    path('expenses/', include('apps.expenses.urls')),
]

