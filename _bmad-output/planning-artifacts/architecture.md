---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/product-brief-BMAD_Gemini_CLI-2026-02-18.md', '_bmad-output/planning-artifacts/ux-design-specification.md', '_bmad-output/brainstorming/brainstorming-session-2026-02-18.md']
workflowType: 'architecture'
lastStep: 8
status: 'complete'
completedAt: '2026-02-19'
project_name: 'BMAD_Gemini_CLI'
user_name: 'Kapil'
date: '2026-02-19'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**
The system requires a robust parsing engine capable of handling single-line inputs without strict delimiters. It must support metadata extraction (hashtags), historical date logging, and gap detection for missed days. The analysis engine must perform real-time currency-to-life-hour conversions and generate narrative text summaries.

**Non-Functional Requirements:**
Architecture must prioritize local persistence (JSON/SQLite) with atomic write operations to guarantee zero data loss. Startup time must be <500ms and interaction latency <200ms to maintain the "Frictionless Interaction" mandate. Security is simplified by a "No-Cloud" policy.

**Scale & Complexity:**
The project is a lightweight personal tool, but the UX requirement for "conversational" logic in a CLI adds complexity to the input handling and feedback loop.

- Primary domain: CLI Utility / Personal Finance
- Complexity level: Low (Architectural) / Medium (Logic/UX)
- Estimated architectural components: 4 (Parser, Data Manager, Analysis Engine, Story Generator)

### Technical Constraints & Dependencies

- **Local-Only:** No external APIs or cloud sync permitted in MVP.
- **Terminal Compatibility:** Must work across standard shell environments (CMD, PowerShell, Bash).
- **Persistence:** Dependency on local file system with high reliability requirements.

### Cross-Cutting Concerns Identified

- **Atomicity:** Ensuring file writes never result in corrupted data.
- **Feedback Loop:** Providing human-centric error handling and value-added confirmations (Time-Trade).
- **State Management:** Tracking the "Gap Analysis" state to trigger catch-up prompts.

## Starter Template Evaluation

### Primary Technology Domain

**CLI Tool / Interactive Personal Finance Engine** using Python.

### Selected Starter: Modern Python CLI (Typer Stack)

**Rationale for Selection:**
Typer provides the best path for your future API/Web expansion because its logic is built on type hints, similar to FastAPI. Combining it with `prompt_toolkit` ensures the "End-of-Day Ritual" feels like a smooth conversation rather than a rigid command sequence.

**Initialization Command:**

```bash
# Initialize with a virtual environment and core libraries
python -m venv venv
venv\Scripts\activate
pip install typer rich prompt_toolkit pydantic tinydb
```

**Architectural Decisions Provided by Starter:**

**Language & Runtime:**
Python 3.10+ leveraging modern type hints and `pydantic` for data validation.

**Styling Solution:**
`Rich` standardizes all terminal output with color, tables, and narrative formatting.

**Build Tooling:**
`venv` + `pip` for standard Python environment management on Windows.

**Testing Framework:**
`pytest` for industry-standard Python logic testing.

**Code Organization:**
Modular structure with separation of CLI commands, parsing logic, and storage.

**Development Experience:**
Type-safe development with immediate feedback via Typer and Pydantic.

## Core Architectural Decisions

### Decision Priority Analysis

**Critical Decisions (Block Implementation):**
- **Data Persistence:** TinyDB with Atomic Write wrappers for 100% data integrity.
- **Logic Separation:** Hexagonal Architecture (Ports & Adapters) to ensure Core Logic (Parsing/Storytelling) is decoupled from the CLI interface for future Web/API porting.

**Important Decisions (Shape Architecture):**
- **Parsing Strategy:** Regex-Based Parser for high-speed "Surgical Simplicity."
- **Gap Analysis:** 7-day lookback calendar check on startup to trigger the end-of-day ritual.

**Deferred Decisions (Post-MVP):**
- **Cloud Sync:** No network calls in MVP.
- **Local Encryption:** Default to Plaintext JSON for user data sovereignty; security via OS file permissions.

### Data Architecture
- **Database:** TinyDB (JSON-based) version 4.8.0+.
- **Pattern:** Atomic File Replace (Write to `.tmp` -> Rename) to prevent file corruption on system crash.
- **Rationale:** TinyDB is Pythonic, document-oriented, and fits the intermediate skill level while keeping data in a clean JSON format.

### API & Communication Patterns
- **Architecture Style:** Ports and Adapters (Hexagonal).
- **Boundary:** Domain logic (Expense, TimeTrade, Story) has zero dependencies on Typer or Rich.
- **Rationale:** Direct path to exposing the core engine via a FastAPI/Web interface in Phase 2.

### Security
- **Data Sovereignty:** Local Plaintext JSON.
- **Rationale:** Prioritizes "Surgical Simplicity" and allows users easy access to their own data for manual backups.

### Decision Impact Analysis

**Implementation Sequence:**
1. Setup Domain Models (Pydantic).
2. Implement TinyDB Repository with Atomic Writes.
3. Build the Regex Parser Engine.
4. Integrate into Typer CLI with prompt_toolkit for the interactive shell.

## Implementation Patterns & Consistency Rules

### Pattern Categories Defined

**Critical Conflict Points Identified:**
- 4 areas identified: Logic naming, parsing location, error "voice," and test organization.

### Naming Patterns

