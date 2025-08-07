"""
Integration tests for user authentication API endpoints.

This module tests user registration and login functionality,
including JWT token generation and validation scenarios.
"""

import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status

# --- Test Fixtures ---

@pytest.fixture
def api_client():
    """Create an unauthenticated API client for auth endpoints."""
    return APIClient()

# --- User Registration Tests ---

@pytest.mark.django_db
def test_register_success(api_client):
    """Test successful user registration."""
    url = "/auth/register/"
    data = {"username": "testuser", "password": "strongpass123"}
    
    response = api_client.post(url, data, format="json")
    
    # Verify successful registration
    assert response.status_code == status.HTTP_201_CREATED
    assert response.data["message"] == "User registered successfully"
    
    # Verify user was created in database
    assert User.objects.filter(username="testuser").exists()

@pytest.mark.django_db
def test_register_existing_username(api_client):
    """Test registration with already existing username."""
    # Create existing user
    User.objects.create_user(username="existinguser", password="pass123456")
    
    url = "/auth/register/"
    data = {"username": "existinguser", "password": "newpass123"}
    
    response = api_client.post(url, data, format="json")
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "username" in response.data

@pytest.mark.django_db
def test_register_short_password(api_client):
    """Test registration with password that's too short."""
    url = "/auth/register/"
    data = {"username": "testuser", "password": "short"}  # Less than 8 characters
    
    response = api_client.post(url, data, format="json")
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "password" in response.data

@pytest.mark.django_db
@pytest.mark.parametrize(
    "payload",
    [
        {"username": "", "password": "password123"},      # Empty username
        {"username": "user", "password": ""},            # Empty password
        {"password": "password123"},                      # Missing username
        {"username": "user"},                             # Missing password
        {},                                               # Empty payload
    ],
)
def test_register_missing_fields(api_client, payload):
    """Test registration with missing or empty required fields."""
    url = "/auth/register/"
    response = api_client.post(url, payload, format="json")
    assert response.status_code == status.HTTP_400_BAD_REQUEST

# --- User Login Tests ---

@pytest.mark.django_db
def test_login_success(api_client):
    """Test successful user login with JWT token generation."""
    # Create test user
    username = "loginuser"
    password = "mypassword123"
    User.objects.create_user(username=username, password=password)
    
    url = "/auth/login/"
    data = {"username": username, "password": password}
    
    response = api_client.post(url, data, format="json")
    
    # Verify successful login
    assert response.status_code == status.HTTP_200_OK
    assert "access" in response.data    # JWT access token
    assert "refresh" in response.data   # JWT refresh token

@pytest.mark.django_db
def test_login_invalid_credentials(api_client):
    """Test login with invalid username/password combination."""
    url = "/auth/login/"
    data = {"username": "nosuchuser", "password": "wrongpass"}
    
    response = api_client.post(url, data, format="json")
    
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert "error" in response.data

@pytest.mark.django_db
@pytest.mark.parametrize(
    "payload",
    [
        {"username": "", "password": "pass"},    # Empty username
        {"username": "user", "password": ""},   # Empty password
        {"password": "pass"},                    # Missing username
        {"username": "user"},                    # Missing password
        {},                                      # Empty payload
    ],
)
def test_login_missing_fields(api_client, payload):
    """Test login with missing or empty required fields."""
    url = "/auth/login/"
    response = api_client.post(url, payload, format="json")
    assert response.status_code == status.HTTP_400_BAD_REQUEST
