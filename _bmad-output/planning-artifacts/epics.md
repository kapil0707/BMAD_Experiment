---
stepsCompleted: [1, 2, 3, 4]
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/architecture.md', '_bmad-output/planning-artifacts/ux-design-specification.md']
workflowType: 'epics_and_stories'
status: 'complete'
completedAt: '2026-02-19'
---

# BMAD_Gemini_CLI - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for BMAD_Gemini_CLI, decomposing the requirements from the PRD, UX Design, and Architecture requirements into implementable stories.

## Requirements Inventory

### Functional Requirements

FR1: Users can record expenses via single-line input: `[amount] [description] #[tag]`.
FR2: Users can specify historical dates for past entries.
FR3: System extracts multiple hashtags as metadata/categories.
FR4: System calculates total spend per hashtag for any time period.
FR5: System transforms currency into "Time-Trade" hours based on user-defined rate.
FR6: System generates text-based "Story" summaries of spending patterns.
FR7: System saves all entries to local JSON/SQLite files.
FR8: System creates local backups of data files upon every write.
FR9: System prevents duplicate entries through hash/timestamp checks.
FR10: System triggers Gap Analysis if consecutive days are missing logs.

### NonFunctional Requirements

NFR1: Performance: Interaction latency <200ms; startup time <500ms.
NFR2: Reliability: 100% data recoverability via "safe-save" atomic operations.
NFR3: Security: 100% local sovereignty; no external network calls or data leaks.
NFR4: Usability: Human-readable error guidance for parsing failures (no stack traces).

### Additional Requirements

- **Starter Stack**: Use Python 3.10+ with Typer, Rich, prompt_toolkit, Pydantic, and TinyDB.
- **Architectural Pattern**: Hexagonal Architecture (Ports & Adapters) to decouple core logic from CLI/DB.
- **Data Integrity**: Implement Atomic Write wrapper for TinyDB (Write to .tmp -> Rename).
- **UX Voice**: "Soft-Feedback" standard for errors (e.g., "I missed the price! Try '12.50 lunch #food'").
- **Parsing Strategy**: Regex-Based Parser for "Surgical Simplicity" and sub-second performance.
- **State Management**: 7-day lookback calendar check for Gap Analysis trigger on startup.
- **Visual Foundation**: Classic Terminal Monochromatic (monospaced, structural spacing).

### FR Coverage Map

FR1: Epic 1 - Single-line expense recording logic.
FR2: Epic 2 - Historical date support for backdated logs.
FR3: Epic 1 - Multi-hashtag extraction and metadata parsing.
FR4: Epic 4 - Spending aggregation and hashtag-based totals.
FR5: Epic 2 - Currency-to-Life-Hour conversion logic.
FR6: Epic 4 - Narrative text "Story" generation engine.
FR7: Epic 1 - Local TinyDB persistence layer.
FR8: Epic 3 - Atomic write and local backup operations.
FR9: Epic 1 - Duplicate entry detection and hash checks.
FR10: Epic 3 - 7-day lookback Gap Analysis startup trigger.

## Epic List

### Epic 1: The Foundation & Surgical Entry
Establish the core interactive CLI shell and the underlying data persistence layer, allowing users to log expenses in under 5 seconds.
**FRs covered:** FR1, FR3, FR7, FR9.

### Epic 2: Time-Trade & Insight Feedback
Reframing spending as "Life-Time" worked by calculating the Time-Trade impact of every entry and providing temporal flexibility with historical logs.
**FRs covered:** FR2, FR5.

### Epic 3: The Recovery Ritual (Gap Analysis)
Proactive data integrity maintenance that helps users stay on track by identifying and prompting for missing entries from the past 7 days.
**FRs covered:** FR8, FR10.

### Epic 4: Narrative Financial Storytelling
Transforming raw data into meaningful financial clarity through text-based stories and hashtag aggregation.
**FRs covered:** FR4, FR6.

## Epic 1: The Foundation & Surgical Entry
**Goal:** Establish the core interactive CLI shell and the underlying data persistence layer, allowing users to log expenses in under 5 seconds.

### Story 1.1: Project Scaffold & Domain Models
As an AI Developer,
I want to initialize the project structure and domain models,
So that the system has a type-safe foundation for expenses.

**Acceptance Criteria:**
- **Given** a new repository, **When** I initialize the project, **Then** the directory structure follows the Hexagonal pattern (`src/domain`, `src/infrastructure`, `src/interface`, `tests`).
- **Given** the domain layer, **When** I define the `Expense` Pydantic model, **Then** it must include `amount` (float), `description` (string), `tags` (list), and `timestamp` (datetime).
- **Given** the project setup, **When** I run `pytest`, **Then** it should discover the tests directory with zero failures.

