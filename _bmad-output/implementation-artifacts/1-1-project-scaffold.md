# Story 1.1: Project Scaffold & Domain Models

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As an AI Developer,
I want to initialize the project structure and domain models,
so that the system has a type-safe foundation for expenses.

## Acceptance Criteria

1. **Given** a new repository, **When** I initialize the project, **Then** the directory structure follows the Hexagonal pattern (`src/domain`, `src/infrastructure`, `src/interface`, `tests`).
2. **Given** the domain layer, **When** I define the `Expense` Pydantic model, **Then** it must include `amount` (float), `description` (string), `tags` (list of strings), and `timestamp` (datetime).
3. **Given** the project setup, **When** I run `pytest`, **Then** it should discover the tests directory with zero failures.

## Tasks / Subtasks

- [x] Initialize project environment and directory structure (AC: 1)
  - [x] Create virtual environment `venv`
  - [x] Create directory structure: `src/domain`, `src/infrastructure`, `src/interface`, `data/backups`, `tests/domain`, `tests/infrastructure`, `tests/interface`
  - [x] Create `requirements.txt` with Typer, Rich, prompt_toolkit, Pydantic, and TinyDB
- [x] Implement core domain models (AC: 2)
  - [x] Create `src/domain/models.py`
  - [x] Define `Expense` Pydantic model with fields: `amount`, `description`, `tags`, `timestamp`
  - [x] Add basic validation logic to ensure `amount > 0`
- [x] Configure testing environment (AC: 3)
  - [x] Create `tests/conftest.py` if needed for shared fixtures
  - [x] Create a smoke test in `tests/domain/test_models.py` to verify `Expense` instantiation
  - [x] Verify `pytest` discovery and execution

## Dev Notes

### Architecture Patterns & Constraints
- **Hexagonal Architecture**: Ensure strict separation between layers. `src/domain` must not import from `src/interface` or `src/infrastructure`.
- **Pydantic v2**: Use Pydantic v2 (specifically `pydantic>=2.12.5`) as per latest research. Use `BaseModel` and type hints.
- **Python 3.10+**: Leverage modern type hints (e.g., `list[str]` instead of `List[str]` from `typing`).
- **Data Sovereignty**: The project structure must accommodate local-only persistence.

### Project Structure Notes
- **Root**: `bmad_gemini_cli/`
- **Source**: `src/`
- **Data**: `data/` for TinyDB JSON files.
- **Tests**: `tests/` mirroring `src/`.

### Latest Tech Information (2026)
- **Typer (0.12.3+)**: Best practice: use the new `Annotated` syntax for CLI arguments.
- **Pydantic (v2.7+)**: Prefer `model_validate` and `model_dump`.
- **TinyDB (4.8+)**: Ensure atomic writes are handled at the infrastructure layer (to be implemented in Story 1.2).

### References
- [Source: _bmad-output/planning-artifacts/architecture.md#Project Structure & Boundaries]
- [Source: _bmad-output/planning-artifacts/epics.md#Epic 1: The Foundation & Surgical Entry]
- [Source: Latest Python Library Research 2026]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Initialized hexagonal directory structure.
- Created `requirements.txt` and set up virtual environment.
- Implemented `Expense` domain model with Pydantic v2 validation.
- Verified setup with 100% passing tests in `tests/domain/test_models.py`.

### File List
- `requirements.txt`
- `src/domain/models.py`
- `tests/domain/test_models.py`
- `src/__init__.py`
- `src/domain/__init__.py`
- `src/infrastructure/__init__.py`
- `src/interface/__init__.py`
- `tests/__init__.py`
