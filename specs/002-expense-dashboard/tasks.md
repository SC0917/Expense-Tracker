---
description: "Implementation tasks for the Personal Expense Tracker Dashboard"
---

# Tasks: Personal Expense Tracker Dashboard

**Input**: [plan.md](plan.md), [spec.md](spec.md), and the
[project constitution](../../.specify/memory/constitution.md).

**Organization**: Tasks are ordered by dependency and grouped by user story.
Manual verification uses a disposable data copy as described in the plan.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run with another marked task in the same group after their stated
  prerequisites are complete; the tasks edit different files.
- **[US1]** through **[US4]**: The corresponding user stories in the specification.
- Paths are relative to the project root; parenthesized IDs identify prerequisites.

## Path Conventions

- Entry point: `main.py`; application modules: `src/`; documentation: `README.md`.
- Existing user data: `data/expenses.json`; preserve its path and contents.

## Phase 1: Setup

**Purpose**: Identify existing modules and protect existing data before changes.

- [X] T001 Inspect `src/__init__.py`, `src/ui.py`, `src/expenses.py`, `src/storage.py`, and `main.py` against the plan; identify the module moves and confirm the existing `data/expenses.json` location without modifying it.

## Phase 2: Foundational

**Purpose**: Preserve the existing storage and manager behavior while establishing
the requested module boundaries. Complete this phase before the user stories.

- [X] T002 Review and retain or adjust `src/storage.py` so missing startup data is handled as empty, unreadable or malformed data is reported, and failed saves do not overwrite existing records; preserve the existing JSON path and format (after T001).
- [X] T003 Move `src/expenses.py` to `src/expense_manager.py`, preserving record validation, stable IDs, exact totals, and save-before-publish behavior; update existing application imports in `src/ui.py` and `main.py` (after T002).
- [X] T004 Move `src/ui.py` to `src/dashboard.py` and update `main.py` to load it while preserving startup error handling and the existing `data/expenses.json` path (after T003).

**Checkpoint**: The application starts with the planned module names and can load
existing records without changing them.

## Phase 3: User Story 1 - Review the Dashboard (Priority: P1)

**Goal**: Provide a modern dashboard, persistent sidebar, and accurate summary cards.

**Independent verification**: Open the dashboard with a prepared collection of
12.50 and 7.25; confirm a 19.75 total, count 2, and usable sidebar destinations.
With an empty collection, confirm 0.00 and 0.

- [X] T005 [P] [US1] Define consistent ttk colors, typography, spacing, readable labels, and visible keyboard focus in `src/dashboard.py`; ensure text and backgrounds support the 4.5:1 contrast requirement (after T004).
- [X] T006 [P] [US1] Expose the collection count alongside the existing exact total in `src/expense_manager.py` without storing a separate summary (after T004).
- [X] T007 [US1] Build the sidebar and view switching for Dashboard, Add Expense, and Expense History in `src/dashboard.py`, including an identifiable active destination (after T005, T006).
- [X] T008 [US1] Build total-spending and expense-count cards in `src/dashboard.py`, including empty values and refresh after successful changes (after T006, T007).

**Checkpoint**: The dashboard and navigation can be checked with prepared data.

## Phase 4: User Story 2 - Add an Expense (Priority: P1)

**Goal**: Provide a clear form that saves valid expenses and reports failures.

**Independent verification**: Add a valid expense using a custom category, restart,
and verify its ID and fields; try invalid input and a failed save without changing
previously saved data.

- [X] T009 [P] [US2] Preserve field validation, unique ID generation, and add/save failure handling in `src/expense_manager.py` according to the input rules in [spec.md](spec.md) (after T008).
- [X] T010 [P] [US2] Build the labeled expense entry form in `src/dashboard.py` with name, amount, date, six suggested categories, a custom category option, and an Add button (after T008).
- [X] T011 [US2] Connect the form in `src/dashboard.py` to the manager, show field-specific validation or save errors, and refresh summaries and history only after a successful save (after T009, T010).

**Checkpoint**: An expense can be added and remains available after restart.

## Phase 5: User Story 3 - View Expense History (Priority: P2)

**Goal**: Present all expense details and handle empty or unreadable data clearly.

**Independent verification**: Open a prepared collection and confirm all IDs,
names, amounts, categories, and dates; confirm an empty state and verify that
unreadable existing data is not overwritten.

