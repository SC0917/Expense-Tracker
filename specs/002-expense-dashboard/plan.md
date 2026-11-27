# Implementation Plan: Personal Expense Tracker Dashboard

**Branch**: None; active feature identifier `002-expense-dashboard` | **Date**: 2026-11-27 | **Spec**: [spec.md](spec.md)

**Input**: [Modern Expense Dashboard specification](spec.md) and
[project constitution](../../.specify/memory/constitution.md).

## Summary

Modernize the existing desktop tracker with a dashboard, sidebar, total-spending
and expense-count cards, an entry form, and a history table. Reuse the current
expense and JSON storage behavior, preserving existing records and IDs. Keep the
interface, expense management, and storage in separate modules. This document is a
plan only; no application code or data is changed by planning.

## Technical Context

**Language/Version**: Python 3.10 or later.

**Primary Dependencies**: Tkinter and ttk from the Python standard library; no
third-party dependency is planned.

**Storage**: Existing local `data/expenses.json` file; no SQL, SQLite, or external
database.

**Verification**: Manual desktop and data-preservation checks described below. No
automated test suite or new tests folder is planned.

**Target Platform**: Windows desktop with Python and Tkinter available.

**Project Type**: Local, single-user desktop application.

**Performance Goals**: Meet the specification's ten-record accuracy and first-time
user completion targets; no separate throughput requirement is specified.

**Constraints**: Offline, one currency, exact totals, existing-data compatibility,
minimal dependencies, and no application password or encryption. User-visible
text must meet the specified 4.5:1 contrast ratio.

**Scale/Scope**: One local collection; no synchronization, editing, filtering,
category management, or additional analytics beyond the approved specification.

## Constitution Check

*GATE: Checked before research and after the design below.*

| Principle or constraint | Before design | After design |
|---|---|---|
| Python, Tkinter, ttk, JSON; no database | Pass | Pass |
| Beginner-friendly, modular code and minimal dependencies | Pass | Pass: separate UI, manager, and storage modules; standard library |
| Dashboard, sidebar, summary cards, readable styling | Pass | Pass: three views and two cards with consistent visual rules |
| Input validation, explicit errors, and data preservation | Pass | Pass: reuse validated loading and safe replacement; preserve saved records |
| Verification without a mandatory automated suite | Pass | Pass: manual checks; no new suite or tests folder |

No constitution exceptions are proposed.

## Project Structure

### Documentation (this feature)

```text
specs/002-expense-dashboard/
├── spec.md
├── plan.md
└── tasks.md              # Created later by /speckit-tasks
```

### Source Code (repository root)

```text
main.py                   # Application entry point
src/
├── __init__.py
├── dashboard.py          # Tkinter/ttk dashboard and views
├── expense_manager.py    # Expense model, validation, totals, operations
└── storage.py            # JSON load and safe save
data/
└── expenses.json         # Existing user data; preserve in place
README.md
```

**Structure Decision**: The current project has `src/ui.py`, `src/expenses.py`,
`src/storage.py`, and `main.py`. During implementation, move or rename the first
two modules to `src/dashboard.py` and `src/expense_manager.py`, update dependent
imports, and reuse the existing storage module and entry point. Do not retain
duplicate implementations. Keep the existing JSON location and format unchanged.

The project also currently has a `tests/` folder. The user confirmed that its
removal should be planned for implementation. Inspect its exact contents before
removing that folder; do not delete user data or unrelated files. No tests are
created or removed during this planning step.

## Phase 0: Design Decisions

### Dashboard and navigation

- **Decision**: Use a persistent sidebar with Dashboard, Add Expense, and Expense
  History destinations; identify the active destination. Show total spending and
  expense count as two separate dashboard cards.
- **Rationale**: This meets the approved dashboard and navigation requirements with
  only the two approved summaries.
- **Alternatives considered**: A single unstructured form does not provide the
  requested dashboard; extra analytics are outside scope.

### Visual design

- **Decision**: Define a small consistent ttk styling palette and typography scale,
  with distinct sidebar, content surface, cards, and controls. Use explicit labels,
  spacing, alignment, visible keyboard focus, and verify text/background contrast
  of at least 4.5:1 in every view and state.
- **Rationale**: A consistent theme is understandable and readable without an
  external UI framework.
- **Alternatives considered**: Third-party theming increases dependencies; relying
  solely on platform defaults may not provide the requested consistent dashboard.

### Existing data and arithmetic

- **Decision**: Retain the current JSON array format, UUIDs, normalized amount
  strings, date representation, and exact integer-minor-unit total calculation.
  Derive the expense count from the loaded collection.
- **Rationale**: The existing tracker already provides these behaviors and the
  specification requires existing records to survive the redesign.
- **Alternatives considered**: A new storage format would require migration and
  increase data-loss risk; floating-point totals can introduce rounding errors.

### Safe persistence

