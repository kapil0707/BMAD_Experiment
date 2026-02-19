---
stepsCompleted: ['step-01-init', 'step-02-discovery', 'step-03-core-experience', 'step-04-emotional-response', 'step-05-inspiration', 'step-06-design-system', 'step-07-defining-experience', 'step-08-visual-foundation', 'step-09-design-directions', 'step-10-user-journeys', 'step-11-component-strategy', 'step-12-ux-patterns', 'step-13-responsive-accessibility']
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/product-brief-BMAD_Gemini_CLI-2026-02-18.md', '_bmad-output/brainstorming/brainstorming-session-2026-02-18.md']
---

# UX Design Specification BMAD_Gemini_CLI

**Author:** Kapil
**Date:** 2026-02-18

---

<!-- UX design content will be appended sequentially through collaborative workflow steps -->

## Executive Summary

### Project Vision
**BMAD_Gemini_CLI** is a "Surgical Simplicity" finance engine designed to bridge the gap between unreliable mental math and complex financial apps. It transforms the end-of-day bookkeeping chore into a meaningful 60-second ritual, using "Time-Trade" metrics and narrative "Stories" to provide instant financial visualization through a terminal.

### Target Users
- **The Household Finance Architect (Anita):** A busy homemaker who values speed, data integrity, and emotional relief from financial "anxiety of the unknown."
- **The Minimalist Habit-Builder (Sam):** A young independent user looking for a low-friction way to curb impulsive spending via Time-Trade awareness.

### Key Design Challenges
- **Humanizing the CLI:** Stripping away the technical "scary" elements of a terminal to create a welcoming, conversational interface.
- **Immediate Logic Correction:** Designing real-time, human-readable feedback for single-line entry failures (e.g., "I missed the price! Try '15.00 lunch #food'").
- **Narrative Hierarchy:** Using text-based formatting (headers, spacing, contrast) to make stories feel like "reports" without a graphical UI.

### Design Opportunities
- **The Insight-First Startup:** Using the "Gap Analysis" moment not as a warning, but as a helpful "How have you been?" check-in.
- **Life-Time Re-framing:** Elevating the "Time-Trade" calculation into a primary "wake-up call" visualization that drives behavioral change.

## Core User Experience

### Defining Experience
The defining interaction of **BMAD_Gemini_CLI** is the **Instant Insight Loop**. The user sends a single line of text (e.g., `45.00 groceries #home`), and the system immediately confirms the entry with a value-added response (e.g., *"Got it! That's 2.5 hours of your Life-Time."*). This turns a chore into a conversational feedback loop.

### Platform Strategy
- **Platform:** Desktop Terminal (Windows, macOS, Linux).
- **Primary Input:** Keyboard-first, command-driven interaction.
- **Decision:** A stateful "shell" approach where the app stays open for multiple entries, maximizing speed during the "End-of-Day Ritual."

### Effortless Interactions
- **Single-Line Parsing:** No separate fields for date, amount, or tag.
- **Keyword Auto-categorization:** If Anita types `lunch`, the app suggests `#food` automatically based on history.
- **Today-by-Default:** No date entry required for current-day expenses.

### Critical Success Moments
- **The First Narrative Reveal:** Generating the first weekly summary and reading a "Story" that makes the budget feel under control.
- **The Recovery Save:** Using the "Gap Analysis" trigger to catch up on 3 days of missed entries in under 2 minutes.

### Experience Principles
- **Log at the Speed of Thought:** No entry should take more than 5-10 seconds.
- **Human-Centric Feedback:** Use warm, natural language for system messages (e.g., *"Welcome back, Anita. Ready to clear your mind for the day?"*).
- **Visualization Through Reframing:** Every dollar is secondary to the "Life-Hour" (Time-Trade) it represents.
- **Zero-Friction Integrity:** Data is saved instantly and atomically—Anita never has to worry about clicking "Save."

## Desired Emotional Response

### Primary Emotional Goals
The primary emotional outcome for **BMAD_Gemini_CLI** is **Relaxed Clarity**. The user should feel **Calm and Focused** during the interaction, exiting the session with a profound sense of **Confidence** that their household finances are understood and secure.

### Emotional Journey Mapping
- **Discovery:** **Skeptical Curiosity** → *"Could this simple tool actually replace my notebook?"*
- **Onboarding:** **Immediate Relief** → *"Oh, this isn't a computer program; it's just a conversation."*
- **The Ritual (Entry):** **Effortless Satisfaction** → The tactile pleasure of quick, successful typing and instant confirmation.
- **The Insight (Summary):** **Guilt-Free Enlightenment** → Receiving a "wake-up call" that feels supportive rather than judgmental.
- **Completion:** **Total Relaxation** → The "mental load" has been fully transferred to the system.

