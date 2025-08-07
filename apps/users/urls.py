"""
URL configuration for user authentication endpoints.

This module defines the URL patterns for user registration and login
operations within the /auth/ namespace.
"""

from django.urls import path
from .adapters.input.views import RegisterView, LoginView

urlpatterns = [
    # User registration endpoint: POST /auth/register/
    path('register/', RegisterView.as_view(), name='register'),
    
    # User login endpoint: POST /auth/login/
    path('login/', LoginView.as_view(), name='login'),
]
