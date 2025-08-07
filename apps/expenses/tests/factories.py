import factory
from django.contrib.auth.models import User
from apps.expenses.adapters.output.orm_models import ExpenseModel
from decimal import Decimal

class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User
    
    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")

class ExpenseFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = ExpenseModel
    
    user = factory.SubFactory(UserFactory)
    amount = factory.LazyFunction(lambda: Decimal("10.50"))
    category = "Food"