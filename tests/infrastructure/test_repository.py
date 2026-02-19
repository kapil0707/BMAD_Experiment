import os
import pytest
from src.domain.models import Expense
from src.infrastructure.repository import ExpenseRepository

@pytest.fixture
def repo(tmp_path):
    # Setup a temporary database for testing
    db_file = tmp_path / "test_ledger.json"
    return ExpenseRepository(str(db_file))

def test_save_and_retrieve_expense(repo):
    # Given
    expense = Expense(
        amount=50.0,
        description="Test expense",
        tags=["test"]
    )
    
    # When
    repo.save(expense)
    all_expenses = repo.get_all()
    
    # Then
    assert len(all_expenses) == 1
    retrieved = all_expenses[0]
    assert retrieved.amount == expense.amount
    assert retrieved.description == expense.description
    assert retrieved.tags == expense.tags
    # Timestamps should be equal down to microsecond if ISO formatted correctly
    assert retrieved.timestamp.isoformat() == expense.timestamp.isoformat()

def test_multiple_expenses(repo):
    # Given
    e1 = Expense(amount=10.0, description="One", tags=["a"])
    e2 = Expense(amount=20.0, description="Two", tags=["b"])
    
    # When
    repo.save(e1)
    repo.save(e2)
    all_expenses = repo.get_all()
    
    # Then
    assert len(all_expenses) == 2
    descriptions = [e.description for e in all_expenses]
    assert "One" in descriptions
    assert "Two" in descriptions

def test_atomic_storage_created_file(repo):
    # Given
    expense = Expense(amount=10.0, description="Check file", tags=[])
    
    # When
    repo.save(expense)
    
    # Then
    assert os.path.exists(repo.db_path)
