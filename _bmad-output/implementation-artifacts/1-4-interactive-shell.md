# Story 1.4: Interactive Ritual Shell (Typer + prompt_toolkit)

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want an interactive CLI shell that stays open for multiple entries,
so that I can complete my nightly ritual without restarting the application for every item.

## Acceptance Criteria

1. **Given** the application starts, **When** I enter the interactive mode, **Then** I am presented with a persistent `>` prompt powered by `prompt_toolkit`.
2. **Given** a successful entry, **When** I submit it, **Then** the system displays a 1-line confirmation including the saved amount and tag, and stays open for the next input.
3. **Given** a duplicate entry attempt, **When** I submit a record identical to one added in the last 60 seconds, **Then** the system prevents the write and warns me of a potential duplicate using "Soft-Feedback".
4. **Given** any of the exit commands (`exit`, `quit`, `done`, `close`), **When** entered, **Then** the application performs an atomic save and exits cleanly.

## Tasks / Subtasks

- [x] Implement Interactive Shell Loop (AC: 1, 4)
  - [x] Create `src/interface/cli.py`
  - [x] Initialize `prompt_toolkit.PromptSession` with a `>` prompt (Lazy initialized for testability)
  - [x] Implement a loop that listens for input and routes to the parser
  - [x] Handle exit commands (`exit`, `quit`, `done`, `close`) to break the loop
- [x] Integrate Parser and Repository (AC: 2)
  - [x] Connect the interactive loop to `parse_input` (Story 1.3)
  - [x] Connect parsed expenses to `ExpenseRepository.save()` (Story 1.2)
  - [x] Implement 1-line success confirmation: `Added $[amount] to #[tag]. Done.`
- [x] Implement Duplicate Detection (AC: 3)
  - [x] Create a simple memory-based cache of recent entries (last 60 seconds)
  - [x] Before saving, check if the same `amount`, `description`, and `tags` were added within the threshold
  - [x] Add "Soft-Feedback" warning for duplicates: *"Wait, I think you already added that! If not, try again in a minute."*
- [x] Create Main Entry Point (AC: 1)
  - [x] Create `main.py` at the project root
  - [x] Use `Typer` to define the start command that launches the interactive shell

## Dev Notes

### Architecture Patterns & Constraints
- **Hexagonal Architecture**: The `src/interface/cli.py` is a Port. It successfully depends on Domain (parser) and Infrastructure (repository).
- **UX Voice**: Maintained the "Soft-Feedback" standard for confirmations and duplicate warnings.
- **Atomicity**: Guaranteed atomic writes via the established `ExpenseRepository`.

### Project Structure Notes
- **Interface**: `src/interface/cli.py` for CLI logic.
- **Entry Point**: `main.py` in the root directory.

### Latest Tech Information (2026)
- **prompt_toolkit (3.0.52)**: Implemented lazy initialization to resolve terminal buffer errors during automated testing.
- **Typer (0.24.0)**: Utilized for the main CLI entry point.

### References
- [Source: _bmad-output/planning-artifacts/architecture.md#API & Communication Patterns]
- [Source: _bmad-output/planning-artifacts/ux-design-specification.md#User Journey Flows]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 1.4: Interactive Ritual Shell]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Built the `InteractiveShell` with `prompt_toolkit` supporting a stateful entry session.
- Integrated the regex parser and atomic repository for a complete end-to-end data flow.
- Implemented time-based duplicate detection (60s window) with "Soft-Feedback" messaging.
- Scaffolded `main.py` as the user entry point.
- Verified all components with 100% test coverage across models, parser, repository, and CLI logic.

### File List
- `src/interface/cli.py`
- `main.py`
- `tests/interface/test_cli.py`
