import pytest
from src.domain.storyteller import generate_story
from src.domain.models import AggregationResult, CategoryTotal

def test_generate_story_food():
    # Given
    agg = AggregationResult(
        categories=[
            CategoryTotal(tag="#food", total_amount=100.0, time_trade_hours=2.0),
            CategoryTotal(tag="#work", total_amount=50.0, time_trade_hours=1.0)
        ],
        grand_total=150.0
    )
    
    # When
    story = generate_story(agg)
    
    # Then
    assert "Gourmet Adventure" in story
    assert "2.0 hours" in story
    assert "#food" in story

def test_generate_story_uncategorized_leak():
    # Given: High uncategorized volume
    agg = AggregationResult(
        categories=[
            CategoryTotal(tag="#food", total_amount=10.0, time_trade_hours=0.2),
            CategoryTotal(tag="#uncategorized", total_amount=90.0, time_trade_hours=1.8)
        ],
        grand_total=100.0
    )
    
    # When
    story = generate_story(agg)
    
    # Then
    assert "mystery" in story or "Mysterious" in story
    assert "tagging more" in story

def test_generate_story_empty():
    # Given
    agg = AggregationResult(categories=[], grand_total=0.0)
    
    # When
    story = generate_story(agg)
    
    # Then
    assert "blank canvas" in story