### Story 1.2: Atomic TinyDB Persistence
As a User,
I want my data saved instantly and safely to a local file,
So that I never lose a record even if my computer crashes.

**Acceptance Criteria:**
- **Given** a valid `Expense` model, **When** I save it via the Infrastructure Repository, **Then** it is stored in a local `ledger.json` file using TinyDB.
- **Given** a write operation, **When** the system saves data, **Then** it must use an atomic "Write-to-Temp and Rename" pattern to prevent file corruption.
- **Given** existing data, **When** I retrieve expenses, **Then** they are correctly reconstituted into Pydantic models with 100% field accuracy.

### Story 1.3: Surgical Single-Line Parser (Regex)
As a User,
I want to type a single line like `12.50 lunch #food` and have it correctly split,
So that I can log expenses in under 5 seconds without multiple prompts.

**Acceptance Criteria:**
- **Given** the input string `45.00 groceries #home #weekly`, **When** the parser runs, **Then** it returns an object with `amount=45.0`, `description="groceries"`, and `tags=["home", "weekly"]`.
- **Given** an input without tags like `10 coffee`, **When** the parser runs, **Then** it successfully extracts the amount and description with an empty tag list.
- **Given** an invalid input (e.g., missing price), **When** the parser fails, **Then** it returns the specific "Soft-Feedback" message: *"I missed the price! Try '12.50 lunch #food'"*.

### Story 1.4: Interactive Ritual Shell (Typer + prompt_toolkit)
As a User,
I want an interactive CLI shell that stays open for multiple entries,
So that I can complete my nightly ritual without restarting the application for every item.

**Acceptance Criteria:**
- **Given** the application starts, **When** I enter the interactive mode, **Then** I am presented with a persistent `>` prompt powered by `prompt_toolkit`.
- **Given** a successful entry, **When** I submit it, **Then** the system displays a 1-line confirmation including the saved amount and tag, and stays open for the next input.
- **Given** a duplicate entry attempt, **When** I submit a record identical to one added in the last 60 seconds, **Then** the system prevents the write and warns me of a potential duplicate.

## Epic 2: Time-Trade & Insight Feedback
**Goal:** Reframing spending as "Life-Time" worked by calculating the Time-Trade impact of every entry and providing temporal flexibility with historical logs.

### Story 2.1: Time-Trade Calculation Logic
As a User,
I want the system to calculate how many hours of work an expense represents,
So that I can understand the real cost of my spending.

**Acceptance Criteria:**
- **Given** an hourly rate of `$50.00` in my user configuration, **When** I log an expense of `$100.00`, **Then** the system calculates a Time-Trade value of `2.0` hours.
- **Given** a calculated Time-Trade value, **When** it results in a fraction (e.g., 0.5 hours), **Then** it should be rounded to 1 decimal place for readability.
- **Given** a zero or missing hourly rate, **When** the calculation is triggered, **Then** the system should gracefully default the Time-Trade value to `0` or `N/A` without crashing.

### Story 2.2: Instant Insight Loop (CLI Output)
As a User,
I want to see the Time-Trade value immediately after I log an expense,
So that I get an emotional "wake-up call" for every purchase.

**Acceptance Criteria:**
- **Given** a successful single-line entry, **When** the system confirms the save, **Then** the confirmation message must include the Time-Trade value in parentheses (e.g., *"Added $45.00 to #groceries (Time-Trade: 2.2h). Done."*).
- **Given** the "Surgical Simplicity" mandate, **When** displaying the Time-Trade confirmation, **Then** it must be part of the single-line feedback message to minimize screen clutter.
- **Given** a multi-hashtag entry, **When** confirmed, **Then** the Time-Trade value remains calculated on the total amount of the entry.

### Story 2.3: Natural Language Historical Logging
As a User,
I want to specify a date for an expense using natural language (e.g., "yesterday"),
So that I can maintain an accurate ledger even if I miss a day.

**Acceptance Criteria:**
- **Given** the input string `yesterday 15.00 lunch #food`, **When** the parser runs, **Then** it correctly assigns the expense to the date exactly one day before today.
- **Given** a specific date string like `Feb 15`, **When** provided in the entry line, **Then** the system assigns the expense to that specific calendar date.
- **Given** an entry without a date keyword, **When** parsed, **Then** it defaults to the current system date automatically.

