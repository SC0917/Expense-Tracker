# Personal Expense Tracker — Spec Kit Workflow Guide

A stage-by-stage Spec-Driven Development (SDD) prompt guide for building a beginner-friendly **Personal Expense Tracker** in **Python** using **Tkinter / ttk** and **JSON** file storage (with no SQL/database and no automated test suite).

## Workflow Rules

- **Run one stage at a time:** Paste a single prompt into Copilot Chat and review the generated artifact before moving to the next step.
- **Keep prompts focused:** Lock in core constraints early so later prompts stay concise instead of repeating the same rules.
- **Match your slash command syntax:** Use whichever command format your workspace registers (for example `/speckit.specify` or `/speckit-specify`).
- **Hold off on code until implementation:** Keep early stages focused on rules, specs, architecture, tasks, and consistency checks before generating application code.

---

## Stage-by-Stage Copilot Prompts

### 1. Constitution
Defines project-wide principles, coding standards, UI guidelines, and technology restrictions.

```text
/speckit.constitution Create a beginner-friendly constitution for a Python Personal Expense Tracker using Tkinter and ttk for a modern desktop GUI, and JSON files for storage. No SQL/databases, no automated tests, and minimal dependencies. Keep code modular, readable, well-named, with input validation and error handling.
```

### 2. Specify (No Code Yet)
Defines application features, required expense fields (`id`, `name`, `amount`, `category`, `date`), and dashboard UI components without writing code.

```text
/speckit.specify Specify a modern desktop Personal Expense Tracker (Tkinter/ttk + JSON, no database, no automated tests). Support adding, viewing, and deleting expenses, showing dates, and displaying total spending on a dashboard with sidebar navigation, summary cards, an entry form, and an expense history table. Each expense has unique ID, name, amount, category, and date. Do not write code yet.
```

### 3. Clarify & Plan
Review the generated `spec.md`, run `/speckit.clarify` if any requirements or edge cases are unclear, and then run `/speckit.plan`:

```text
/speckit.plan Plan a modular Tkinter/ttk desktop app with JSON persistence and no database or automated tests. Separate UI from logic using dedicated JSON storage, expense management, and dashboard modules with main.py as the entry point, handling missing or corrupted JSON files gracefully.
```

### 4. Tasks, Analyze & Implement
Break `plan.md` into ordered development tasks, verify consistency across all artifacts, and generate the application and documentation:

```text
/speckit.tasks Break plan.md into ordered tasks covering project structure, JSON storage, expense manager, Tkinter dashboard (sidebar, summary cards, form, history table), validation, error handling, README.md, and PROMPT.md. No tests folder or automated test tasks.
```

After `/speckit.tasks` completes:
1. Run `/speckit.analyze` and resolve any inconsistencies across your artifacts.
2. Run `/speckit.implement` to generate the application code and final documentation.