# Story 4.1: Hashtag Aggregation Engine

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want to see the total amount spent in specific categories,
so that I can identify where my money is going.

## Acceptance Criteria

1. **Given** a set of expenses over a time period, **When** the analyzer runs, **Then** it must correctly aggregate the total `amount` for every unique hashtag encountered.
2. **Given** an expense with multiple hashtags (e.g., `#home #weekly`), **When** aggregated, **Then** the amount is added to both categories independently (non-mutually exclusive totals).
3. **Given** an expense without hashtags, **When** aggregated, **Then** it must be grouped under a default `#uncategorized` label for total accuracy.

## Tasks / Subtasks

- [x] Define Aggregation Domain Models (AC: 1)
  - [x] Update `src/domain/models.py` to include `CategoryTotal` (tag, total_amount, time_trade_hours)
  - [x] Update `src/domain/models.py` to include `AggregationResult` (categories: list[CategoryTotal], grand_total: float)
- [x] Implement Aggregation Logic (AC: 1, 2, 3)
  - [x] Update `src/domain/analyzer.py`
  - [x] Implement `aggregate_by_tag(expenses: list[Expense], hourly_rate: float) -> AggregationResult`
  - [x] Logic:
    - Iterate through all expenses.
    - If tags exist, increment each tag's total by the expense amount.
    - If no tags exist, increment the `#uncategorized` total.
    - Calculate Time-Trade for each category total.
- [x] Verify Aggregation Precision (AC: 1, 2, 3)
  - [x] Update `tests/domain/test_analyzer.py` with aggregation test cases:
    - Multiple expenses with same tag.
    - Expense with multiple tags (verified in both).
    - Mix of tagged and untagged expenses.
    - Empty expense list handling.

## Dev Notes

### Architecture Patterns & Constraints
- **Domain Logic**: Aggregation is a pure domain function and belongs in `src/domain/analyzer.py`.
- **Non-Mutually Exclusive**: Correctly implemented non-mutually exclusive totals where multi-tag expenses contribute to each tag independently.
- **Uncategorized Default**: Used `#uncategorized` for untagged items to ensure data accuracy.

### Project Structure Notes
- **Domain**: `src/domain/analyzer.py`
- **Models**: `src/domain/models.py`
- **Tests**: `tests/domain/test_analyzer.py`

### Latest Tech Information (2026)
- **Python 3.10+**: Leveraged `collections.defaultdict` for clean and efficient grouping.

### References
- [Source: _bmad-output/planning-artifacts/epics.md#Story 4.1: Hashtag Aggregation Engine]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Implemented `CategoryTotal` and `AggregationResult` models for structured reporting.
- Developed `aggregate_by_tag` logic supporting complex tag relationships and uncategorized defaults.
- Verified aggregation accuracy with a full suite of unit tests in `tests/domain/test_analyzer.py`.

### File List
- `src/domain/models.py`
- `src/domain/analyzer.py`
- `tests/domain/test_analyzer.py`