- [X] T012 [P] [US3] Build the readable, selectable history table and empty-state message in `src/dashboard.py`, displaying ID, name, amount, category, and date (after T011).
- [X] T013 [P] [US3] Preserve actionable startup read-error handling in `main.py` so malformed or unreadable `data/expenses.json` is not shown as an empty collection or overwritten (after T011).
- [X] T014 [US3] Connect history refresh in `src/dashboard.py` to the current manager collection and preserve existing record IDs and fields across restart (after T012, T013).

**Checkpoint**: History can be checked using existing data without adding records.

## Phase 6: User Story 4 - Delete an Expense (Priority: P3)

**Goal**: Delete only the selected expense after confirmation and save the result.

**Independent verification**: With two prepared expenses, cancel one deletion,
then confirm it; verify only the selected record disappears and the revised
summary persists after restart.

- [X] T015 [P] [US4] Preserve delete-by-ID, missing-record reporting, and save-before-publish behavior in `src/expense_manager.py` so failed saves retain existing records (after T014).
- [X] T016 [P] [US4] Add a history selection action and confirmation/cancellation dialog in `src/dashboard.py`, including a message when no expense is selected (after T014).
- [X] T017 [US4] Connect confirmed deletion in `src/dashboard.py` to the manager, report missing-record or save errors, and update the table and cards only on success (after T015, T016).

**Checkpoint**: Confirmed deletion, cancellation, and persistence are available.

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Honor the agreed project layout, document the application, and verify
the approved behavior without creating an automated suite.

- [X] T018 Inspect the exact contents of the existing `tests/` folder and remove that folder during implementation as the user previously confirmed; do not remove `data/expenses.json` or unrelated files, and stop if its scope is unclear (after T017).
- [ ] T019 Update `README.md` with the actual structure, Python/Tkinter setup, dashboard usage, launch command, JSON location, unencrypted-data notice, and the requested Spec Kit workflow and prompts without inventing unavailable history (after T017).
- [ ] T020 Manually verify the scenarios and 4.5:1 text contrast in [plan.md](plan.md), using disposable data; report any failures or unavailable five-person usability review without creating automated tests (after T018, T019).

## Dependencies & Execution Order

### Phase Dependencies

```text
Setup -> Foundation -> US1 -> US2 -> US3 -> US4 -> Polish
```

- Foundation preserves the storage and manager required by all stories.
- US1 establishes the shared dashboard and navigation; US2 connects the form.
- US3 builds history; US4 relies on history selection and the US1 summary refresh.
- Polish follows the functional stories and includes the user's confirmed removal
  of the existing tests folder, documentation, and manual verification.

### User Story Dependencies

- **US1**: Depends on foundation; verify independently with prepared data.
- **US2**: Depends on the shared dashboard shell in US1.
- **US3**: Depends on the shell and refresh integration; verify with prepared data.
- **US4**: Depends on history selection and summary cards from US3 and US1.

### Parallel Opportunities

- After T004, T005 and T006 affect different files.
- After T008, T009 and T010 affect different files.
- After T011, T012 and T013 affect different files.
- After T014, T015 and T016 affect different files.
- Do not parallelize tasks that edit the same file or run before their prerequisites.

## Parallel Example: User Story 1

After T004, work on T005 in `src/dashboard.py` and T006 in
`src/expense_manager.py` concurrently; complete both before T007 and T008.

## Parallel Example: User Story 2

After T008, work on T009 in `src/expense_manager.py` and T010 in
`src/dashboard.py` concurrently; complete both before T011.

## Parallel Example: User Story 3

After T011, work on T012 in `src/dashboard.py` and T013 in `main.py`
concurrently; complete both before T014.

## Parallel Example: User Story 4

After T014, work on T015 in `src/expense_manager.py` and T016 in
`src/dashboard.py` concurrently; complete both before T017.

## Implementation Strategy

### MVP First

Complete setup, foundation, and US1, then verify the dashboard and summaries with
prepared data. Add the form, history, and confirmed deletion in priority order.

### Incremental Delivery

Complete each story and its independent manual check before moving on. Finish
with the agreed cleanup, documentation, and full manual acceptance review.

### Parallel Team Strategy

Use the independent file pairs listed above; coordinate shared dashboard changes
and preserve the existing user data throughout.

## Notes

- No automated testing tasks or new tests folder are included.
- Use a disposable copy for destructive or error-path verification.
- Report incomplete manual checks, especially the five-person usability review.
- T019 remains open: the current README does not yet document dashboard usage,
  JSON storage guidance, or the complete dashboard workflow prompts; preserve the
  user's reverted README changes.
- T020 remains open: disposable-data behavior, defined text-color contrast, and
  basic keyboard navigation were checked, but the five-person usability review
  has not been performed.
