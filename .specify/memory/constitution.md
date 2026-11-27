<!--
Sync Impact Report
Version change: 1.0.0 -> 2.0.0
Modified principles:
- II. Modular Design: include ttk in the interface boundary
- IV. Automated Testing -> IV. Dashboard User Experience
- V. Minimal Dependencies: include ttk in the required stack
Added sections: none
Removed sections: mandatory automated-testing principle and test-suite requirements
Follow-up TODOs: none
Remove this report before committing the constitution.
-->

# Personal Expense Tracker Constitution

## Core Principles

### I. Beginner-Friendly Python

The application MUST be written in Python. Code MUST use descriptive names, small
functions, and straightforward control flow. Modules and public functions MUST have
concise documentation where their purpose or use is not evident. Prefer standard
library features and simple solutions over unnecessary abstractions so beginners can
understand and maintain the project.

### II. Modular Design

The Tkinter and ttk interface, expense-related logic, and JSON persistence MUST have
distinct responsibilities. Business logic and storage operations MUST be callable
independently of the interface so they can be understood without launching a GUI.

### III. Safe Input and Error Handling

All user input MUST be validated before it is used or saved. Invalid input MUST
produce a clear, actionable message without changing stored data. Expected errors,
including file access failures and malformed JSON, MUST be handled explicitly and
reported; they MUST NOT be silently ignored or presented as successful operations.
Existing data MUST NOT be overwritten merely because it could not be read.

### IV. Dashboard User Experience

The desktop interface MUST use a dashboard-style layout with sidebar navigation and
summary cards. Navigation MUST clearly identify available views, and summary cards
MUST present relevant expense information. The interface MUST use consistent
spacing, typography, and colors, with readable labels and clear visual hierarchy.
Controls, empty states, and error messages MUST be understandable to beginners.

### V. Minimal Dependencies

The Python standard library MUST be preferred. An external dependency MAY be added
only when its need and alternatives are documented and it is approved in review.
Dependencies MUST NOT introduce an external database or replace the required
Python, Tkinter, ttk, and JSON stack.

## Project Constraints

- The application MUST provide its desktop interface with Tkinter and ttk.
- Persistent application data MUST be stored in JSON files.
- SQL, SQLite, and external databases MUST NOT be used.
- Data handling MUST preserve existing records on validation and read failures.
- Setup and usage instructions MUST document the Python requirements, how to start
  the application, and where persistent data is stored.

## Development Workflow

- Changes MUST keep interface, business logic, and persistence responsibilities
  separate and follow the coding standards in the Core Principles.
- Contributors MUST verify affected behavior and report any verification they
  could not complete. Automated tests and a test suite MAY be used but are not
  required.
- Reviews MUST check input validation, error reporting, data preservation, dashboard
  and navigation requirements, dependency justification, and the technology stack.
- Documentation MUST be updated when setup, usage, or storage behavior changes.

## Governance

This constitution governs project development and takes precedence over conflicting
project guidance. Proposed amendments MUST describe their rationale and impact,
receive project maintainer approval, update the version and amendment date, and
identify any required migration work. Changes MUST be reviewed for compliance;
exceptions require an approved amendment rather than an undocumented workaround.

Constitution versions use semantic versioning: MAJOR for incompatible principle
removals or redefinitions, MINOR for new principles or materially expanded
guidance, and PATCH for clarifications and other non-semantic corrections.

**Version**: 2.0.0 | **Ratified**: 2026-11-27 | **Last Amended**: 2026-11-27
