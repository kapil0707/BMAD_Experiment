# Story 2.2: Instant Insight Loop (CLI Output)

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want to see the Time-Trade value immediately after I log an expense,
so that I get an emotional "wake-up call" for every purchase.

## Acceptance Criteria

1. **Given** a successful single-line entry and a set hourly rate (e.g., $50), **When** the system confirms the save, **Then** the confirmation message must include the Time-Trade value in parentheses (e.g., *"Added $45.00 to #groceries (Time-Trade: 0.9h). Done."*).
2. **Given** the "Surgical Simplicity" mandate, **When** displaying the Time-Trade confirmation, **Then** it must be part of the single-line feedback message to minimize screen clutter.
3. **Given** a missing or zero hourly rate, **When** an expense is logged, **Then** the Time-Trade value should be omitted or shown as `(Time-Trade: N/A)` to prevent confusion.

## Tasks / Subtasks

- [x] Update CLI Confirmation Logic (AC: 1, 2)
  - [x] Modify `src/interface/cli.py` to accept an `hourly_rate` parameter
  - [x] Integrate `calculate_time_trade` from `src/domain/analyzer.py` into the save flow
  - [x] Update the success message template to: `Added $[amount] to #[tag] (Time-Trade: [hours]h). Done.`
- [x] Implement Configuration Loading (AC: 1, 3)
  - [x] Add support for reading an `HOURLY_RATE` from an environment variable or a simple `.env` file
  - [x] Pass this rate from `main.py` into the `InteractiveShell`
- [x] Verify Insight Feedback (AC: 1, 3)
  - [x] Update `tests/interface/test_cli.py` or create a new integration test
  - [x] Verify that the confirmation message correctly includes the calculated hours
  - [x] Verify behavior when `HOURLY_RATE` is not set

## Dev Notes

### Architecture Patterns & Constraints
- **Configuration**: Integrated `python-dotenv` to support `.env` files for user-defined hourly rates.
- **UX Voice**: Confirmation messages remain single-line, enriched with Time-Trade insights in parentheses.
- **Dependency Injection**: Hourly rate is passed into the `InteractiveShell` from the entry point.

### Project Structure Notes
- **Interface**: `src/interface/cli.py`
- **Entry Point**: `main.py`
- **Config**: `.env.example` provided for user guidance.

### Latest Tech Information (2026)
- **python-dotenv (1.0.1+)**: Successfully utilized for managing local user configuration.

### References
- [Source: _bmad-output/planning-artifacts/ux-design-specification.md#Experience Mechanics]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 2.2: Instant Insight Loop]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Updated `InteractiveShell` to calculate and display Time-Trade impact for every logged expense.
- Integrated `load_dotenv` in `main.py` to support persistent user configuration via `.env` files.
- Added `.env.example` to the repository.
- Verified calculation integration via unit tests in `tests/interface/test_cli.py`.

### File List
- `src/interface/cli.py`
- `main.py`
- `requirements.txt`
- `.env.example`
- `tests/interface/test_cli.py`
