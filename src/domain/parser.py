import re
from datetime import datetime
import dateparser
from src.domain.models import Expense

class ParsingError(Exception):
    """Custom exception for parsing failures with 'Soft-Feedback' messages."""
    pass

# Pre-compile regex for performance
TAG_PATTERN = re.compile(r'#(\w+)')
# We only look for numbers that look like prices (standalone or with decimals)
AMOUNT_PATTERN = re.compile(r'\b\d+(?:\.\d+)?\b')

def parse_input(input_str: str) -> Expense:
    """
    Parses a single-line input string into an Expense model.
    Format: [date?] [amount] [description] #[tag1] #[tag2]
    """
    # 1. Extract hashtags
    tags = TAG_PATTERN.findall(input_str)
    working_str = TAG_PATTERN.sub('', input_str).strip()
    
    # 2. Find the Amount
    potential_amounts = list(AMOUNT_PATTERN.finditer(working_str))
    
    if not potential_amounts:
        raise ParsingError("I missed the price! Try '12.50 lunch #food'")
    
    # Preference 1: The first number with a decimal point
    amount_match = next((m for e in potential_amounts if '.' in (m := e).group(0)), None)
    
    # Preference 2: The last number in the leading part of the string
    if not amount_match:
        amount_match = potential_amounts[-1]

    amount = float(amount_match.group(0))
    
    # 3. Identify Date and Description
    pre_str = working_str[:amount_match.start()].strip()
    post_str = working_str[amount_match.end():].strip()
    
    now = datetime.now()
    timestamp = now
    description = post_str
    
    if pre_str:
        # Optimization: Only attempt date parsing if pre_str contains known date keywords 
        # or doesn't look like pure text to avoid greedy consumption of descriptions.
        # However, for MVP we'll stick to dateparser but with stricter settings.
        parsed_date = dateparser.parse(
            pre_str, 
            settings={
                'PREFER_DATES_FROM': 'past', 
                'RETURN_AS_TIMEZONE_AWARE': False,
                'RELATIVE_BASE': now
            }
        )
        # Stricter check: if parsed_date is today but pre_str isn't a "today" keyword, 
        # it's likely a false positive (description text misparsed)
        if parsed_date:
            is_today_keyword = any(k in pre_str.lower() for k in ['today', 'now', 'tonight'])
            is_actually_today = parsed_date.date() == now.date()
            
            if is_actually_today and not is_today_keyword:
                # False positive date parse, treat as description prefix
                description = f"{pre_str} {description}".strip()
            else:
                timestamp = parsed_date
        else:
            description = f"{pre_str} {description}".strip()

    # 4. Final Validations
    if timestamp > now:
        # Force future dates to today to maintain ledger integrity
        timestamp = now

    if not description:
        description = tags[0].capitalize() if tags else "Unspecified"

    return Expense(
        amount=amount,
        description=description,
        tags=tags,
        timestamp=timestamp
    )
