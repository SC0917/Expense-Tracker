---
description: "Development tasks for the Personal Expense Tracker"
---

# Tasks: Personal Expense Tracker

**Input**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md),
[data-model.md](data-model.md), [desktop and storage contract](contracts/desktop-and-storage.md),
and [quickstart.md](quickstart.md).

**Tests**: Automated unit and integration tests are required by the specification
and constitution. Write the specified tests before their implementations and verify
they fail for the intended missing behavior.

**Organization**: Tasks are grouped by user story. Paths are relative to the project root.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: May run alongside other marked tasks in the same group after their stated
  prerequisites are complete; tasks do not edit the same files.
- **[US1]**, **[US2]**, **[US3]**: Corresponding user stories in the specification.
- Parenthesized task IDs identify direct prerequisites; phase gates also apply.

## Path Conventions

- Application modules: `expense_tracker/` and `main.py`.
- Automated tests: `tests/`; documentation: `README.md`.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Establish a minimal standard-library Python project layout.

- [X] T001 [P] Create the `expense_tracker/__init__.py` package and `expense_tracker/` directory; verify the package can be imported.
- [X] T002 [P] Create `tests/__init__.py` and `tests/` for standard-library test discovery; verify discovery can start without third-party packages.

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish shared validation, validated loading, and safe JSON storage.
Complete setup before this phase; complete this phase before the story phases.

### Tests for foundational behavior

- [X] T003 [P] Add headless unit tests in `tests/test_expenses.py` for expense field validation, trimming, invalid dates and amounts, exact monetary representation, and generated ID uniqueness (after T001, T002).
- [X] T004 [P] Add tests in `tests/test_storage.py` using temporary paths for missing files, valid round trips, malformed JSON, invalid shapes or records, duplicate IDs, read errors, and simulated write or replace failures that preserve existing bytes (after T001, T002).

### Implementation

- [X] T005 [P] Implement the expense representation, generation and validation helpers in `expense_tracker/expenses.py` using [data-model.md](data-model.md) for each of `Expense.id`, `Expense.name`, `Expense.amount`, `Expense.category`, and `Expense.date`; verify the focused T003 tests (after T003).
- [X] T006 [P] Implement JSON loading and same-directory temporary-file writing with flush, close, and replacement in `expense_tracker/storage.py`; distinguish a missing startup file from read errors and preserve the original on failed saves, verified by the applicable T004 tests (after T004).
- [X] T007 Implement collection loading and full record/duplicate-ID validation in `expense_tracker/expenses.py`, preventing mutations after invalid or unreadable data and propagating explicit errors; verify the remaining T004 cases without opening a GUI (after T005, T006).

**Checkpoint**: Validation and safe storage are testable without Tkinter.

## Phase 3: User Story 1 - Record an Expense (Priority: P1)

**Goal**: Add valid categorized expenses and retain them after restart.

**Independent Test**: Add a valid expense using a predefined or custom category,
restart the application, and verify its unchanged ID and all fields. Invalid input
and a failed save must leave prior records unchanged.

### Tests for User Story 1

- [X] T008 [P] [US1] Add unit tests in `tests/test_expenses.py` for valid additions, predefined and custom categories, duplicate non-ID values, invalid inputs, and unchanged in-memory state when a save fails (after T007).
- [X] T009 [P] [US1] Add integration tests in `tests/test_integration.py` using temporary JSON files for add/reload, ten distinct IDs, persisted fields, failed save preservation, and unreadable or corrupt startup data (after T007).

### Implementation for User Story 1

- [X] T010 [US1] Implement add and reload operations in `expense_tracker/expenses.py`, saving the candidate collection before publishing it and returning field-specific validation or storage errors; pass T008 and T009 (after T008, T009).
- [X] T011 [US1] Implement the Tkinter add form, predefined and custom category input, field-specific messages, existing/new record display, and actionable startup/save errors in `expense_tracker/ui.py`; prevent writes after a failed load (after T010).
- [X] T012 [US1] Create `main.py` to initialize the storage path `data/expenses.json`, expense manager, and Tkinter interface without starting a GUI on module import (after T011).
- [X] T013 [US1] Verify add, validation, category choices, restart persistence, and corrupt-file protection against `specs/001-track-expenses/quickstart.md`, recording any unavailable desktop checks instead of claiming success (after T012).

**Checkpoint**: US1 delivers a usable recording and persistence MVP.

## Phase 4: User Story 2 - Review Expenses and Total (Priority: P2)

**Goal**: Display every expense and an exact overall total, including the empty state.

**Independent Test**: Load a prepared collection, verify all fields and the exact sum
of `12.50` and `7.25` as `19.75`, then verify an empty collection shows `0.00`.

### Tests for User Story 2

- [X] T014 [P] [US2] Add unit tests in `tests/test_expenses.py` for exact integer-minor-unit totals, an empty collection, and totals beyond ordinary floating-point precision (after T013).
- [X] T015 [P] [US2] Add integration tests in `tests/test_integration.py` for loading a prepared collection, listing all fields, and producing the expected total and empty result (after T013).

