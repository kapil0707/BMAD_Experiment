import pytest
from src.domain.parser import parse_input, ParsingError

def test_parse_standard_input():
    # Given
    input_str = "12.50 coffee #food"
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.amount == 12.50
    assert result.description == "coffee"
    assert result.tags == ["food"]

def test_parse_multi_tag_input():
    # Given
    input_str = "45.00 groceries #home #weekly"
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.amount == 45.0
    assert result.description == "groceries"
    assert result.tags == ["home", "weekly"]

def test_parse_no_tag_input():
    # Given
    input_str = "10 coffee"
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.amount == 10.0
    assert result.description == "coffee"
    assert result.tags == []

def test_parse_complex_description():
    # Given
    input_str = "15.50 lunch with bob #work"
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.amount == 15.50
    assert result.description == "lunch with bob"
    assert result.tags == ["work"]

def test_parse_missing_price_error():
    # Given
    input_str = "lunch #food"
    
    # When / Then
    with pytest.raises(ParsingError) as excinfo:
        parse_input(input_str)
    
    assert str(excinfo.value) == "I missed the price! Try '12.50 lunch #food'"

def test_parse_extra_whitespace():
    # Given
    input_str = "  20.00    dinner    #nightlife   "
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.amount == 20.0
    assert result.description == "dinner"
    assert result.tags == ["nightlife"]

def test_parse_yesterday():
    # Given
    input_str = "yesterday 10.00 coffee"
    from datetime import datetime, timedelta
    expected_date = (datetime.now() - timedelta(days=1)).date()
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.timestamp.date() == expected_date
    assert result.description == "coffee"

def test_parse_specific_date():
    # Given
    input_str = "Feb 10 50.00 groceries"
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.timestamp.month == 2
    assert result.timestamp.day == 10
    assert result.description == "groceries"

def test_parse_relative_days_ago():
    # Given
    input_str = "3 days ago 15.00 lunch"
    from datetime import datetime, timedelta
    expected_date = (datetime.now() - timedelta(days=3)).date()
    
    # When
    result = parse_input(input_str)
    
    # Then
    assert result.timestamp.date() == expected_date
    assert result.description == "lunch"
