from datetime import date, timedelta
from collections import defaultdict
from src.domain.models import Expense, AggregationResult, CategoryTotal

def calculate_time_trade(amount: float, hourly_rate: float) -> float:
    """
    Calculates how many hours of work an expense represents.
    Returns hours rounded to 1 decimal place.
    """
    if hourly_rate <= 0:
        return 0.0
    
    time_trade = amount / hourly_rate
    return round(float(time_trade), 1)

def _find_missing_dates(expenses: list[Expense], lookback_days: int) -> list[date]:
    """Internal helper to identify dates with no entries."""
    today = date.today()
    recorded_dates = {e.timestamp.date() for e in expenses}
    
    missing = []
    # We check lookback_days + 1 to ensure we cover a full week including today
    for i in range(lookback_days + 1):
        check_date = today - timedelta(days=i)
        if check_date not in recorded_dates:
            missing.append(check_date)
    return missing

def get_missing_dates(expenses: list[Expense], lookback_days: int = 7) -> list[str]:
    """Returns human-readable names of missing logging days with dates."""
    missing_date_objs = _find_missing_dates(expenses, lookback_days)
    # Format as "Monday, Feb 16"
    return [d.strftime("%A, %b %d") for d in missing_date_objs]

def get_missing_date_objects(expenses: list[Expense], lookback_days: int = 7) -> list[date]:
    """Returns actual date objects of missing logging days."""
    return _find_missing_dates(expenses, lookback_days)

def aggregate_by_tag(expenses: list[Expense], hourly_rate: float) -> AggregationResult:
    """
    Aggregates expenses by their hashtags.
    """
    tag_totals = defaultdict(float)
    grand_total = 0.0
    
    for expense in expenses:
        grand_total += expense.amount
        if not expense.tags:
            tag_totals["#uncategorized"] += expense.amount
        else:
            for tag in expense.tags:
                tag_key = tag if tag.startswith('#') else f"#{tag}"
                tag_totals[tag_key] += expense.amount
                
    categories = []
    for tag, total in tag_totals.items():
        categories.append(CategoryTotal(
            tag=tag,
            total_amount=total,
            time_trade_hours=calculate_time_trade(total, hourly_rate)
        ))
    
    # Sort categories by spending (highest first) for better clarity
    categories.sort(key=lambda c: c.total_amount, reverse=True)
        
    return AggregationResult(
        categories=categories,
        grand_total=grand_total
    )