- **Decision**: Reuse validation of loaded records and duplicate IDs, explicit
  read/write errors, and same-directory temporary-file replacement. Treat a
  missing file at startup as an empty collection; block writes after unreadable
  or invalid data. Save a candidate collection before publishing UI changes.
- **Rationale**: This preserves records on invalid input, read errors, and ordinary
  failed writes.
- **Alternatives considered**: Resetting corrupt data or writing directly over the
  existing file risks loss of records.

### Verification and existing tests

- **Decision**: Use the manual acceptance checks below and report any unperformed
  checks. The user requested no automated suite or tests folder and confirmed
  removal of the existing folder during implementation.
- **Rationale**: The constitution permits verification without a mandatory test
  suite, and the explicit project request governs the future file layout.
- **Alternatives considered**: Creating or retaining an automated suite would
  conflict with the user's selected project structure.

## Phase 1: Design

### Module responsibilities

- **`main.py`**: Initialize the application and existing data path, report startup
  storage errors without overwriting data, and launch the dashboard.
- **`src/dashboard.py`**: Own ttk styles, navigation, summary cards, entry form,
  history table, confirmation dialogs, and actionable error messages. Refresh the
  relevant views only after a successful operation.
- **`src/expense_manager.py`**: Own expense records, validation, ID generation,
  exact totals, listing, add, and delete. Keep it independent of the GUI.
- **`src/storage.py`**: Read and safely replace the existing JSON document and
  report file or parsing failures without resetting existing data.

### Data model and compatibility

Each expense has the following fields:

| Field | Representation | Rule |
|---|---|---|
| `id` | UUID string | Application-generated, unique and stable across restart |
| `name` | String | Required; trim surrounding whitespace |
| `amount` | Decimal string | Positive and finite, at most two fractional digits |
| `category` | String | Required suggested or custom category; trim whitespace |
| `date` | String | Valid calendar date in `YYYY-MM-DD` form |

Keep the existing JSON array of records and `data/expenses.json` path. Preserve
record IDs and values when opening the current file; do not reset or migrate it
merely to support the new layout. Total spending and count are derived, not stored
as separate records.

### Desktop interaction contract

1. **Dashboard**: Show spending total and expense count; show `0.00` and `0` for
   an empty collection. Refresh both after successful add or delete operations.
2. **Add Expense**: Provide labeled name, amount, category, and date inputs. Offer
   Food, Transport, Housing, Utilities, Entertainment, and Other, and allow custom
   categories. Validate before saving and identify invalid fields.
3. **Expense History**: Show all records with ID, name, amount, category, and date;
   show an explicit empty state. Select a record before requesting deletion.
4. **Delete**: Request confirmation. Cancel changes nothing; confirm removes only
   the selected record after a successful save. Report missing selections, missing
   records, and save failures without removing other records.
5. **Errors**: Present a clear problem and next action. Do not display a corrupt or
   unreadable collection as empty or allow it to be overwritten.

### Implementation sequence

1. Inspect the current modules and existing `tests/` contents. Preserve the existing
   data file; perform no deletion during planning.
2. Rename or move the existing expense module to `src/expense_manager.py` and update
   imports while preserving validation, IDs, totals, and storage behavior.
3. Replace the existing UI module with `src/dashboard.py`, then build the sidebar,
   dashboard cards, form, history table, and confirmation flow.
4. Update `main.py` and all remaining application imports to use the planned modules;
   keep `src/storage.py` and the existing data location.
5. Remove the inspected `tests/` folder during implementation as the user confirmed;
   do not create a replacement suite or folder.
6. Update `README.md` to reflect the actual project structure, setup, launch,
   dashboard use, JSON storage, and the requested Spec Kit workflow and prompts.
7. Perform the manual verification below; report outcomes and any checks that
   could not be completed.

### Manual verification guide

Use a disposable copy of the application and a separate data file, or back up the
existing data before any manual changes. Never overwrite real records to simulate
an error. With Python and Tkinter installed, run `python main.py` from the project
root.

1. Confirm all three sidebar destinations, active-state indication, readable
   controls, consistent styling, visible keyboard focus, and 4.5:1 text contrast.
2. With no expenses, confirm a 0.00 total, count 0, and a clear empty history.
3. Add expenses of 12.50 and 7.25 using a suggested and a custom category; verify
   all fields in history, total 19.75, and count 2.
4. Restart and confirm the same IDs and values; also open a copy of existing tracker
   data and confirm its records remain accessible.
5. Try blank fields, invalid dates, zero, negative, non-numeric, non-finite, and
   over-precision amounts. Confirm actionable messages and unchanged saved data.
6. Cancel a deletion, then confirm it. Check that only the selected entry is
   removed, cards update, and the result persists after restart.
7. In a disposable copy, use malformed data and simulate an unwritable destination;
   confirm an actionable error, no success indication, and no overwritten prior data.
8. When five first-time users are available, record whether at least four complete
   add, find, and delete without help within three minutes and rate appearance and
   readability satisfactory or better. Report if this review cannot be performed.

## Complexity Tracking

No constitution exceptions require tracking.
