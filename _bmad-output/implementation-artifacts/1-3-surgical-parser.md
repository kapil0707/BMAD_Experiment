# Story 1.3: Surgical Single-Line Parser (Regex)

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want to type a single line like `12.50 lunch #food` and have it correctly split,
so that I can log expenses in under 5 seconds without multiple prompts.

## Acceptance Criteria

1. **Given** the input string `45.00 groceries #home #weekly`, **When** the parser runs, **Then** it returns an object with `amount=45.0`, `description="groceries"`, and `tags=["home", "weekly"]`.
2. **Given** an input without tags like `10 coffee`, **When** the parser runs, **Then** it successfully extracts the amount and description with an empty tag list.
3. **Given** an invalid input (e.g., missing price), **When** the parser fails, **Then** it returns the specific "Soft-Feedback" message: *"I missed the price! Try '12.50 lunch #food'"*.

## Tasks / Subtasks

- [x] Implement Regex Parser Logic (AC: 1, 2)
  - [x] Create `src/domain/parser.py`
  - [x] Define regex patterns to extract:
    - `amount`: float (usually at the start or start-ish)
    - `description`: everything between amount and tags
    - `tags`: words starting with `#`
  - [x] Implement `parse_input(input_str: str) -> Expense` (or a intermediate dict/model)
- [x] Implement "Soft-Feedback" Error Handling (AC: 3)
  - [x] Create custom exceptions for parsing failures
  - [x] Ensure that missing price triggers the exact message: *"I missed the price! Try '12.50 lunch #food'"*
- [x] Verify Parsing Precision (AC: 1, 2, 3)
  - [x] Create `tests/domain/test_parser.py`
  - [x] Write unit tests for various input formats:
    - standard: `12.50 coffee #food`
    - multi-tag: `100.00 rent #home #monthly`
    - no-tag: `5.00 snack`
    - complex description: `15.50 lunch with bob #work`
    - failure case: `lunch #food` (missing price)

## Dev Notes

### Architecture Patterns & Constraints
- **Domain Logic**: The parser lives in `src/domain/` and should be pure Python (no dependencies on CLI libraries).
- **Regex Strategy**: Use `re` module. Standardize on finding the first float-like number as the `amount`.
- **Parsing Robustness**: The parser should be case-insensitive for tags but preserve casing for descriptions.

### Project Structure Notes
- **Domain**: `src/domain/parser.py`

### Latest Tech Information (2026)
- **Pydantic (v2.12.5)**: Use the parser output to instantiate the `Expense` model created in Story 1.1.

### References
- [Source: _bmad-output/planning-artifacts/architecture.md#Parsing Strategy]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 1.3: Surgical Single-Line Parser (Regex)]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Implemented robust regex-based parser in `src/domain/parser.py`.
- Integrated "Soft-Feedback" error message for missing prices as required.
- Achieved 100% test coverage for parsing logic including multi-tags, complex descriptions, and failure cases.

### File List
- `src/domain/parser.py`
- `tests/domain/test_parser.py`
