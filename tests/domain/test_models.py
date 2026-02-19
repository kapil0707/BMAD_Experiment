from datetime import datetime
import pytest
from pydantic import ValidationError
from src.domain.models import Expense

def test_create_valid_expense():
    # Given
    data = {
        "amount": 12.50,
        "description": "Lunch at Joe's",
        "tags": ["food", "ritual"],
        "timestamp": datetime(2026, 2, 19, 12, 0)
    }
    
    # When
    expense = Expense(**data)
    
    # Then
    assert expense.amount == 12.50
    assert expense.description == "Lunch at Joe's"
    assert expense.tags == ["food", "ritual"]
    assert expense.timestamp == data["timestamp"]

def test_expense_amount_must_be_positive():
    # Given
    data = {
        "amount": -5.0,
        "description": "Negative expense",
        "tags": ["invalid"],
        "timestamp": datetime.now()
    }
    
    # When / Then
    with pytest.raises(ValidationError):
        Expense(**data)

def test_expense_default_timestamp():
    # Given
    data = {
        "amount": 10.0,
        "description": "Coffee",
        "tags": ["caffeine"]
    }
    
    # When
    expense = Expense(**data)
    
    # Then
    assert isinstance(expense.timestamp, datetime)
