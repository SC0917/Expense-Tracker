
# GitHub Copilot Prompts – Personal Expense Tracker

This document contains the commands and prompts used to develop the Personal Expense Tracker using GitHub Spec Kit and Spec-Driven Development.

All prompts should be executed in GitHub Copilot Chat from the project directory.

---

# 1. Project Initialization

## Command

```powershell
specify init expense-tracker --integration copilot
```

## Purpose

Initializes a new Spec Kit project with the GitHub Copilot integration.

## Navigate to the project

```powershell
cd expense-tracker
code .
```

---

# 2. Constitution

## Command

```text
/speckit.constitution
```

## Purpose

Defines the project-wide development principles, coding standards, and technology restrictions.

## Copilot Prompt

```text
Create the constitution for a beginner-friendly
Personal Expense Tracker application.

Project principles:

1. Use Python as the programming language.
2. Use Tkinter and ttk for the desktop interface.
3. Use JSON files for persistent data storage.
4. Do not use SQL, SQLite or external databases.
5. Create a modern, clean and attractive user interface.
6. Follow modular programming principles.
7. Keep the code readable and maintainable.
8. Include input validation and error handling.
9. Keep dependencies minimal.
10. Follow consistent naming conventions.
11. Keep the application beginner-friendly.
12. Do not require an automated testing suite.

Define development principles, coding standards,
UI guidelines and project technology restrictions.
```

## Expected Output

A project constitution, typically stored at:

```text
.specify/memory/constitution.md
```

---

# 3. Specify

## Command

```text
/speckit.specify
```

## Purpose

Defines what the application should do.

## Copilot Prompt

```text
Create a specification for a modern Personal Expense Tracker.

Application features:

1. Add new expenses.
2. View all expenses.
3. Delete expenses.
4. Calculate total expenses.
5. Categorize expenses.
6. Display expense dates.
7. Show total spending on the dashboard.

Each expense must contain:

- Unique ID
- Expense name
- Amount
- Category
- Date

UI requirements:

- Modern desktop dashboard.
- Sidebar navigation.
- Summary cards.
- Expense entry form.
- Expense history table.
- Attractive colors and typography.
- Consistent spacing and alignment.
- User-friendly buttons and input fields.

Functional requirements:

- Users can add expenses.
- Users can view expenses.
- Users can delete expenses.
- Users can view total expenses.
- Data persists after restarting the application.

Technology:

- Python
- Tkinter
- ttk
- JSON

Do not use databases.

Do not include automated testing requirements.

Follow the project constitution.

Do not generate implementation code at this stage.
```

## Expected Output

A feature specification, typically:

```text
specs/001-expense-tracker/spec.md
```

---

# 4. Clarify

## Command

```text
/speckit.clarify
```

## Purpose

Identifies missing information, ambiguous requirements, and unclear application behaviour.

## Copilot Prompt

```text
Review the current Expense Tracker specification.

Identify:

1. Missing requirements.
2. Ambiguous requirements.
3. Unclear user interactions.
4. Missing validation rules.
5. Potential error scenarios.
6. Missing acceptance criteria.

Ask focused clarification questions.

Do not implement code.

Ensure the final specification is clear,
complete and consistent with the constitution.
```

## Expected Output

An improved feature specification.

The existing spec.md is generally updated with clarified requirements.

---

# 5. Plan

## Command

```text
/speckit.plan
```

## Purpose

Defines the technical approach and architecture used to implement the application.

## Copilot Prompt

```text
Create the implementation plan for the Expense Tracker.

Technical constraints:

- Python
- Tkinter
- ttk
- JSON file storage
- Python standard library wherever possible

Architecture:

- Separate UI from business logic.
- Create a dedicated JSON storage module.
- Create an expense management module.
- Create a dashboard module.
- Use main.py as the application entry point.
- Handle missing or corrupted JSON files.

UI requirements:

- Modern dashboard.
- Sidebar navigation.
- Summary cards.
- Expense entry form.
- Expense history table.

Do not use SQLite or another database.

Do not introduce automated testing requirements.

Follow the approved specification and constitution.
```