## Epic 3: The Recovery Ritual (Gap Analysis)
**Goal:** Proactive data integrity maintenance that helps users stay on track by identifying and prompting for missing entries from the past 7 days.

### Story 3.1: 7-Day Calendar Gap Detection
As a User,
I want the system to compare my recorded expenses against a 7-day calendar,
So that I know exactly which days I forgot to log.

**Acceptance Criteria:**
- **Given** a set of expenses in the ledger, **When** the application starts, **Then** the domain analyzer identifies any calendar dates in the last 7 days (including today) that have zero associated records.
- **Given** a list of missing dates, **When** the analysis is complete, **Then** the system returns a list of specific, human-readable date names (e.g., "Tuesday, Wednesday") for the interface to display.
- **Given** a ledger with no gaps, **When** analyzed, **Then** the system returns an empty list, allowing the application to proceed straight to the standard entry mode.

### Story 3.2: Interactive "Catch-Up" Prompt
As a User,
I want a welcoming startup message that invites me to catch up on missing dates,
So that I can easily maintain my daily habit.

**Acceptance Criteria:**
- **Given** the gap analysis identifies missing days, **When** the CLI launches, **Then** it displays a "Soft-Feedback" message: *"Welcome back, Anita. I see 3 missing entries from Tue-Thu. Want to catch up?"*
- **Given** the catch-up prompt, **When** I enter a transaction during this state, **Then** the system automatically applies the first missing date from the gap list to that transaction.
- **Given** multiple missing days, **When** I log an entry for one gap, **Then** the system immediately prompts for the next missing date until all gaps are filled or the user skips the process.

### Story 3.3: Automated Local Backups
As a User,
I want the system to create a dated backup of my ledger file,
So that I can recover my data if the main file is corrupted or deleted.

**Acceptance Criteria:**
- **Given** a successful write to the ledger, **When** the write is complete, **Then** the system creates a copy of the `ledger.json` in a `data/backups/` directory named with the current timestamp.
- **Given** multiple backups, **When** the backup directory exceeds 10 files, **Then** the system automatically deletes the oldest backup to save local disk space.
- **Given** a corrupted main file, **When** the system detects a JSON load failure, **Then** it provides clear instructions to the user on how to manually restore the latest backup.

## Epic 4: Narrative Financial Storytelling
**Goal:** Transforming raw data into meaningful financial clarity through text-based stories and hashtag aggregation.

### Story 4.1: Hashtag Aggregation Engine
As a User,
I want to see the total amount spent in specific categories,
So that I can identify where my money is going.

**Acceptance Criteria:**
- **Given** a set of expenses over the last 30 days, **When** the analyzer runs, **Then** it must correctly aggregate the total `amount` for every unique hashtag encountered.
- **Given** an expense with multiple hashtags (e.g., `#home #weekly`), **When** aggregated, **Then** the amount is added to both categories independently.
- **Given** an expense without hashtags, **When** aggregated, **Then** it must be grouped under a default `#uncategorized` label for total accuracy.

### Story 4.2: Narrative "Story" Generator
As a User,
I want the system to describe my weekly spending as a short, meaningful story,
So that I can visualize my habits emotionally rather than mathematically.

**Acceptance Criteria:**
- **Given** a set of weekly data, **When** the storyteller engine runs, **Then** it selects a story template based on the top-spending category (e.g., "The Gourmet Adventure Story" for `#food`).
- **Given** the narrative summary, **When** generated, **Then** it must include the total Time-Trade impact for the week as a primary insight (e.g., *"You traded 15 hours of your life this week for 'Home Comforts'."*).
- **Given** multiple weeks of data, **When** a story is generated, **Then** it should attempt to identify one "Spending Leak" (e.g., a high-frequency, low-value category) to highlight to the user.

### Story 4.3: Summary Report (Rich Interface)
As a User,
I want a well-formatted summary view,
So that I can complete my ritual with a clear sense of accomplishment and clarity.

**Acceptance Criteria:**
- **Given** the user types `summary`, **When** the CLI processes it, **Then** it displays a clean, high-contrast terminal report using `Rich` with distinct sections for the "Narrative Story" and a "Category Breakdown Table."
- **Given** the summary report, **When** displayed, **Then** it must use ample vertical spacing (as per UX spec) to prevent a "wall of text" and maintain the "Relaxed Clarity" feel.
- **Given** the "Classic Terminal Monochromatic" design, **When** the report is rendered, **Then** it must use only bolding, underlining, and system-default colors for maximum compatibility.
