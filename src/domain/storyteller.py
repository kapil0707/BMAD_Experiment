from src.domain.models import AggregationResult

def generate_story(aggregation: AggregationResult) -> str:
    """
    Transforms aggregated financial data into a meaningful narrative story.
    """
    if not aggregation.categories:
        return "Your ledger is a blank canvas. Start logging to see your story unfold."

    # 1. Identify Top Category
    top_category = max(aggregation.categories, key=lambda c: c.total_amount)
    
    # 2. Template Selection (Human-Centric & Warmer)
    templates = {
        "#food": "This period was a Gourmet Adventure! You prioritized your palate and social connections.",
        "#home": "Your Home Sanctuary was the focus of your investment, building comfort and stability.",
        "#work": "You've been heavily investing in your Professional growth and tools for success.",
        "#edu": "Knowledge is power! You've been centered on expanding your horizons through learning.",
        "#health": "Self-care was a priority. You've been investing in your long-term well-being.",
        "#transport": "You've been on the move, investing in the journeys that get you where you need to be.",
        "#uncategorized": "There's a bit of mystery in your spending. Those untagged items really add up!"
    }
    
    # Default template for other tags - warm and personalized
    base_story = templates.get(top_category.tag, f"You dedicated a significant portion of your resources to {top_category.tag}, reflecting a focus on that area of your life.")
    
    # 3. Time-Trade Insight
    tt_line = f"You traded [bold]{top_category.time_trade_hours} hours[/bold] of your Life-Time for {top_category.tag}."
    
    # 4. Spending Leak Detection
    leak_line = ""
    uncat = next((c for c in aggregation.categories if c.tag == "#uncategorized"), None)
    if uncat and uncat.total_amount > (aggregation.grand_total * 0.2):
        leak_line = "Insight: A significant portion of your budget is 'Mysterious' (#uncategorized). Try tagging more to see where your life-time goes!"
    elif len(aggregation.categories) > 5:
        leak_line = "Insight: Your spending is quite fragmented across many categories. Focusing on fewer areas might bring more peace of mind."

    # Construct final story
    story_parts = [
        base_story,
        tt_line,
        leak_line
    ]
    
    return "\n\n".join([p for p in story_parts if p])
