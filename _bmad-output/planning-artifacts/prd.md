---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-02b-vision', 'step-02c-executive-summary', 'step-03-success', 'step-04-journeys', 'step-05-domain', 'step-06-innovation', 'step-07-project-type', 'step-08-scoping', 'step-09-functional', 'step-10-nonfunctional', 'step-11-polish']
inputDocuments: ['_bmad-output/planning-artifacts/product-brief-BMAD_Gemini_CLI-2026-02-18.md', '_bmad-output/brainstorming/brainstorming-session-2026-02-18.md']
workflowType: 'prd'
classification:
  projectType: cli_tool
  domain: general/personal_finance
  complexity: low
  projectContext: greenfield
---

# Product Requirements Document: BMAD_Gemini_CLI

**Author:** Kapil
**Date:** 2026-02-18

## Executive Summary
**BMAD_Gemini_CLI** is a high-speed, logic-first personal finance engine designed to eliminate "mental math anxiety" for homemakers through a frictionless end-of-day ritual. By prioritizing rapid data capture and narrative visualization, it transforms abstract spending logs into actionable financial clarity.

### What Makes This Special
- **Time-Trade Metric:** Reframes monetary costs as hours of life-time worked.
- **Narrative Summaries:** Describes weekly spending as a human-readable "Story" rather than a spreadsheet.
- **Surgical Simplicity:** Single-line CLI interface optimized for speed (<60 seconds per session).

## Project Classification
- **Project Type:** CLI Tool (Interactive/Rapid Capture)
- **Domain:** Personal Finance / Productivity
- **Complexity:** Low (Local persistence)
- **Project Context:** Greenfield

## Success Criteria
- **Habit Formation:** Users log expenses 5/7 days per week.
- **Insight Realization:** Users identify one discretionary spending "leak" within 30 days via "Story" summaries.
- **Data Integrity:** 100% data accuracy with zero records lost over a 30-day period.
- **Retention:** 60%+ user retention after the first 30 days.

## Product Scope
- **MVP (Phase 1):** Single-line parsing, Time-Trade overlay, Narrative summaries, JSON/SQLite persistence, Gap Analysis startup trigger.
- **Growth (Phase 2):** Minimalist Web UI, CSV/PDF export, budget guardrails.
- **Vision (Future):** Predictive tagging, multi-device local sync.

## User Journeys
### 1. The End-of-Day Ritual (Primary Success)
Anita sits down after a busy day. She opens the CLI and logs her receipts (`45.00 groceries #weekly`) in under 60 seconds. She runs `summary` and receives a "Gourmet Adventure" story, confirming she is on track.
### 2. Receipt Recovery (Primary Edge Case)
Anita misses three days of logs. Upon startup, the **Gap Analysis** triggers: "Missing entries for Tue-Thu. Want to catch up?" She batch-processes the missing receipts with historical dates, maintaining 100% data integrity.

## Functional Requirements
### Data Capture
- **FR1:** Users can record expenses via single-line input: `[amount] [description] #[tag]`.
- **FR2:** Users can specify historical dates for past entries.
- **FR3:** System extracts multiple hashtags as metadata/categories.
### Analysis
- **FR4:** System calculates total spend per hashtag for any time period.
- **FR5:** System transforms currency into "Time-Trade" hours based on user-defined rate.
- **FR6:** System generates text-based "Story" summaries of spending patterns.
### Integrity & Persistence
- **FR7:** System saves all entries to local JSON/SQLite files.
- **FR8:** System creates local backups of data files upon every write.
- **FR9:** System prevents duplicate entries through hash/timestamp checks.
- **FR10:** System triggers Gap Analysis if consecutive days are missing logs.

## Non-Functional Requirements
- **Performance:** Interaction latency must be <200ms; startup time <500ms.
- **Reliability:** 100% data recoverability via "safe-save" atomic operations.
- **Security:** 100% local sovereignty; no external network calls or data leaks.
- **Usability:** Human-readable error guidance for parsing failures (no stack traces).
