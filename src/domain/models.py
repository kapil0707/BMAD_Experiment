from datetime import datetime
from pydantic import BaseModel, Field, field_validator
from typing import Annotated

class Expense(BaseModel):
    """
    Core domain model for an expense entry.
    """
    amount: float = Field(..., gt=0, description="The monetary amount of the expense. Must be positive.")
    description: str = Field(..., min_length=1, description="What the expense was for.")
    tags: list[str] = Field(default_factory=list, description="Categories associated with the expense.")
    timestamp: datetime = Field(default_factory=datetime.now, description="When the expense occurred.")

    @field_validator('description')
    @classmethod
    def description_must_not_be_whitespace(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('Description cannot be empty or whitespace only')
        return v.strip()

    @field_validator('tags')
    @classmethod
    def validate_tags(cls, v: list[str]) -> list[str]:
        # Clean tags: strip whitespace and remove empty strings
        cleaned = [t.strip() for t in v if t.strip()]
        # Remove duplicates while preserving order
        return list(dict.fromkeys(cleaned))

    @field_validator('amount')
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError('Amount must be positive')
        return v

class TimeTradeResult(BaseModel):
    """
    Result of a Time-Trade calculation.
    """
    amount: float
    hourly_rate: float
    hours: float

class CategoryTotal(BaseModel):
    """
    Aggregation of spending for a specific tag.
    """
    tag: str
    total_amount: float
    time_trade_hours: float

class AggregationResult(BaseModel):
    """
    Complete aggregation report.
    """
    categories: list[CategoryTotal]
    grand_total: float