## Expected Output

A technical implementation plan, typically:

```text
specs/001-expense-tracker/plan.md
```

Additional design artifacts may include:

- research.md
- data-model.md
- quickstart.md

The exact files depend on the installed Spec Kit templates.

---

# 6. Tasks

## Command

```text
/speckit.tasks
```

## Purpose

Breaks the implementation plan into smaller development activities.

## Copilot Prompt

```text
Break the approved implementation plan into
small and ordered development tasks.

Include tasks for:

1. Project structure.
2. JSON storage module.
3. Expense management module.
4. Modern Tkinter dashboard.
5. Sidebar navigation.
6. Dashboard summary cards.
7. Expense entry form.
8. Expense history table.
9. Input validation.
10. Error handling.
11. README documentation.
12. PROMPT.md documentation.

Do not create automated testing tasks or a tests folder.

Keep tasks manageable and independently understandable.
Identify dependencies between tasks.
```

## Expected Output

```text
specs/001-expense-tracker/tasks.md
```

This file contains the development checklist.

---

# 7. Analyze

## Command

```text
/speckit.analyze
```

## Purpose

Checks consistency between the constitution, specification, implementation plan, and development tasks.

## Copilot Prompt

```text
Analyze the current project artifacts.

Check consistency between:

1. Constitution.
2. Feature specification.
3. Implementation plan.
4. Development tasks.

Identify:

- Missing requirements.
- Contradictory decisions.
- Uncovered features.
- Missing implementation tasks.
- Violations of project principles.
- Unapproved technologies.

Do not implement code.

Provide a report and suggest corrections.
```

## Expected Output

A consistency analysis report.

Resolve important issues before proceeding.

---

# 8. Implement

## Command

```text
/speckit.implement
```

## Purpose

Implements the approved development tasks and generates the actual application code.

## Copilot Prompt

```text
Implement all approved development tasks.

Follow:

- Project constitution.
- Approved specification.
- Technical implementation plan.
- Development tasks.

Technical requirements:

- Use Python.
- Use Tkinter and ttk for the interface.
- Use JSON for data persistence.
- Do not use SQLite or any other database.
- Create a modern dashboard interface.
- Add sidebar navigation.
- Add expense summary cards.
- Add an expense entry form.
- Add an expense history table.
- Use modular and readable code.
- Include input validation.
- Include error handling.

Documentation requirements:

- Create README.md.
- Create PROMPT.md.
- Document the SDD workflow.
- Document installation and execution.
- Document project structure.
- Document JSON storage.
- Include all commands and Copilot prompts in PROMPT.md.

Do not create automated testing suites or a tests folder.

Do not add unapproved features.

Follow the constitution, specification and approved plan.

Report completed and incomplete tasks.
```

## Expected Output

The actual Python application and documentation.

Expected application files:

```text
main.py

expense_tracker/
    __init__.py
    dashboard.py
    expense_manager.py
    storage.py

data/
    expenses.json

README.md
PROMPT.md
```

---

# 9. Running the Application

After implementation:

```powershell
python main.py
```

The Expense Tracker desktop application should launch.

---

# 10. Complete SDD Command Reference

| Stage | Command | Purpose |
|---|---|---|
| Initialize | specify init | Create project |
| Constitution | /speckit.constitution | Define project rules |
| Specify | /speckit.specify | Define requirements |
| Clarify | /speckit.clarify | Resolve ambiguity |
| Plan | /speckit.plan | Define architecture |
| Tasks | /speckit.tasks | Create development tasks |
| Analyze | /speckit.analyze | Check consistency |
| Implement | /speckit.implement | Generate application |

---

# 11. Important Development Rules

1. Always follow the approved constitution.
2. Review the specification before planning.
3. Run the plan before generating tasks.
4. Review tasks before implementation.
5. Do not introduce unapproved technologies.
6. Use JSON instead of databases.
7. Keep the UI and business logic separate.
8. Update README.md when the implementation changes.
9. Keep PROMPT.md synchronized with the actual prompts used.
10. Manually verify application functionality before considering the project complete.
