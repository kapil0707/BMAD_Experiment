# Story 1.2: Atomic TinyDB Persistence

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want my data saved instantly and safely to a local file,
so that I never lose a record even if my computer crashes.

## Acceptance Criteria

1. **Given** a valid `Expense` model, **When** I save it via the Infrastructure Repository, **Then** it is stored in a local `data/ledger.json` file using TinyDB.
2. **Given** a write operation, **When** the system saves data, **Then** it must use an atomic "Write-to-Temp and Rename" pattern to prevent file corruption.
3. **Given** existing data, **When** I retrieve expenses, **Then** they are correctly reconstituted into Pydantic models with 100% field accuracy.

## Tasks / Subtasks

- [x] Implement Atomic TinyDB Middleware/Wrapper (AC: 2)
  - [x] Create `src/infrastructure/atomic_storage.py`
  - [x] Implement a custom TinyDB `Storage` or a wrapper that writes to a `.tmp` file and uses `os.replace()` for atomicity
  - [x] Add error handling for file system permissions or disk space issues
- [x] Implement Expense Repository (AC: 1, 3)
  - [x] Create `src/infrastructure/repository.py`
  - [x] Implement `ExpenseRepository` class with `save(expense: Expense)` and `get_all() -> list[Expense]`
  - [x] Ensure the repository uses the Atomic Storage for all write operations
- [x] Verify Persistence and Reconstitution (AC: 3)
  - [x] Create `tests/infrastructure/test_repository.py`
  - [x] Write tests to verify that saved Pydantic models are identical when loaded back
  - [x] Write a test to simulate a crash (if possible) or verify the existence of the temporary file during write

## Dev Notes

### Architecture Patterns & Constraints
- **Repository Pattern**: The `ExpenseRepository` should be the only component that knows about TinyDB.
- **Hexagonal Architecture**: Infrastructure layer depends on Domain (models), but Domain remains pure.
- **Atomicity**: `os.replace()` is atomic on both Windows and POSIX, making it the ideal choice for the "Rename" step.
- **Data Location**: Use `data/ledger.json` for the database file. Ensure the directory exists.

### Project Structure Notes
- **Infrastructure**: `src/infrastructure/` for persistence logic.
- **Data**: `data/` for the JSON database.

### Latest Tech Information (2026)
- **TinyDB (4.8.2)**: Use `TinyDB(path, storage=AtomicJSONStorage)` if implementing a custom storage class.
- **Pydantic (v2.12.5)**: Use `model_dump()` for serialization to JSON and `model_validate()` for reconstitution.

### References
- [Source: _bmad-output/planning-artifacts/architecture.md#Data Architecture]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 1.2: Atomic TinyDB Persistence]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Implemented `AtomicJSONStorage` following the TinyDB Storage interface to guarantee data integrity via temporary file writes and atomic replacement.
- Created `ExpenseRepository` to encapsulate TinyDB logic and provide domain-model-based persistence.
- Verified with integration tests ensuring 100% field accuracy during save/load cycles.

### File List
- `src/infrastructure/atomic_storage.py`
- `src/infrastructure/repository.py`
- `tests/infrastructure/test_repository.py`
