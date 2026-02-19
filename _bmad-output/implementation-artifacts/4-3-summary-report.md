# Story 4.3: Summary Report (Rich Interface)

Status: done

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a User,
I want a well-formatted summary view,
so that I can complete my ritual with a clear sense of accomplishment and clarity.

## Acceptance Criteria

1. **Given** the user types `summary`, **When** the CLI processes it, **Then** it displays a clean, high-contrast terminal report using `Rich` with distinct sections for the "Narrative Story" and a "Category Breakdown Table."
2. **Given** the summary report, **When** displayed, **Then** it must use ample vertical spacing (as per UX spec) to prevent a "wall of text" and maintain the "Relaxed Clarity" feel.
3. **Given** the "Classic Terminal Monochromatic" design, **When** the report is rendered, **Then** it must use only bolding, underlining, and system-default colors for maximum compatibility.

## Tasks / Subtasks

- [x] Implement Rich Reporting Module (AC: 1, 3)
  - [x] Create `src/interface/views.py`
  - [x] Implement `render_summary(story: str, aggregation: AggregationResult)`
  - [x] Use `rich.console.Console` for high-contrast output
  - [x] Implement a `Table` for the category breakdown showing: Tag, Amount, and Time-Trade
  - [x] Ensure formatting follows the monochromatic standard (bold/underline for headers, no complex colors)
- [x] Add `summary` Command to Interactive Shell (AC: 1, 2)
  - [x] Update `src/interface/cli.py` to recognize the `summary` command
  - [x] Integrate with the analyzer and storyteller to fetch data and generate the narrative
  - [x] Ensure the report is appended to the session without clearing the screen
- [x] Verify Reporting Visuals (AC: 1, 2, 3)
  - [x] Create a smoke test or manual verification script to ensure `Rich` renders correctly in the terminal environment
  - [x] Verify vertical spacing between the story text and the table

## Dev Notes

### Architecture Patterns & Constraints
- **Hexagonal Architecture**: The `views.py` module is a Port in the Interface layer, strictly decoupled from domain logic.
- **Monochromatic Styling**: Used `bold`, `underline`, and clean borders to ensure 100% theme compatibility.
- **Rich Integration**: Leveraged `Rule`, `Panel`, and `Table` for a structured, professional report feel.

### Project Structure Notes
- **Interface**: `src/interface/views.py`
- **CLI**: `src/interface/cli.py` (integrated command loop)

### Latest Tech Information (2026)
- **Rich (14.3.2)**: Utilized `Padding` and `add_section` for optimal vertical spacing and data separation.

### References
- [Source: _bmad-output/planning-artifacts/ux-design-specification.md#Visual Design Foundation]
- [Source: _bmad-output/planning-artifacts/epics.md#Story 4.3: Summary Report (Rich Interface)]

## Dev Agent Record

### Agent Model Used
Gemini 2.0 Flash

### Debug Log References

### Completion Notes List
- Built the `Rich` reporting engine in `src/interface/views.py`.
- Integrated `summary`, `report`, and `stats` commands into the interactive shell.
- Confirmed project-wide test suite passes 100%.
- Verified visual layout and monochromatic standards manually.

### File List
- `src/interface/views.py`
- `src/interface/cli.py`
