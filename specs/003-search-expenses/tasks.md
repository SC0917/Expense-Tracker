---
description: "Ordered implementation tasks for live expense history search"
---

# Tasks: Search Expense History

**Input**: [spec.md](spec.md), [plan.md](plan.md), [research.md](research.md),
[data-model.md](data-model.md), [history search contract](contracts/history-search.md),
and [manual quickstart](quickstart.md).

**Organization**: Tasks are ordered by dependency and grouped by user story.
Verification is manual and uses disposable data; no automated test suite or
`tests/` folder is created.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run concurrently with another ready task without editing the same
  files or sharing mutable verification data.
- **[US1] / [US2]**: User-story labels corresponding to the specification.
- Paths are relative to the project root; prerequisites are shown in parentheses.

## Phase 1: Setup

**Purpose**: Establish the existing boundaries and protect real expense data.

- [X] T001 Inspect `src/dashboard.py`, `src/expense_manager.py`, `src/storage.py`, and `main.py`; record the current hash of `data/expenses.json` without changing it and confirm the existing history, refresh, save, and error paths.

## Phase 2: Foundational

**Purpose**: Isolate history rendering without changing existing behavior.

- [X] T002 Extract history rendering from `ExpenseApp.refresh()` in `src/dashboard.py`, retaining current row order, IDs, empty message, and full-collection summary updates (after T001).

**Checkpoint**: Existing dashboard, history, add, delete, and persistence behavior
remain intact before search is introduced.

## Phase 3: User Story 1 - Find Expenses by Name (Priority: P1)

**Goal**: Provide a labeled search field and live, accurate history filtering.

**Independent manual verification**: Using disposable expenses named Coffee,
Coffee beans, and Lunch, change a query without submitting, confirm matching
rows and both empty states, then clear it and confirm the original order.

- [X] T003 [US1] Add an initially empty session-only search variable and labeled, keyboard-accessible `Field.TEntry` above the history table in `src/dashboard.py`; implement the `Search term.Raw text` constraints in [data-model.md](data-model.md#search-term) (after T002).
- [X] T004 [US1] Filter the history rendering in `src/dashboard.py` by `Expense.name` and `Search term.Effective term` as defined in [data-model.md](data-model.md#expense) and [data-model.md](data-model.md#search-term), preserving original order, IDs, and fields (after T003).
- [X] T005 [US1] Distinguish an empty collection from a nonempty collection with no name matches in the history empty-state display in `src/dashboard.py` (after T004).
- [X] T006 [US1] Register a search-variable write callback in `src/dashboard.py` only after the history widgets exist so typing, paste, deletion, and clearing redraw history without writing JSON (after T005).
- [X] T007 [US1] Preserve a selected expense ID in `src/dashboard.py` only while its row remains visible, and clear hidden selection while keeping keyboard focus in the search field (after T006).

**Checkpoint**: Search is usable independently, changes only the displayed
history, and preserves safe selection.

## Phase 4: User Story 2 - Preserve and Manage Expenses While Searching (Priority: P1)

**Goal**: Keep full-collection summaries, persistence, and existing actions
correct while a session-only search is active.

**Independent manual verification**: With a disposable collection, compare the
saved file before and after searching, inspect the full dashboard summaries,
then cancel and confirm deletion of a visible item and verify after restart.

- [X] T008 [US2] Integrate the history redraw with successful add/delete `refresh()` in `src/dashboard.py`, reapplying the active search while computing count and total from the complete manager collection (after T007).
- [X] T009 [US2] Preserve visible-ID deletion, confirmation, cancellation, missing-selection, validation, and storage-error behavior in `src/dashboard.py` without adding writes to the search path or altering `src/storage.py` (after T008).
- [X] T010 [US2] Ensure navigation, add/delete refresh, and restart handle `Search term.Raw text` and its state transitions as defined in [data-model.md](data-model.md#search-term), without persisting it in `data/expenses.json` (after T009).

**Checkpoint**: Search remains active during a session, existing actions remain
safe, and restart restores the full unfiltered history.

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Document and manually verify the finished feature.

- [X] T011 [P] Update `README.md` with concise history search, clearing, and unchanged-storage guidance without rewriting unrelated documentation (after T010).
- [ ] T012 [P] Manually follow the 100-record and 20-query scenarios in [quickstart.md](quickstart.md), recording exact results, order, each response time, keyboard behavior, full summaries, restart behavior, and before/after JSON hashes in a disposable copy (after T010).
- [ ] T013 Manually verify add, confirmed/cancelled deletion, hidden selection, duplicate names with distinct IDs, invalid input, and save failure using only the disposable copies described in [quickstart.md](quickstart.md); report failures or checks that could not be completed (after T012).
- [ ] T014 Conduct the five-first-time-user review described in [quickstart.md](quickstart.md), recording the number who complete the task within one minute; leave this task open and report it unverified if participants are unavailable (after T010).

## Dependencies & Execution Order

### Phase dependencies

```text
Setup T001 -> Foundation T002 -> US1 T003-T007 -> US2 T008-T010
                                                        |-> README T011
                                                        |-> Manual cases T012 -> action checks T013
                                                        |-> Usability review T014
```

US2 depends on US1 because it integrates the search field and renderer. Within
each story all code tasks touch `src/dashboard.py` and must run sequentially.
T011 and T012 can run concurrently after T010: they touch different files and
the manual checks use a separate disposable application copy. T014 can use a
separate copy after T010; do not share mutable verification data.

### User-story dependencies

- **US1**: Starts after the existing refresh has been separated in T002.
- **US2**: Starts after US1 and verifies search integrates with existing actions.

### Parallel example: User Story 1

No US1 implementation tasks are parallel: T003-T007 all affect
`src/dashboard.py` and depend on the preceding behavior.

### Parallel example: User Story 2

No US2 implementation tasks are parallel: T008-T010 share
`src/dashboard.py`. Once T010 is done, T011 documentation and T012 manual
verification may proceed in parallel without sharing files or data.

## Implementation Strategy

### MVP first

Complete T001-T007 and manually demonstrate US1 with disposable records.
Before treating the feature as complete, finish US2 so existing expense actions
and data-preservation requirements remain intact.

### Incremental delivery

1. Establish the baseline and isolate history rendering.
2. Deliver live name search and manually verify the primary journey.
3. Integrate add/delete, navigation, summaries, and persistence safeguards.
4. Update documentation and perform the specified manual checks, explicitly
   reporting the five-person review if it cannot be performed.

## Notes

- Do not add a database, dependencies, automated tests, or a `tests/` folder.
- Do not modify real expense records during verification.
- Mark tasks complete only after their actual requirements are satisfied.
- One-off Tk probes with disposable data covered all 20 specified queries and
  their expected ordering. In a visible window, updates took 5.90–32.40 ms;
  the search-only fixture hash was unchanged. These probes are not the manual
  review required by T012.
- One-off probes also exercised selection, cancel/delete, additions, duplicate
  names, invalid input, actual filesystem write failures, navigation, and
  restart. T013 remains open because the prescribed manual review was not run.
- T014 remains open: five first-time participants were not available.