**Data & JSON Naming:**
- **Standard:** Strict `snake_case` for all TinyDB keys (e.g., `amount_spent`, `tag_list`).
- **Rationale:** Aligns with PEP 8 and prevents transformation friction between the DB and Pydantic models.

**Code Naming Conventions:**
- **Functions/Variables:** `snake_case`.
- **Classes/Models:** `PascalCase`.
- **Files:** `snake_case.py`.

### Structure Patterns

**Project Organization:**
- **Logic Separation:** Core domain logic lives in `src/domain/`, persistence in `src/infrastructure/`, and the CLI interface in `src/interface/`.
- **Tests:** All tests live in a root-level `/tests` directory, mirroring the `src` structure.

### Process Patterns

**Error Handling Patterns:**
- **Voice:** "Soft-Feedback" standard. Use warm, natural language with an example template.
- **Example:** `I missed the price! Try '12.50 lunch #food'` instead of `Error: Invalid input format`.

**Validation Patterns:**
- **Strict Models:** All data ingress/egress must use Pydantic models. No raw dicts passed between layers.

### Enforcement Guidelines

**All AI Agents MUST:**
- Use Pydantic for all data validation at the domain boundary.
- Implement the "Hexagonal" separation: keep CLI/Rich code out of the domain logic.
- Follow PEP 8 naming strictly to ensure shared modules are compatible.

## Project Structure & Boundaries

### Complete Project Directory Structure

```text
bmad_gemini_cli/
├── .env                  # Hourly rate & user config
├── requirements.txt      # typer, rich, prompt_toolkit, pydantic, tinydb
├── main.py               # Entry point (Typer CLI app)
├── data/                 # Local JSON storage (TinyDB)
│   └── ledger.json       # Main expense data
├── src/
│   ├── domain/           # CORE LOGIC (No dependencies on CLI/DB)
│   │   ├── models.py     # Pydantic models (Expense, Summary)
│   │   ├── parser.py     # Regex parsing logic
│   │   ├── analyzer.py   # Time-Trade & Gap Analysis logic
│   │   └── storyteller.py # Narrative generation templates
│   ├── infrastructure/   # EXTERNAL ADAPTERS (Persistence)
│   │   └── repository.py # TinyDB implementation + Atomic writes
│   └── interface/        # USER PORTS (CLI)
│       ├── cli.py        # Typer commands & interactive shell
│       └── views.py      # Rich-based terminal formatting
└── tests/                # Parallel structure for Pytest
    ├── domain/
    ├── infrastructure/
    └── interface/
```

### Architectural Boundaries

**API Boundaries:**
The `src/domain/` layer defines the core engine logic. All external consumers (CLI or future Web API) must interact with this layer via domain models.

**Data Boundaries:**
`src/infrastructure/` is the exclusive owner of data access logic. It translates TinyDB raw JSON into domain models.

**Interface Boundaries:**
`src/interface/` is responsible for all user interaction. No terminal formatting (Rich) or prompt logic (prompt_toolkit) is allowed inside the domain or infrastructure layers.

### Requirements to Structure Mapping

**Feature Mapping:**
- **Surgical Single-Line Entry:** Logic in `src/domain/parser.py`, interaction in `src/interface/cli.py`.
- **Time-Trade & Gap Analysis:** Centralized in `src/domain/analyzer.py`.
- **Narrative Summaries:** Templates and generation in `src/domain/storyteller.py`.
- **Atomic Persistence:** Guaranteed by `src/infrastructure/repository.py`.

### Integration Points

**Data Flow:**
Input string (CLI) -> Parser (Domain) -> Model (Domain) -> Repository (Infrastructure) -> TinyDB (Data).
Output Data (TinyDB) -> Repository (Infrastructure) -> Analyzer (Domain) -> Storyteller (Domain) -> View (Interface/Rich).

## Architecture Validation Results

### Coherence Validation ✅
- **Decision Compatibility:** Python 3.10+, Typer, and TinyDB form a robust, lightweight stack ideal for local Windows CLI tools.
- **Pattern Consistency:** Hexagonal separation ensures that logic remains pure even as interfaces change.
- **Structure Alignment:** The `src/` directory structure strictly follows the identified architectural boundaries.

### Requirements Coverage Validation ✅
- **Functional Requirements:** Every requirement from the PRD is mapped to a specific module (Parser, Analyzer, Storyteller, Repository).
- **Non-Functional Requirements:** Local-first policy, sub-second latency, and data integrity are core architectural tenets.

### Implementation Readiness Validation ✅
- **Decision Completeness:** All critical tech versions and patterns are documented.
- **Pattern Completeness:** AI agents have strict rules for naming, validation, and user feedback "voice."

### Architecture Readiness Assessment
**Overall Status:** READY FOR IMPLEMENTATION
**Confidence Level:** High

**Key Strengths:**
- High modularity via Hexagonal Architecture.
- Strong data integrity via Atomic writes.
- "Conversational" UX baked into the Interface layer patterns.

### Implementation Handoff

**AI Agent Guidelines:**
- Follow all architectural decisions exactly as documented.
- Use implementation patterns consistently (snake_case, Pydantic models).
- Respect the boundary: Keep CLI logic out of the domain.

**First Implementation Priority:**
Initialize the environment and project structure:
```bash
python -m venv venv
venv\Scripts\activate
pip install typer rich prompt_toolkit pydantic tinydb pytest
```
