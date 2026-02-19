# Story 4.2: Narrative "Story" Generator

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want the system to describe my weekly spending as a short, meaningful story,
so that I can visualize my habits emotionally rather than mathematically.

## Acceptance Criteria

1. **Given** a set of aggregated data, **When** the storyteller engine runs, **Then** it selects a story template based on the top-spending category (e.g., "The Gourmet Adventure Story" for `#food`).
2. **Given** the narrative summary, **When** generated, **Then** it must include the total Time-Trade impact for the period as a primary insight (e.g., *"You traded 15 hours of your life this week for 'Home Comforts'."*).
3. **Given** multiple expenses, **When** a story is generated, **Then** it should attempt to identify one "Spending Leak" (a high-frequency, low-value category or item) to highlight to the user.

## Tasks / Subtasks

- [x] Implement Storyteller Engine (AC: 1, 2)
  - [x] Create `src/domain/storyteller.py`
  - [x] Define story templates mapping tags to narrative styles:
    - `#food` -> "Gourmet Adventure"
    - `#home` -> "Home Sanctuary"
    - `#work` -> "Professional Investment"
    - `#uncategorized` -> "The Mystery Leak"
  - [x] Implement `generate_story(aggregation: AggregationResult) -> str`
- [x] Implement "Spending Leak" Detection (AC: 3)
  - [x] Add logic to identify the category with the most entries or a significant "uncategorized" volume.
  - [x] Add a specific narrative line for the detected leak.
- [x] Verify Narrative Generation (AC: 1, 2, 3)
  - [x] Create `tests/domain/test_storyteller.py`
  - [x] Write unit tests to verify:
    - Correct template selection based on top category.
    - Time-Trade inclusion in the text.
    - Presence of the "Spending Leak" insight.

## Dev Notes

### Architecture Patterns & Constraints
- **Domain Logic**: The storyteller engine is strictly decoupled from the CLI interface, residing in `src/domain/storyteller.py`.
- **Template System**: Utilized flexible Python string templates to maintain the "Supportive Peer" voice.
- **Spending Insights**: Automated "Spending Leak" detection triggers based on uncategorized volume thresholds (>20%) or high category fragmentation.

### Project Structure Notes
- **Domain**: `src/domain/storyteller.py`
- **Tests**: `tests/domain/test_storyteller.py`

### Latest Tech Information (2026)
- **Python 3.10+**: Leveraged `max()` with a key selector for efficient top-category identification.

### References
- [Source: _bmad-output/planning-artifacts/ux-design-specification.md#Executive Summary]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 4.2: Narrative "Story" Generator]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Developed the core `generate_story` engine transforming raw data into narrative insights.
- Implemented category-specific templates for `#food`, `#home`, `#work`, and `#edu`.
- Built automated insight generation for budget "leaks" and spending fragmentation.
- Verified all narratives via unit tests in `tests/domain/test_storyteller.py`.

### File List
- `src/domain/storyteller.py`
- `tests/domain/test_storyteller.py`