### Micro-emotions
- **Trust (High Priority):** Ensuring Anita feels her data is safe and local.
- **Accomplishment:** The "Daily Streak" and "Gap Analysis" triggers provide a small dopamine hit of success.
- **Clarity vs. Noise:** Every design choice must reduce cognitive load to maintain the "Calm" mandate.

### Design Implications
- **Calm** → Use soft, natural language and avoid aggressive punctuation or all-caps in system messages.
- **Effortless** → Zero multi-step menus; every action is a direct path.
- **Confidence** → Immediate, atomic save confirmations (e.g., *"Got it, Anita. Your data is safe."*).
- **Relaxed** → Use ample vertical spacing in the terminal to prevent the "wall of text" anxiety.

### Emotional Design Principles
- **Design for the 9:00 PM Mindset:** Assume the user is tired and has low cognitive bandwidth.
- **The Supportive Peer Voice:** The CLI should speak like a helpful friend, not a rigid administrator.
- **Integrity Through Transparency:** Always be clear about what was saved and where.

## UX Pattern Analysis & Inspiration

### Inspiring Products Analysis
For Phase 1, we are drawing inspiration from **High-Utility Developer Tools** and **Minimalist Loggers** where the interaction *is* the value.
- **Git / CLI Utils:** Inspiration for rapid, single-command actions and immediate technical feedback.
- **Simple Todo Lists (e.g., Todo.txt):** The pattern of "One line per record" with metadata tags (like `#office` or `@urgent`).
- **Markdown Headers:** Using structural text markers to create hierarchy without a graphical engine.

### Transferable UX Patterns
- **The "Success Path" Feedback:** Borrowing the pattern from CLI tools where a successful command returns a clear, green (or high-contrast) "Done" message with a summary of what happened.
- **Single-Source-of-Truth Config:** Inspired by tools that use a simple, editable `config.json` or `.yaml` file for all user preferences.
- **Tab-Completion (Future):** A standard CLI interaction pattern to speed up tag entry.

### Anti-Patterns to Avoid
- **Multi-Turn Wizards:** Avoid forcing the user through "Question 1... Question 2..." if they've provided everything in a single line.
- **Silent Failures:** Never let an entry fail without telling Anita *exactly* why and how to fix it.
- **Over-Formatting:** Avoid excessive use of ASCII art or complex tables that "break" when the terminal window is resized.

### Design Inspiration Strategy
- **Adopt:** The **Command-Action-Confirmation** loop. It’s the fastest functional path for an end-of-day ritual.
- **Adapt:** Natural language parsing. Instead of strict `cmd -a 12.50`, allow `12.50 lunch` to be the primary functional interaction.
- **Avoid:** Any interaction that requires more than 3 keystrokes to get to the "Summary" view.

## Design System Foundation

### 1.1 Design System Choice
**Logic-Driven Raw Console (Standard I/O)**. We will use the native capabilities of the system terminal (stdin/stdout) without relying on heavy UI frameworks. The "UI" is effectively the conversational logic and text formatting.

### Rationale for Selection
- **Surgical Simplicity:** Minimizes startup time and technical overhead.
- **Universal Compatibility:** Ensures the tool works identically across all operating systems and terminal types.
- **Focus on Anita:** Prioritizes the "End-of-Day Ritual" speed over visual decoration.

### Implementation Approach
- **Standard Output (stdout):** Use structural spacing, line breaks, and simple text dividers (e.g., `---`) to create visual hierarchy.
- **Standard Input (stdin):** Direct single-line listening for rapid entry.
- **ANSI Color Codes (Minimal):** Use only for critical functional feedback (e.g., green for successful save, yellow for gap analysis warnings).

### Customization Strategy
- **The "UX Engine" is the Parser:** Instead of buttons, we are designing robust natural language parsing that handles hashtags and currency values with high tolerance.
- **Narrative Formatting:** Using simple Markdown-style headers in the terminal to make the "Story" summary readable and distinct.

## 2. Core User Experience

### 2.1 Defining Experience
The defining interaction is the **"Silent Entry Engine."** A high-speed, single-line input system where Anita types a record and receives a precise, 1-line confirmation that includes the **Time-Trade** value. It’s built for the user who wants financial clarity without the small talk.

