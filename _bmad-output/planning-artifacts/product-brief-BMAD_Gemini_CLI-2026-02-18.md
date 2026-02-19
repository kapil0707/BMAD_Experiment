---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments: ['_bmad-output/brainstorming/brainstorming-session-2026-02-18.md']
date: 2026-02-18
author: Kapil
---

# Product Brief: BMAD_Gemini_CLI

## Executive Summary

The **Personal Expense Tracker** (Phase 1) is a lightweight, CLI-first application designed for individuals who have outgrown unreliable "mental math" but find existing financial apps too slow, bloated, or complex. By prioritizing "Surgical Simplicity" and rapid single-line entry, the tool provides immediate financial clarity. It transforms abstract numbers into meaningful insights through "Time-Trade" analysis (mapping dollars to life-hours) and narrative-based summaries, enabling better financial planning without the overhead of a traditional UI.

---

## Core Vision

### Problem Statement
Financial planning is often abandoned because the friction of data entry in existing tools is too high, and the resulting data is too abstract to drive behavioral change.

### Problem Impact
Users rely on "mental math," which leads to a lack of visibility into true spending patterns. This "data blindness" results in sub-optimal financial decisions and missed opportunities for long-term planning.

### Why Existing Solutions Fall Short
Current market solutions are "too slow" and have UIs that are "not simple." They focus on comprehensive accounting rather than rapid capture and meaningful visualization, making the act of tracking feel like a chore rather than a benefit.

### Proposed Solution
A logic-first CLI tracker that emphasizes "Frictionless Interaction." It allows for single-line rapid entry and provides "Narrative Visualization"—turning raw logs into "Stories" and "Time-Trade" metrics that help users immediately visualize the impact of their spending.

### Key Differentiators
- **Surgical Simplicity:** Optimized for CLI speed and minimal friction.
- **Time-Trade Analysis:** Replaces abstract currency with "Hours of Life" worked.
- **Story-Based Summaries:** Replaces dry charts with narrative summaries that describe the user's "financial story" for the week.

## Target Users

### Primary Users

**The Household Finance Architect (e.g., "Anita")**
*   **Context:** A dedicated homemaker managing a multi-person household budget. Her day is a whirlwind of groceries, bills, school expenses, and miscellaneous household needs.
*   **Motivations:** She wants to ensure the family's financial health, eliminate "invisible" leaks in the budget, and feel a sense of control over where the money is going.
*   **Problem Experience:** Anita currently uses "mental math" or a notebook, which makes it hard to see patterns over time. Traditional finance apps are "too slow" and cluttered with features she doesn't need (like investment tracking), making them feel like a chore.
*   **Success Vision:** A simple, reliable "End-of-Day" ritual where she can type a few lines and see a "Story" of her day's spending. She says, "Finally, I can see where the money actually goes without being an accountant."

### Secondary Users

**The "Minimalist Starter" (e.g., "Sam")**
*   **Context:** A young professional or student living on their first independent budget. 
*   **Motivations:** Wants to build good habits early without the friction of a complex app.
*   **Influence:** Sam is attracted to the "surgical simplicity" and the "Time-Trade" metric to help curb impulsive spending.

## User Journey

### Discovery
Anita realizes her mental tracking is failing when she can't account for $50 at the end of the week. She searches for a "simple expense logger" and finds this lightweight tool.

### Onboarding
Anita opens the CLI for the first time. The app greets her simply and asks for her hourly rate (for the Time-Trade feature). She enters her data for today in under 60 seconds.

### Core Usage
After the house is quiet, Anita spends 2 minutes entering her day's spending: `25.50 groceries #school`, `10.00 gas`. The app's single-line entry makes this painless.

### Success Moment
At the end of the first week, Anita runs the summary. Instead of just a table, the app tells her: *"Your week was a 'Home Comfort' story, but you traded 5 hours of 'Time' for unplanned school supplies."* Anita finally "visualizes" the leak she was looking for.

### Long-term
The tool becomes her nightly habit. She feels more confident in her monthly financial planning because she is no longer "blind" to her expenditures.

## Success Metrics

Success for the **Personal Expense Tracker** is defined by the seamless integration of accurate data capture into the user's daily ritual. We are successful when the user moves from "mental math" to a data-driven understanding of their household finances with zero friction.

### Business Objectives

*   **Foundation Integrity:** Achieving **100% Data Accuracy** in local persistence (JSON/SQLite). The core objective is to ensure that what is entered is exactly what is stored and reported, with zero data loss between sessions.
*   **Early Retention:** Achieving a **Retention Rate** where users who start in Week 1 are still active in Week 4, proving the tool's long-term utility over "mental math."

### Key Performance Indicators

*   **KPI 1: Habit Strength:** Average number of entries per user per week (Target: 15+ entries).
*   **KPI 2: Accuracy Audit:** Zero reported discrepancies between raw entry logs and summary reports during Phase 1 testing.
*   **KPI 3: Retention Pulse:** % of users still active 30 days after first entry (Target: 60%+ for Phase 1).

## MVP Scope

### Core Features
*   **Rapid Single-Line Capture:** A high-speed CLI input engine that parses strings like `12.50 lunch #office` or `50.00 groceries`. It automatically handles dates (defaulting to today) and extracts hashtags as categories/metadata.
*   **Smart Categorization:** A flexible tagging system that allows the user to organize expenses without a rigid database structure.
*   **Time-Trade Metric:** An optional setting where the user inputs an hourly rate, allowing the app to display the "cost in hours" for every entry and summary.
*   **Narrative "Story" Summaries:** A weekly/monthly report generator that translates raw data into a short, text-based narrative (e.g., "The Gourmet Adventure Story").
*   **Reliable Local Persistence:** A robust implementation of JSON or SQLite storage to ensure 100% data accuracy and session persistence.
*   **Gap Analysis Alerts:** A simple check upon startup that notifies the user if there are days with missing entries.

### Out of Scope for MVP
*   **Graphical User Interface (GUI/Web UI):** Phase 1 is strictly CLI-based.
*   **Cloud Synchronization:** Data stays 100% local for privacy and simplicity.
*   **Automated Bank Integration:** All entries are manual to maintain the "End-of-Day Ritual."
*   **Advanced Budgeting/Forecasting:** No complex financial modeling; the focus is on capture and visualization.

### MVP Success Criteria
*   **Friction Check:** User can log 5 expenses in under 60 seconds.
*   **Integrity Check:** Zero data loss or corruption over a 30-day testing period.
*   **Insight Check:** The "Story" summary correctly identifies the top spending category and its "Time-Trade" impact.

### Future Vision
*   **Phase 2: Web Interface:** Porting the core logic to a clean, minimalist web UI while maintaining the "Rapid Capture" philosophy.
*   **Phase 3: Smart Predictive Tagging:** Using local history to suggest categories for common keywords.
*   **Phase 4: Export & Shared Reports:** Allowing for export of "Stories" to PDFs or CSVs for family financial planning meetings.

<!-- Content will be appended sequentially through collaborative workflow steps -->
