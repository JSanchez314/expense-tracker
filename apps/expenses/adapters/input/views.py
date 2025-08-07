"""
REST API views for expense management.

This module contains the input adapters that handle HTTP requests
and responses for expense-related operations.
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from apps.expenses.adapters.output.repositories import DjangoExpenseRepository
from apps.expenses.application.services import ExpenseService
from apps.expenses.domain.exceptions import InvalidExpenseData, ExpenseNotFound
from .serializers import ExpenseInputSerializer, ExpenseOutputSerializer

class ExpenseView(APIView):
    """
    API view for expense CRUD operations.
    
    Handles:
    - POST: Create a new expense
    - GET: List all expenses for the authenticated user
    """
    
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        Create a new expense.
        
        Expected payload:
        {
            "amount": "25.50",
            "category": "Food"
        }
        
        Returns:
            201: Expense created successfully
            400: Invalid input data
        """
        serializer = ExpenseInputSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            service = ExpenseService(DjangoExpenseRepository())
            expense = service.create_expense(request.user.id, serializer.validated_data)
            
            output_serializer = ExpenseOutputSerializer(expense)
            return Response(output_serializer.data, status=status.HTTP_201_CREATED)
        except InvalidExpenseData as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):
        """
        List all expenses for the authenticated user.
        
        Returns:
            200: List of expenses (empty list if none found)
        """
        try:
            service = ExpenseService(DjangoExpenseRepository())
            expenses = service.list_expenses(request.user.id)
            
            output_serializer = ExpenseOutputSerializer(expenses, many=True)
            return Response(output_serializer.data)
        except ExpenseNotFound:
            # Return empty list instead of error for better UX
            return Response([], status=status.HTTP_200_OK)

class SummaryView(APIView):
    """
    API view for expense summary and analytics.
    
    Provides aggregated data about user's expenses including
    total amount spent and breakdown by category.
    """
    
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Get expense summary for the authenticated user.
        
        Returns:
            200: Summary with total and category breakdown
            Example response:
            {
                "total": 150.75,
                "categories": {
                    "Food": 75.50,
                    "Transport": 25.25,
                    "Entertainment": 50.00
                }
            }
        """
        try:
            service = ExpenseService(DjangoExpenseRepository())
            summary = service.get_summary(request.user.id)
            return Response(summary)
        except ExpenseNotFound:
            # Return empty summary instead of error
            return Response({"total": 0, "categories": {}}, status=status.HTTP_200_OK)