### 2.2 User Mental Model
Anita views the CLI as a **"Digital Ledger."** Her expectation is that the tool is always ready, never lags, and handles her input without forcing her through a "wizard." She wants to dump her data and trust the system to organize it.

### 2.3 Success Criteria
- **Sub-Second Entry:** Total time from terminal launch to "Entry Logged" message is **under 5 seconds**.
- **The "Clean Slate":** Anita feels successful when her "Gap Analysis" returns a zero count of missing days.
- **Immediate Precision:** Success is the app correctly identifying the amount and hashtag without ever asking for clarification.

### 2.4 Novel UX Patterns
We are adapting the **"Power User CLI"** pattern for a non-technical audience.
- **Innovation:** Replacing the standard "Command -Option" syntax with **Natural String Parsing** (e.g., `12.50 lunch #food`).
- **Education:** The "education" is simply a welcoming prompt example on the first run—no manual required.

### 2.5 Experience Mechanics
1.  **Initiation:** Anita launches the app. It immediately displays a 1-line status (e.g., *"3 entries missing from Tue. System Ready."*).
2.  **Interaction:** Anita types `15.00 coffee #discretionary`.
3.  **Feedback:** The app returns a single, high-density line: *"Added $15.00 to #discretionary (Time-Trade: 0.5h). Done."*
4.  **Completion:** Anita exits. The system saves atomically and closes instantly. No "Goodbye" messages—just a clean exit.

## Visual Design Foundation

### Color System
**Classic Terminal Monochromatic.** 
- **Primary:** System Default Text (typically White or Light Gray).
- **Background:** System Default Background (typically Black).
- **Functional Accents:** Minimal use of system-bold text for headers.
- **Rationale:** Ensures 100% readability across all terminal emulators without dependency on ANSI color support.

### Typography System
**System Monospaced.**
- **Body:** Standard system font (Consolas, Courier, etc.).
- **Hierarchy:** 
    - **Level 1 (Session/Summary):** ALL CAPS or Underlined text.
    - **Level 2 (Command Confirmation):** Standard sentence case.
    - **Level 3 (Metadata):** Parenthetical text (e.g., `(Time-Trade: 0.5h)`).

### Spacing & Layout Foundation
**Dense and Efficient.**
- **Vertical Spacing:** Single line breaks between commands. Ample space only for large summaries.
- **Alignment:** Left-aligned by default. Tables (for summaries) use standard character padding for alignment.
- **Dividers:** Simple character-based lines (e.g., `--------------------`) used only to separate the "Ritual" from the "Summary."

### Accessibility Considerations
- **High Contrast:** Relying on the terminal's native high-contrast settings.
- **Screen Reader Friendly:** Pure text output ensures total compatibility with assistive technologies.
- **Clarity:** Avoiding ASCII art or complex symbols that might not render correctly in all environments.

## Design Direction Decision

### Design Directions Explored
We explored four visual approaches ranging from a **Minimalist Ledger** to an **Interactive Guide**. The core tension was between conversational "friendliness" and technical "efficiency."

### Chosen Direction
**Speed with Narration (The "Surgical Story").** This approach combines the sub-second efficiency of a "Silent Power Tool" for data entry with the high-impact, emotional visualization of a "Narrative Journal" for summaries.

### Design Rationale
- **The Ritual:** Anita needs to enter data quickly when she's tired. The sub-second entry respects her time.
- **The Insight:** Raw data is dry. The "Story" summary provides the "wake-up call" and emotional relief she needs to stay motivated.
- **Logic-First:** By focusing on "Narration" through text rather than graphics, we maintain the Phase 1 commitment to a pure logic engine.

### Implementation Approach
- **Entry Mode:** Pure CLI input with 1-line feedback.
- **Summary Mode:** Uses bold headers and descriptive paragraphs to tell the "Financial Story."
- **Visualizer:** A showcase HTML file (`ux-design-directions.html`) was generated to demonstrate the contrast between these states.

## User Journey Flows

### 1. The End-of-Day Ritual (Success Path)
Anita needs to log her day with zero friction. The system prioritizes speed and silent confirmation.

