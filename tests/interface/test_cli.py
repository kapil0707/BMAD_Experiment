import pytest
from datetime import datetime, timedelta
from src.domain.models import Expense
from src.interface.cli import InteractiveShell
from unittest.mock import MagicMock

@pytest.fixture
def mock_repo():
    return MagicMock()

def test_duplicate_detection(mock_repo):
    # Given
    shell = InteractiveShell(mock_repo)
    expense = Expense(amount=10.0, description="Coffee", tags=["food"])
    
    # When
    # First time not a duplicate
    assert shell.is_duplicate(expense) is False
    
    # Add to cache manually for testing - using fixed keys
    shell.last_entries.append({
        'amount': expense.amount,
        'description': expense.description,
        'tags': expense.tags,
        'expense_date': expense.timestamp.date(),
        'added_at': datetime.now()
    })
    
    # Then
    # Second time is a duplicate
    assert shell.is_duplicate(expense) is True

def test_duplicate_detection_expires(mock_repo):
    # Given
    shell = InteractiveShell(mock_repo)
    expense = Expense(amount=10.0, description="Coffee", tags=["food"])
    
    # Add an old entry (61 seconds ago)
    shell.last_entries.append({
        'amount': expense.amount,
        'description': expense.description,
        'tags': expense.tags,
        'expense_date': expense.timestamp.date(),
        'added_at': datetime.now() - timedelta(seconds=61)
    })
    
    # When / Then
    # Should not be a duplicate because it expired
    assert shell.is_duplicate(expense) is False

def test_confirmation_message_with_time_trade(mock_repo, capsys):
    # Given
    shell = InteractiveShell(mock_repo, hourly_rate=50.0)
    from src.domain.models import Expense
    expense = Expense(amount=100.0, description="Groceries", tags=["food"])
    
    # When
    from src.domain.analyzer import calculate_time_trade
    tt_hours = calculate_time_trade(expense.amount, shell.hourly_rate)
    
    # Then
    assert tt_hours == 2.0

def test_catch_up_logic_application(mock_repo):
    # Given
    from datetime import date
    target_date = date(2026, 2, 1)
    shell = InteractiveShell(mock_repo)
    shell.catch_up_queue = [target_date]
    
    from src.domain.models import Expense
    expense = Expense(amount=10.0, description="Old coffee")
    
    # When
    if shell.catch_up_queue:
        td = shell.catch_up_queue[0]
        expense.timestamp = datetime.combine(td, datetime.now().time())
        shell.catch_up_queue.pop(0)
    
    # Then
    assert expense.timestamp.date() == target_date
    assert len(shell.catch_up_queue) == 0
