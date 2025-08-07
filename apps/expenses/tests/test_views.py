"""
Integration tests for expense API views.

This module tests the HTTP API endpoints for expense management,
including authentication, validation, and response formatting.
"""

import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User

# --- Test Fixtures ---

@pytest.fixture
def user(db):
    """Create a test user for authentication."""
    return User.objects.create_user(username='testuser', password='testpass123')

@pytest.fixture
def auth_client(user):
    """Create an authenticated API client with JWT token."""
    client = APIClient()
    refresh = RefreshToken.for_user(user)
    client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
    return client

# --- Expense Creation Tests ---

@pytest.mark.django_db
def test_create_expense(auth_client):
    """Test successful expense creation via API."""
    url = reverse('expenses-list-create')
    data = {
        "amount": "12.34",
        "category": "food"
    }
    
    response = auth_client.post(url, data, format='json')
    
    # Verify successful creation
    assert response.status_code == 201
    assert "amount" in response.data
    assert "category" in response.data
    assert "date" in response.data

@pytest.mark.django_db
def test_create_expense_invalid_data(auth_client):
    """Test expense creation with invalid data (negative amount)."""
    url = reverse('expenses-list-create')
    data = {
        "amount": "-10.00",  # Invalid: negative amount
        "category": "food"
    }
    
    response = auth_client.post(url, data, format='json')
    assert response.status_code == 400

# --- Expense Listing Tests ---

@pytest.mark.django_db
def test_list_expenses_empty(auth_client):
    """Test listing expenses when user has no expenses."""
    url = reverse('expenses-list-create')
    response = auth_client.get(url)
    
    assert response.status_code == 200
    assert response.data == []  # Should return empty list, not error

@pytest.mark.django_db
def test_list_expenses(auth_client):
    """Test listing expenses with existing data."""
    url = reverse('expenses-list-create')
    
    # Create some test expenses
    auth_client.post(url, {"amount": "10.00", "category": "transport"}, format='json')
    auth_client.post(url, {"amount": "20.00", "category": "food"}, format='json')

    # Test listing
    response = auth_client.get(url)
    
    assert response.status_code == 200
    assert isinstance(response.data, list)
    assert len(response.data) == 2
    
    # Verify response structure
    assert "amount" in response.data[0]
    assert "category" in response.data[0]
    assert "date" in response.data[0]

# --- Summary Tests ---

@pytest.mark.django_db
def test_summary_empty(auth_client):
    """Test summary endpoint when user has no expenses."""
    url_summary = reverse('expenses-summary')
    response = auth_client.get(url_summary)
    
    assert response.status_code == 200
    assert response.data == {"total": 0, "categories": {}}

@pytest.mark.django_db
def test_summary(auth_client):
    """Test summary calculation with multiple expenses and categories."""
    url_expenses = reverse('expenses-list-create')
    
    # Create test expenses with different categories
    auth_client.post(url_expenses, {"amount": "30.00", "category": "food"}, format='json')
    auth_client.post(url_expenses, {"amount": "20.00", "category": "transport"}, format='json')
    auth_client.post(url_expenses, {"amount": "50.00", "category": "food"}, format='json')

    # Test summary endpoint
    url_summary = reverse('expenses-summary')
    response = auth_client.get(url_summary)
    
    assert response.status_code == 200
    assert "total" in response.data
    assert "categories" in response.data
    
    # Verify calculations
    assert response.data["total"] == 100.0  # 30 + 20 + 50
    assert response.data["categories"]["food"] == 80.0  # 30 + 50
    assert response.data["categories"]["transport"] == 20.0

# --- Authentication Tests ---

@pytest.mark.django_db
def test_unauthorized_access():
    """Test that unauthenticated requests are rejected."""
    client = APIClient()  # No authentication
    url = reverse('expenses-list-create')
    
    response = client.get(url)
    assert response.status_code == 401
