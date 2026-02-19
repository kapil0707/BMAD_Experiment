# Story 2.1: Time-Trade Calculation Logic

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want the system to calculate how many hours of work an expense represents,
so that I can understand the real cost of my spending.

## Acceptance Criteria

1. **Given** an hourly rate of `$50.00` in my user configuration, **When** I log an expense of `$100.00`, **Then** the system calculates a Time-Trade value of `2.0` hours.
2. **Given** a calculated Time-Trade value, **When** it results in a fraction (e.g., 0.5 hours), **Then** it should be rounded to 1 decimal place for readability.
3. **Given** a zero or missing hourly rate, **When** the calculation is triggered, **Then** the system should gracefully default the Time-Trade value to `0` or `N/A` without crashing.

## Tasks / Subtasks

- [x] Implement Time-Trade Analyzer (AC: 1, 2, 3)
  - [x] Create `src/domain/analyzer.py`
  - [x] Implement `calculate_time_trade(amount: float, hourly_rate: float) -> float`
  - [x] Add logic to handle zero or negative hourly rates (return 0.0)
  - [x] Ensure rounding to 1 decimal place using `round(val, 1)`
- [x] Define Summary Domain Model (AC: 1)
  - [x] Update `src/domain/models.py` to include a `TimeTradeResult` or similar model if needed for structured output
- [x] Verify Calculation Logic (AC: 1, 2, 3)
  - [x] Create `tests/domain/test_analyzer.py`
  - [x] Write unit tests for:
    - Standard calculation: $100 / $50 = 2.0
    - Rounding: $25 / $40 = 0.6 (0.625 rounded)
    - Zero rate handling
    - Large amounts

## Dev Notes

### Architecture Patterns & Constraints
- **Domain Logic**: The calculation is pure domain logic and belongs in `src/domain/analyzer.py`.
- **Statelessness**: The analyzer should be stateless, receiving the hourly rate as an argument.
- **Precision**: Use standard Python `float` for these calculations as high-precision accounting is not required for the "Life-Hour" metaphor.

### Project Structure Notes
- **Domain**: `src/domain/analyzer.py`
- **Tests**: `tests/domain/test_analyzer.py`

### Latest Tech Information (2026)
- **Python 3.10+**: Use type hinting for all function signatures.

### References
- [Source: _bmad-output/planning-artifacts/architecture.md#Decision Impact Analysis]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 2.1: Time-Trade Calculation Logic]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Implemented `calculate_time_trade` in `src/domain/analyzer.py` with robust handling for zero/negative rates and 1-decimal rounding.
- Added `TimeTradeResult` domain model to `src/domain/models.py` for structured integration.
- Achieved 100% test pass rate for calculation logic in `tests/domain/test_analyzer.py`.

### File List
- `src/domain/analyzer.py`
- `src/domain/models.py`
- `tests/domain/test_analyzer.py`
