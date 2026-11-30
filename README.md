
# Personal Expense Tracker

A simple desktop-based Personal Expense Tracker built using Python, Tkinter, and JSON, following the Spec-Driven Development (SDD) approach with GitHub Spec Kit.

## 1. Project Overview

The Personal Expense Tracker is a desktop application that helps users record, manage, and track their daily expenses.

Users can add expenses, view expense history, organize expenses by category, delete records, and calculate their total spending.

The application uses JSON files for local data storage, so no database server or external database is required.

This project is developed using Spec-Driven Development, where requirements and technical plans guide the implementation process.

## 2. Project Objectives

- Build a simple and user-friendly expense management application.
- Practise Spec-Driven Development using GitHub Spec Kit.
- Develop the application entirely using Python.
- Create a modern desktop interface using Tkinter.
- Store and manage data using JSON.
- Maintain modular and readable code.
- Document the complete development process.

## 3. Features

### Expense Management
- Add new expenses.
- View all recorded expenses.
- Delete existing expenses.
- Categorize expenses.
- Record expense dates.

### Dashboard
- Display total expenses.
- Show expense summaries.
- Display expense history.
- Provide an organized overview of spending.

### Data Management
- Store expenses in JSON format.
- Load saved expenses when the application starts.
- Update JSON records when expenses are added or deleted.
- Handle missing or invalid data files gracefully.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Desktop graphical interface |
| ttk | UI styling and widgets |
| JSON | Local data storage |
| Git | Version control |
| VS Code | Code editor |
| GitHub Copilot | AI coding assistant |
| GitHub Spec Kit | Spec-Driven Development |

## 5. Project Structure

```text
expense-tracker/
│
├── .specify/
│   ├── memory/
│   ├── scripts/
│   └── templates/
│
├── specs/
│   └── 001-expense-tracker/
│       ├── spec.md
│       ├── plan.md
│       ├── research.md
│       ├── data-model.md
│       ├── quickstart.md
│       └── tasks.md
│
├── expense_tracker/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── expense_manager.py
│   └── storage.py
│
├── data/
│   └── expenses.json
│
├── main.py
├── README.md
└── PROMPT.md
```

### Important Files

| File | Description |
|---|---|
| main.py | Application entry point |
| dashboard.py | Handles the desktop interface |
| expense_manager.py | Manages expense operations |
| storage.py | Handles JSON data storage |
| expenses.json | Stores expense records |
| README.md | Project documentation |
| PROMPT.md | SDD commands and Copilot prompts |

## 7. SDD Workflow

The project follows these stages:

### 1. Project Initialization

Initialize the project using GitHub Spec Kit.

### 2. Constitution

Define project-wide principles, coding standards, technology restrictions, and development guidelines.

### 3. Specify

Define application requirements, user stories, features, and acceptance criteria.

### 4. Clarify

Identify missing or ambiguous requirements and improve the specification.

### 5. Plan

Create the technical implementation plan, architecture, data model, and development approach.

### 6. Tasks

Break the approved implementation plan into smaller development activities.

### 7. Analyze

Check consistency between the constitution, specification, plan, and tasks.

### 8. Implement

Use GitHub Copilot to implement the approved development tasks.

### 9. Run and Verify

Launch the application and manually verify its main functionality.

## 8. Installation and Setup

### Prerequisites

Install the following software:

- Python 3.11 or later
- Git
- Visual Studio Code
- GitHub Copilot extension
- GitHub Spec Kit

### Step 1: Install Python

Download Python:

https://www.python.org/downloads/

On Windows, enable the Add Python to PATH option during installation.

Verify:

```powershell
python --version
```

### Step 2: Install Git

Download:

https://git-scm.com/downloads

Verify:

```powershell
git --version
```

### Step 3: Install VS Code

Download:

https://code.visualstudio.com/

Install the Microsoft Python extension and GitHub Copilot extension.

Sign in to GitHub Copilot.

### Step 4: Install uv

Open PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify:

```powershell
uv --version
```

### Step 5: Install GitHub Spec Kit

```powershell
uv tool install specify-cli
```

Verify:

```powershell
specify version
```

## 9. Project Initialization

Create the project:

```powershell
specify init expense-tracker --integration copilot
```

Navigate to the project:

```powershell
cd expense-tracker
```

Open in VS Code:

```powershell
code .
```

Follow any additional setup instructions displayed by Spec Kit.

## 10. SDD Commands

The following commands are used during development.

| Command | Purpose |
|---|---|
| `specify init` | Initializes the project |
| `/speckit.constitution` | Defines project principles |
| `/speckit.specify` | Defines application requirements |
| `/speckit.clarify` | Clarifies requirements |
| `/speckit.plan` | Creates implementation plan |
| `/speckit.tasks` | Generates development tasks |
| `/speckit.analyze` | Analyzes project consistency |
| `/speckit.implement` | Implements the application |


## 11. Running the Application

After implementation, open the project terminal.

Run:

```powershell
python main.py
```

The Personal Expense Tracker desktop application should open.

## 12. JSON Data Storage

The application uses JSON to store expense information locally.

Example:

```json
[
    {
        "id": 1,
        "name": "Lunch",
        "amount": 150,
        "category": "Food",
        "date": "2026-11-27"
    },
    {
        "id": 2,
        "name": "Bus",
        "amount": 50,
        "category": "Travel",
        "date": "2026-11-27"
    }
]
```

### How Storage Works

1. The application reads existing expenses from the JSON file.
2. New expenses are added to the expense collection.
3. Updated records are saved to the JSON file.
4. Deleted expenses are removed from the stored records.
5. Saved expenses are loaded again when the application restarts.

## 13. User Interface

The application aims to provide a modern and user-friendly desktop experience.

The planned interface includes:

- Dashboard overview.
- Sidebar navigation.
- Expense summary cards.
- Expense entry form.
- Expense history table.
- Category and date information.

In Expense History, type in **Search by name** to filter the table as you
type. Matching ignores letter case; clear the search to show all expenses.
Searching does not change saved expenses or dashboard totals.

The actual interface should reflect the implemented features.

## 14. Error Handling

The application should handle common situations such as:

- Empty expense names.
- Invalid expense amounts.
- Missing JSON files.
- Invalid JSON content.
- Missing or incomplete expense information.
- Attempts to delete without selecting an expense.