### Implementation for User Story 2

- [X] T016 [US2] Implement read-only expense listing and exact total calculation in `expense_tracker/expenses.py` without storing a separate total; pass T014 and T015 (after T014, T015).
- [X] T017 [US2] Extend `expense_tracker/ui.py` to show all fields, an explicit empty state, and a two-decimal total refreshed after successful additions; keep read failures visibly distinct from empty data (after T016).
- [X] T018 [US2] Verify the list, exact total, empty state, and read-failure behavior using the relevant scenarios in `specs/001-track-expenses/quickstart.md` (after T017).

**Checkpoint**: US2 can be verified with a prepared collection independently of
the add interaction.

## Phase 5: User Story 3 - Delete an Expense (Priority: P3)

**Goal**: Delete only the selected expense after confirmation and persist the result.

**Independent Test**: Load two saved expenses, cancel one deletion, then confirm it;
verify only the selected entry is removed, the total changes, and the result survives
restart. Simulate a failed save and verify the original remains.

### Tests for User Story 3

- [X] T019 [P] [US3] Add unit tests in `tests/test_expenses.py` for deleting one ID, missing IDs, final-record deletion, and unchanged state on save failure (after T018).
- [X] T020 [P] [US3] Add integration tests in `tests/test_integration.py` for deletion persistence, preservation of other records, updated totals, and failed deletion saves (after T018).

### Implementation for User Story 3

- [X] T021 [US3] Implement delete-by-ID in `expense_tracker/expenses.py`, saving before publishing and reporting a missing ID or write failure; pass T019 and T020 (after T019, T020).
- [X] T022 [US3] Add selection, confirmation and cancellation, missing-selection/missing-record messages, save-error handling, and list/total refresh to `expense_tracker/ui.py` (after T021).
- [X] T023 [US3] Verify confirmation, cancellation, targeted deletion, failed save, empty-after-last-delete, and restart behavior against `specs/001-track-expenses/quickstart.md` (after T022).

**Checkpoint**: Each story's acceptance flow works with persistent data.

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Document and validate the complete application.

- [X] T024 Update `README.md` with Python and Tkinter prerequisites, launch and test commands, `data/expenses.json` location, unencrypted-data notice, and common storage error guidance (after T023).
- [ ] T025 Run `python -m unittest discover -s tests -v` and the end-to-end scenarios in `specs/001-track-expenses/quickstart.md`, including the five-user usability check when participants are available; report failures and any unperformed checks (after T024).

## Dependencies & Execution Order

### Phase Dependencies

1. Setup: T001 and T002 can run independently.
2. Foundation: T003-T004 tests precede T005-T007 implementation; all story phases
   depend on T007.
3. US1: T008-T013 builds the shared manager and interface needed by later stories.
4. US2: T014-T018 builds the list and total on US1; its verification can use
   prepared records rather than the add flow.
5. US3: T019-T023 builds on US1's manager and US2's list/total refresh; its
   verification can use prepared records rather than the add flow.
6. Polish: T024-T025 follows completion of all three stories.

### User Story Dependencies

```text
Setup -> Foundation -> US1 -> US2 -> US3 -> Polish
                         \------------^
```

US3 relies on US1 for expense persistence and on US2 for the displayed total.
Parallel story implementation would conflict in shared modules, so the ordered
sequence is preferred.

### Within Each User Story

- Write and run the story's tests first; confirm they fail for the missing behavior.
- Implement business logic before connecting the UI.
- Run the story's automated and desktop verification before its checkpoint.

### Parallel Opportunities

- T001 and T002 can run in parallel.
- After setup, T003 and T004 edit different test files; after both are ready,
  T005 and T006 edit different application modules.
- At each story's test step, the unit and integration test tasks edit different
  files and can run together. Do not parallelize tasks that edit the same module.

## Parallel Example: User Story 1

After T007, write T008 in `tests/test_expenses.py` and T009 in
`tests/test_integration.py` concurrently; complete both before T010.

## Parallel Example: User Story 2

After T013, write T014 in `tests/test_expenses.py` and T015 in
`tests/test_integration.py` concurrently; complete both before T016.

## Parallel Example: User Story 3

After T018, write T019 in `tests/test_expenses.py` and T020 in
`tests/test_integration.py` concurrently; complete both before T021.

## Implementation Strategy

### MVP First (User Story 1 Only)

Complete setup and foundation, implement US1, then verify its add/restart and
failure scenarios before proceeding.

### Incremental Delivery

Add US2's review and total, verify it with prepared records, then add US3's
confirmed deletion and verify persistence. Finish with documentation and the
complete automated and desktop validation.

### Parallel Team Strategy

Parallelize the independent test and foundation tasks listed above; coordinate
shared-file changes and implement the dependent stories in order.

## Notes

- Tests must use temporary data files, not a user's live expense data.
- Data is unencrypted, as selected during planning.
- A missing file at startup is treated as first use; a corrupt or unreadable file
  must not be reset or overwritten.
- T025: Automated and Tkinter interaction tests were run; the five-person usability
  check remains outstanding because participants were not available.
