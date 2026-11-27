
# Personal Expense Tracker
## A Python Project Using Spec-Driven Development

---

# 1. Project Overview

Personal Expense Tracker is a simple desktop application developed using Python.

The application helps users manage their daily expenses, track spending, and calculate total expenses.

### Main Features

- Add new expenses.
- View all expenses.
- Delete expenses.
- Categorize expenses.
- Calculate total expenses.
- Store expense records in JSON.
- Load saved expenses when the application starts.

---

# 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Desktop graphical interface |
| JSON | Local data storage |
| Git | Version control |
| VS Code | Code editor |
| GitHub Copilot | AI coding assistant |
| GitHub Spec Kit | Spec-Driven Development |

---

# 3. Project Structure

```text
expense-tracker/
│
├── .specify/
│   └── Spec Kit templates and scripts
│
├── specs/
│   └── Feature specifications and plans
│
├── main.py
├── expense_tracker/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── expense_manager.py
│   └── storage.py
│
├── data/
│   └── expenses.json
│
└── README.md
```

---

# 4. What Is Spec-Driven Development?

Spec-Driven Development is a software development approach where specifications guide the implementation.

Instead of directly writing code, we first define what the application should do.

We then create a technical plan, break it into tasks, implement the application, and validate the results.

## SDD Workflow

1. Initialize the project.
2. Create the Constitution.
3. Specify requirements.
4. Clarify requirements.
5. Create the implementation plan.
6. Generate development tasks.
7. Analyze consistency.
8. Implement the application.
9. Test and validate the application.

---

# 5. Installation and Setup

## Step 1: Install uv

Open PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify:

```powershell
uv --version
```

## Step 2: Install GitHub Spec Kit

```powershell
uv tool install specify-cli
```

Verify:

```powershell
specify version
```

---

# 6. Initialize the Project

Run:

```powershell
specify init expense-tracker --integration copilot
```

Navigate into the project:

```powershell
cd expense-tracker
```

Open VS Code:

```powershell
code .
```

### Purpose

This initializes the project with the Spec Kit templates, scripts, and selected AI agent integration.

---

# 7. Constitution

## Command

```text
/speckit.constitution
```

## Purpose

The Constitution defines the development principles and rules that must be followed throughout the project.

## Copilot Prompt

```text
Create the constitution for a beginner-friendly
Personal Expense Tracker application.

Project principles:

1. Use Python as the programming language.
2. Use Tkinter for the desktop interface.
3. Use JSON files for persistent data storage.
4. Do not use SQL, SQLite or external databases.
5. Follow modular programming principles.
6. Keep the code readable and maintainable.
7. Include error handling and automated testing.
8. Validate user inputs.
9. Keep dependencies minimal.

Define development principles, coding standards,
testing requirements and project constraints.
```

## Expected Result

A project constitution containing:

- Development principles.
- Coding standards.
- Technology restrictions.
- Testing requirements.
- Maintainability guidelines.

---

# 8. Specify

## Command

```text
/speckit.specify
```

## Purpose

The Specify stage defines what the application should do.

It describes application functionality without deciding the detailed implementation.

## Copilot Prompt

```text
Create a specification for a Personal Expense Tracker.

Application features:

1. Add a new expense.
2. View all recorded expenses.
3. Delete an expense.
4. Calculate total expenses.
5. Categorize expenses.
6. Display expense date.

Each expense must contain:

- Unique ID
- Expense name
- Amount
- Category
- Date

Functional requirements:

- Users can add expenses.
- Users can view expenses.
- Users can delete expenses.
- Users can see total expenses.
- Expenses must persist after application restart.

Include:

- User stories
- Functional requirements
- Non-functional requirements
- Acceptance criteria
- Input validation rules

Follow the project constitution.

Do not write implementation code at this stage.
```

## Expected Result

A detailed feature specification, generally stored in a feature-specific folder under `specs/`.

The specification should describe all required application behaviour.

---

# 9. Clarify

## Command

```text
/speckit.clarify
```

## Purpose

Clarification identifies missing information and ambiguous requirements.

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

## Expected Result

An improved specification with clarified requirements.

Answer the questions before proceeding.

---

# 10. Plan

## Command

```text
/speckit.plan
```

## Purpose

The Plan stage decides how the approved requirements will be implemented.

## Copilot Prompt

```text
Create the implementation plan for the Expense Tracker.

Technical constraints:

- Python
- Tkinter
- JSON file storage
- Python standard library wherever possible

Architecture:

- Separate UI from business logic.
- Create a dedicated JSON storage module.
- Create an expense management module.
- Include automated tests.
- Handle missing or corrupted JSON files.

Do not use SQLite or another database.

Follow the approved specification and constitution.
```

## Expected Result

A technical implementation plan describing:

- Application architecture.
- Modules and responsibilities.
- Data structures.
- Storage design.
- Testing approach.
- Implementation decisions.

---

# 11. Tasks

## Command

```text
/speckit.tasks
```

## Purpose

Tasks breaks the technical plan into small development activities.

## Copilot Prompt

```text
Break the approved implementation plan into
small, ordered and testable development tasks.

Include tasks for:

1. Project structure.
2. JSON storage.
3. Expense management logic.
4. Tkinter user interface.
5. Input validation.
6. Error handling.
7. Unit testing.
8. Integration testing.
9. README documentation.
10. SDD workflow documentation.

Make tasks independently verifiable.

Identify dependencies between tasks.
```

## Expected Result

A tasks.md file containing an ordered checklist of development activities.

---

# 12. Analyze

## Command

```text
/speckit.analyze
```

## Purpose

Analyze checks the consistency of the specification, implementation plan, and development tasks.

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
- Testing gaps.
- Violations of project principles.

Do not implement code.

Provide a report and suggest corrections.
```

## Expected Result

A consistency analysis report.

Resolve important issues before implementation.

---

# 13. Implement

## Command

```text
/speckit.implement
```

## Purpose

This stage performs the actual implementation of the approved development tasks.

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
- Use Tkinter for the interface.
- Use JSON for data persistence.
- Do not use SQLite or any other database.
- Use modular and readable code.
- Include input validation.
- Include error handling.
- Write automated tests.

Documentation requirements:

- Create README.md.
- Document the complete SDD workflow.
- Include the exact commands and prompts used.
- Explain installation and execution.
- Document JSON storage.
- Document testing procedures.

Run relevant tests.

Report completed tasks and failures.

Do not silently skip incomplete tasks.
```

## Expected Result

The actual Python application, JSON storage implementation, automated tests, and project documentation.

---

# 14. Running the Application

Open the project terminal.

Run:

```powershell
python main.py
```

---