```mermaid
graph TD
    A[Launch App] --> B{Gap Analysis}
    B -- Gaps Found --> C[Display: 'X missing from [Date]. System Ready.']
    B -- No Gaps --> D[Display: 'System Ready.']
    C --> E[User Input: '45.00 groceries #weekly']
    D --> E
    E --> F{Parse Engine}
    F -- Success --> G[Display: 'Added. (Time-Trade: 2.2h). Done.']
    F -- Failure --> H[Display: 'I missed the price! Try: [Amount] [Item] #[Tag]']
    G --> I{Next Command}
    H --> E
    I -- add more --> E
    I -- 'summary' --> J[Narrative Summary Appended to Session]
    I -- 'exit' --> K[Display: 'Data saved. Exiting.']
    K --> L[Atomic Shutdown]
```

### 2. The Reflection Reveal (Summary)
Anita moves from "Task Mode" to "Reflection Mode." The interface shifts from silent to narrative.

- **Trigger:** User types `summary`.
- **Experience:** The terminal appends a high-contrast narrative block. It does not clear the screen, allowing Anita to see her raw entries above the story for context.
- **Outcome:** The "Life-Time" impact is summarized, providing the "Wake-up Call" insight.

### Journey Patterns
- **Immediate Reassurance:** Every action results in an "Added" or "Saved" confirmation.
- **Example-First Error Recovery:** If parsing fails, the system doesn't say "Invalid Syntax"—it shows a successful entry template.
- **Append-Only Focus:** Maintaining the "Digital Ledger" mental model by never hiding past session actions.

### Flow Optimization Principles
- **Keystroke Minimization:** Commands like `add` are optional; the system listens for the amount first.
- **Low Cognitive Load:** No "Are you sure?" prompts. Trust the user and provide a 1-step undo/edit if needed.
- **Stateful Intelligence:** The app remembers where the user left off (Gap Analysis) to automate the "ritual."

## Component Strategy

### Design System Components
We are leveraging the **Logic-Driven Raw Console** (Standard I/O) as our primary library. 
- **Core Components:** `stdin` (Input stream), `stdout` (Output stream), and basic string formatting.

### Custom Components

#### 1. Silent Entry Parser
- **Purpose:** High-speed, natural string extraction.
- **Anatomy:** RegEx-based parser identifying `[Float]`, `[String]`, and `#Tag`.
- **Interaction:** Non-blocking, instant feedback.

#### 2. Narrative Summary Block
- **Purpose:** Converting data to human-readable "Stories."
- **Anatomy:** Structural Header + Template-based Story paragraph + Summary Table.
- **Content:** Aggregated totals and Time-Trade calculations.

### Component Implementation Strategy
Custom logic components will be built as independent functional modules. This "Logic-First" separation ensures that our Phase 1 CLI interaction can be easily ported to a Web UI in Phase 2 without rewriting the core parsing or summary engines.

### Implementation Roadmap
- **Phase 1 (MVP):** Parser, Time-Trade Calculator, and basic Story Template.
- **Phase 2 (Growth):** Advanced Story Templates and Table Formatting.
- **Phase 3 (Vision):** Predictive Tagging and Historical Trend components.

## UX Consistency Patterns

### Feedback Patterns
- **Silent Success:** Every successful entry returns a single line: `Added [Amount] to [Tag]. (TT: [Hours]h). Done.`
- **Helpful Failure:** Parsing errors provide an example template: `I missed the price! Try: '12.50 lunch #food'`
- **Insight Overlay:** Time-Trade data is always displayed in parentheses to separate it from the primary financial data.

### Prompt & Navigation Patterns
- **The "Digital Ledger" Prompt:** A consistent `>` prompt signals the app is ready for the next entry.
- **Omni-Exit:** Commands like `exit`, `quit`, `done`, and `close` all trigger the atomic save and shutdown.
- **Zero-Friction Default:** If a tag is missing, the system defaults to `#uncategorized` to avoid interrupting the flow.

### Empty State Pattern
- **The First-Run Welcome:** A 1-line educational greeting: `Welcome back. Type '45.00 groceries #home' to start your ritual.`

## Responsive Design & Accessibility

### Responsive Strategy
- **Terminal Width Adaptation:** Narrative summaries are constrained to 80 characters per line to ensure readability in maximized windows.
- **List-View Fallback:** If terminal width is < 40 characters, tables switch to a sequential list format.

### Accessibility Strategy
- **Screen Reader Optimized:** Pure text output ensures 100% compatibility with terminal screen readers (Level AA equivalent).
- **Semantics via Text:** Using keywords like `Success:`, `Error:`, and `Alert:` instead of relying solely on color.

### Testing Strategy
- **Cross-Shell Validation:** Testing layout consistency across Windows CMD, PowerShell, macOS Terminal, and Linux Bash.
