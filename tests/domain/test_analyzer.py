import pytest
from datetime import datetime, timedelta
from src.domain.analyzer import calculate_time_trade, get_missing_dates, aggregate_by_tag
from src.domain.models import Expense

def test_calculate_time_trade_standard():
    # Given: $100 expense, $50/hr rate
    # When
    result = calculate_time_trade(100.0, 50.0)
    # Then
    assert result == 2.0

def test_calculate_time_trade_rounding():
    # Given: $25 expense, $40/hr rate (0.625)
    # When
    result = calculate_time_trade(25.0, 40.0)
    # Then: Rounded to 1 decimal place
    assert result == 0.6

def test_calculate_time_trade_zero_rate():
    # Given: $100 expense, $0/hr rate
    # When
    result = calculate_time_trade(100.0, 0.0)
    # Then
    assert result == 0.0

def test_calculate_time_trade_negative_rate():
    # Given: $100 expense, -$10/hr rate
    # When
    result = calculate_time_trade(100.0, -10.0)
    # Then
    assert result == 0.0

def test_calculate_time_trade_large_numbers():
    # Given: $1,000,000 expense, $100/hr rate
    # When
    result = calculate_time_trade(1000000.0, 100.0)
    # Then
    assert result == 10000.0

def test_get_missing_dates_no_gaps():
    # Given: Expenses for every day in the last 7 days (lookback 7 checks 8 days total now)
    today = datetime.now()
    expenses = []
    for i in range(8):
        expenses.append(Expense(amount=10.0, description="daily", timestamp=today - timedelta(days=i)))
    
    # When
    gaps = get_missing_dates(expenses, lookback_days=7)
    
    # Then
    assert gaps == []

def test_get_missing_dates_single_gap():
    # Given: Expenses for every day except yesterday
    today = datetime.now()
    yesterday = today - timedelta(days=1)
    expenses = [
        Expense(amount=10.0, description="today", timestamp=today),
        # missing yesterday
        Expense(amount=10.0, description="day before", timestamp=today - timedelta(days=2))
    ]
    
    # When
    gaps = get_missing_dates(expenses, lookback_days=2)
    
    # Then
    # Lookback 2 checks 3 days: today, yesterday, day-before
    assert len(gaps) == 1
    assert yesterday.strftime("%A") in gaps[0]

def test_get_missing_dates_all_gaps():
    # Given: No expenses at all
    expenses = []
    
    # When
    gaps = get_missing_dates(expenses, lookback_days=3)
    
    # Then
    # lookback 3 checks 4 days: today, -1, -2, -3
    assert len(gaps) == 4

def test_aggregate_by_tag_standard():
    # Given
    expenses = [
        Expense(amount=10.0, description="coffee", tags=["food"]),
        Expense(amount=20.0, description="lunch", tags=["food"]),
        Expense(amount=50.0, description="book", tags=["edu"])
    ]
    
    # When
    result = aggregate_by_tag(expenses, hourly_rate=50.0)
    
    # Then
    assert result.grand_total == 80.0
    food = next(c for c in result.categories if c.tag == "#food")
    edu = next(c for c in result.categories if c.tag == "#edu")
    assert food.total_amount == 30.0
    assert food.time_trade_hours == 0.6
    assert edu.total_amount == 50.0
    assert edu.time_trade_hours == 1.0

def test_aggregate_by_tag_multi_tag():
    # Given: Expense with two tags
    expenses = [
        Expense(amount=100.0, description="rent", tags=["home", "fixed"])
    ]
    
    # When
    result = aggregate_by_tag(expenses, hourly_rate=50.0)
    
    # Then: Amount added to BOTH
    home = next(c for c in result.categories if c.tag == "#home")
    fixed = next(c for c in result.categories if c.tag == "#fixed")
    assert home.total_amount == 100.0
    assert fixed.total_amount == 100.0
    assert result.grand_total == 100.0

def test_aggregate_by_tag_uncategorized():
    # Given
    expenses = [
        Expense(amount=15.0, description="no tags")
    ]
    
    # When
    result = aggregate_by_tag(expenses, hourly_rate=50.0)
    
    # Then
    uncat = next(c for c in result.categories if c.tag == "#uncategorized")
    assert uncat.total_amount == 15.0

def test_aggregate_by_tag_empty():
    # When
    result = aggregate_by_tag([], hourly_rate=50.0)
    
    # Then
    assert result.grand_total == 0.0
    assert result.categories == []
