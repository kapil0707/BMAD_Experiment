# Story 3.1: 7-Day Calendar Gap Detection

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want the system to compare my recorded expenses against a 7-day calendar,
so that I know exactly which days I forgot to log.

## Acceptance Criteria

1. **Given** a set of expenses in the ledger, **When** the application starts, **Then** the domain analyzer identifies any calendar dates in the last 7 days (including today) that have zero associated records.
2. **Given** a list of missing dates, **When** the analysis is complete, **Then** the system returns a list of specific, human-readable date names (e.g., "Tuesday", "Wednesday") for the interface to display.
3. **Given** a ledger with no gaps, **When** analyzed, **Then** the system returns an empty list, allowing the application to proceed straight to the standard entry mode.

## Tasks / Subtasks

- [x] Implement Gap Detection Logic (AC: 1, 2)
  - [x] Update `src/domain/analyzer.py`
  - [x] Implement `get_missing_dates(expenses: list[Expense], lookback_days: int = 7) -> list[str]`
  - [x] Logic:
    - Generate a list of dates from `today` back to `today - 7 days`.
    - Check which of these dates have NO matching entries in the provided expense list.
    - Convert missing dates to day names (e.g., "Monday").
- [x] Verify Gap Detection (AC: 1, 3)
  - [x] Update `tests/domain/test_analyzer.py`
  - [x] Write unit tests for:
    - No gaps (expenses every day).
    - Single gap (missing yesterday).
    - Multiple gaps.
    - Large gap (no entries at all).
    - Time-agnostic matching (ensure entries at 10:00 PM count for the whole date).

## Dev Notes

### Architecture Patterns & Constraints
- **Domain Logic**: Gap detection is a pure business rule and belongs in the `analyzer.py` module.
- **Date Comparison**: Use `date()` objects from `datetime` to compare only the calendar day, ignoring the time of day.
- **Lookback window**: Default to 7 days as per Epic requirements.

### Project Structure Notes
- **Domain**: `src/domain/analyzer.py`
- **Tests**: `tests/domain/test_analyzer.py`

### Latest Tech Information (2026)
- **Python 3.10+**: Use `datetime.date.today()` and `timedelta` for efficient calendar generation.

### References
- [Source: _bmad-output/planning-artifacts/epics.md#Story 3.1: 7-Day Calendar Gap Detection]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Implemented `get_missing_dates` in `src/domain/analyzer.py` to identify calendar gaps in expense logging.
- Logic is time-agnostic, comparing `date()` objects to ensure partial days with entries are counted.
- Added comprehensive unit tests in `tests/domain/test_analyzer.py` covering various gap scenarios.

### File List
- `src/domain/analyzer.py`
- `tests/domain/test_analyzer.py`
