# Story 2.3: Natural Language Historical Logging

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want to specify a date for an expense using natural language (e.g., "yesterday"),
so that I can maintain an accurate ledger even if I miss a day.

## Acceptance Criteria

1. **Given** the input string `yesterday 15.00 lunch #food`, **When** the parser runs, **Then** it correctly assigns the expense to the date exactly one day before today.
2. **Given** a specific date string like `Feb 15`, **When** provided in the entry line, **Then** the system assigns the expense to that specific calendar date.
3. **Given** an entry without a date keyword, **When** parsed, **Then** it defaults to the current system date automatically.

## Tasks / Subtasks

- [x] Add Natural Language Date Support (AC: 1, 2)
  - [x] Add `dateparser` to `requirements.txt`
  - [x] Update `src/domain/parser.py` to extract potential date strings from the input
  - [x] Integrate `dateparser.parse()` to convert extracted strings into `datetime` objects
  - [x] Ensure the parser identifies the date correctly without confusing it with the description
- [x] Implement Date Defaulting Logic (AC: 3)
  - [x] Ensure that if no date is detected, the `Expense` model defaults to `datetime.now()`
- [x] Verify Historical Logging (AC: 1, 2, 3)
  - [x] Update `tests/domain/test_parser.py` with historical logging test cases:
    - "yesterday 10.00 coffee"
    - "Feb 10 50.00 groceries"
    - "3 days ago 15.00 lunch"
  - [x] Verify that the description does not include the date string after parsing

## Dev Notes

### Architecture Patterns & Constraints
- **Library Choice**: Used `dateparser` for robust natural language support.
- **Parsing Strategy**: Implemented "Decimal-Priority" detection to distinguish between dates (e.g. '10' in 'Feb 10') and expense amounts.
- **Fallbacks**: Unrecognized prefixes are appended to the description to prevent data loss.

### Project Structure Notes
- **Domain**: `src/domain/parser.py`
- **Dependencies**: Added `dateparser` to `requirements.txt`.

### Latest Tech Information (2026)
- **dateparser (1.3.0)**: Utilized `PREFER_DATES_FROM: past` to ensure intuitive relative date resolution.

### References
- [Source: _bmad-output/planning-artifacts/epics.md#Story 2.3: Natural Language Historical Logging]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Integrated `dateparser` for natural language date extraction.
- Developed a robust splitting algorithm that correctly identifies dates, amounts, and descriptions even with complex numeric patterns.
- Verified logic with unit tests for relative dates ("yesterday"), absolute dates ("Feb 10"), and standard current-day entries.

### File List
- `src/domain/parser.py`
- `requirements.txt`
- `tests/domain/test_parser.py`
