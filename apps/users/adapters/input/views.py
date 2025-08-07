"""
Authentication API views for user registration and login.

This module handles user authentication operations including
registration and JWT token-based login.
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, LoginSerializer
from django.contrib.auth.models import User

class RegisterView(APIView):
    """
    API view for user registration.
    
    Allows new users to create accounts with username and password.
    No authentication required for this endpoint.
    """
    
    permission_classes = [AllowAny]

    def post(self, request):
        """
        Register a new user account.
        
        Expected payload:
        {
            "username": "newuser",
            "password": "securepassword123"
        }
        
        Returns:
            201: User created successfully
            400: Invalid input data or username already exists
        """
        serializer = RegisterSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        User.objects.create_user(username=username, password=password)

        return Response(
            {'message': 'User registered successfully'}, 
            status=status.HTTP_201_CREATED
        )

class LoginView(APIView):
    """
    API view for user authentication and JWT token generation.
    
    Authenticates users and returns JWT access and refresh tokens
    for subsequent API requests.
    """
    
    permission_classes = [AllowAny]

    def post(self, request):
        """
        Authenticate user and return JWT tokens.
        
        Expected payload:
        {
            "username": "existinguser",
            "password": "userpassword"
        }
        
        Returns:
            200: Authentication successful with JWT tokens
            400: Invalid input data
            401: Invalid credentials
        """
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(username=username, password=password)
        if user is None:
            return Response(
                {'error': 'Invalid credentials'}, 
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
