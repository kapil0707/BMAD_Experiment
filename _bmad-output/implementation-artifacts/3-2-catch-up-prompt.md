# Story 3.2: Interactive "Catch-Up" Prompt

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want a welcoming startup message that invites me to catch up on missing dates,
so that I can easily maintain my daily habit.

## Acceptance Criteria

1. **Given** the gap analysis identifies missing days, **When** the CLI launches, **Then** it displays a "Soft-Feedback" message: *"Welcome back, Kapil. I see [X] missing entries from [Days]. Want to catch up?"*
2. **Given** the catch-up prompt, **When** I enter a transaction during this state, **Then** the system automatically applies the first missing date from the gap list to that transaction.
3. **Given** multiple missing days, **When** I log an entry for one gap, **Then** the system immediately prompts for the next missing date until all gaps are filled or the user skips the process.
4. **Given** any entry in catch-up mode, **When** saved, **Then** the confirmation message must reflect the specific date it was saved for.

## Tasks / Subtasks

- [x] Implement Startup Gap Analysis (AC: 1)
  - [x] Modify `main.py` or `InteractiveShell` to load all expenses and call `get_missing_dates()` on startup
  - [x] Format the "Welcome back" message with the user's name and missing day list
- [x] Implement Catch-Up State Machine (AC: 2, 3)
  - [x] Add a `catch_up_queue` to `InteractiveShell`
  - [x] If gaps exist, enter "Catch-Up Mode"
  - [x] Change the prompt to include the target date (e.g., `[Monday] > `)
  - [x] Update the input loop to handle "skip" or "done" to exit catch-up mode early
- [x] Apply Catch-Up Dates to Expenses (AC: 2, 4)
  - [x] Modify the save flow in the loop: if in catch-up mode, override the `expense.timestamp` with the target date from the queue
  - [x] Update the success message to: `Added $[amount] to #[tag] for [Day Name]. Done.`
- [x] Verify Catch-Up Flow (AC: 1, 2, 3, 4)
  - [x] Create/Update tests in `tests/interface/test_cli.py` to verify the state transitions
  - [x] Ensure the repository receives the correct historical date during catch-up

## Dev Notes

### Architecture Patterns & Constraints
- **State Management**: Managed the catch-up queue within `InteractiveShell`, ensuring a smooth transition from historical to current entries.
- **UX Voice**: Implemented "Soft-Feedback" greetings and dynamic prompts (e.g. `[Monday] > `) to guide the user.
- **Data Integrity**: Historical entries are saved with their correct calendar date while preserving the current time of day for chronological accuracy within that date.

### Project Structure Notes
- **Interface**: `src/interface/cli.py` updated with stateful loop.
- **Entry Point**: `main.py` updated to load user context from environment.

### Latest Tech Information (2026)
- **prompt_toolkit (3.0.52)**: Utilized dynamic prompt strings to provide immediate context to the user.

### References
- [Source: _bmad-output/planning-artifacts/ux-design-specification.md#User Journey Flows]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 3.2: Interactive "Catch-Up" Prompt]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Implemented a stateful catch-up mechanism that detects missing logging days on startup.
- Enriched the CLI experience with personalized greetings and guided date-specific prompts.
- Integrated `get_missing_date_objects` into the workflow to ensure accurate historical timestamps.
- Verified state transitions and date applications via automated tests in `tests/interface/test_cli.py`.

### File List
- `src/interface/cli.py`
- `main.py`
- `src/domain/analyzer.py`
- `.env.example`
- `tests/interface/test_cli.py`
