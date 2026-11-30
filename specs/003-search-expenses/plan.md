# Implementation Plan: Search Expense History

**Branch**: `main` | **Feature**: `003-search-expenses` | **Date**: 2026-11-30
| **Spec**: [spec.md](spec.md)

**Input**: Add live name search above the history table without changing saved
expenses or existing expense-management behavior.

## Summary

Add a labeled ttk search field to the existing history view. Its session-only
text drives a history-only redraw from the existing manager's complete expense
collection. Match trimmed, case-folded literal substrings of names, preserve
record order and IDs, distinguish an empty collection from no matches, and
leave JSON writes to the existing add/delete operations.

## Technical Context

**Language/Version**: Python 3.10+ as established in the dashboard plan;
Python 3.14.10 observed locally.

**Primary Dependencies**: Standard-library Tkinter and ttk; no new dependencies.

**Storage**: Existing local `data/expenses.json`; no database or format changes.

**Verification**: Manual desktop and disposable-data checks; no automated tests,
test suite, or `tests/` folder.

**Target Platform**: Windows desktop with Python and Tkinter available.

**Project Type**: Local single-user desktop application.

**Performance Goals**: In a 100-record fixture, each of 20 specified changes
displays the correct rows within one second on the target desktop.

**Constraints**: Do not save the search term, rewrite the data file during
search, change existing modules' responsibilities, or alter totals based on
the filtered subset. Preserve existing failures and confirmation behavior.

**Scale/Scope**: One in-memory collection and one name-only search field.
No category/date/amount/ID filtering, search history, regular expressions,
new analytics, external services, or database.

## Constitution Check

| Principle | Before design | After design |
|---|---|---|
| Beginner-friendly, modular Python | Pass | Pass: a small history-view operation uses the existing manager API |
| Safe input, errors, data preservation | Pass | Pass: literal text is transient; no storage calls on search |
| Dashboard accessibility and usability | Pass | Pass: labeled, keyboard-reachable field and distinct empty states |
| Minimal dependencies, Tkinter/ttk and JSON | Pass | Pass: standard library only; no storage migration or database |
| Verification and documentation | Pass | Pass: focused manual guide and narrow README update planned |

No constitution exceptions or unresolved design clarifications.

## Project Structure

### Documentation (this feature)

```text
specs/003-search-expenses/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── contracts/
│   └── history-search.md
└── quickstart.md
```

### Source Code (repository root)

```text
main.py                    # existing startup and root-level data path
src/
├── __init__.py
├── dashboard.py           # planned search control and history rendering
├── expense_manager.py     # existing list, add, delete, count and total
└── storage.py             # existing JSON read and save
data/
└── expenses.json          # existing data; never alter for manual checks
README.md                  # narrow search usage guidance during implementation
```

**Structure Decision**: Keep all modules and their APIs intact. The planned
application change is limited to `src/dashboard.py`; document user-facing
search behavior in `README.md`. Do not create a replacement storage module,
dependency, or automated test directory.

## Phase 0: Research

See [research.md](research.md) for decisions and alternatives. Existing code
confirms that `ExpenseManager.list_expenses()` returns the full collection,
`ExpenseApp.refresh()` currently rebuilds the history and summary cards, and
only add/delete save through `JsonStorage`. No external research or new package
is needed for this localized desktop behavior.

## Phase 1: Design

### History view

1. Add a session-only `StringVar` initialized to an empty string. Place a
   descriptive label and a `Field.TEntry` above the history table, retaining
   the existing theme, keyboard traversal, focus visibility, and spacing.
2. Register a write trace after the history tree and empty-state label exist;
   the callback redraws only the history, including for paste and text deletion.
   The variable is owned by the application instance, so navigation retains it;
   application restart creates an empty one.
3. Extract a focused history-rendering operation from `refresh()`. Obtain the
   full tuple from `list_expenses()`, normalize the search term with
   `strip().casefold()`, compare it to each `expense.name.casefold()` as a
   literal substring, and insert matching records in their original order with
   their existing IDs and fields. Blank normalized text matches all records.
4. Capture the selected ID before redraw; restore it only if that ID is still
   displayed. If filtering hides it, leave no selection. Preserve keyboard focus
   in the search field and the existing no-selection deletion error.
5. If the full collection is empty show `No expenses recorded.`; if it is
   nonempty and the filtered set is empty show a distinct no-matches message;
   otherwise clear the message.

### Existing actions and persistence

- Keep `refresh()` as the common successful add/delete refresh: redraw history
  using the current term and recompute cards using the manager's full collection.
  Search callbacks redraw history only; they do not call `add`, `delete`, or
  storage methods and do not recalculate totals from filtered rows.
- Preserve the current confirmation, cancellation, save-failure, invalid-input,
  and startup-read-error paths. No deletion occurs for hidden or missing
  selection. Stable IDs make deletion unambiguous when names repeat.
- Update README history usage to explain live, case-insensitive name search,
  clearing it, and that search does not alter saved data. Keep unrelated
  documentation untouched.

### Data and interaction contracts

See [data-model.md](data-model.md) and
[history-search.md](contracts/history-search.md). No persistent schema or
public API changes are planned.

### Implementation sequence

1. Inspect the active UI and retain existing modules and data paths.
2. Add the labeled search control and session-only state; register its callback
   only after history widgets are initialized.
3. Implement history-only filtering and empty states, preserving visible
   selection and using all-record summaries in the existing action refresh.
4. Update the narrow README usage guidance.
5. Perform [quickstart.md](quickstart.md) manually using a disposable application
   copy; record exact results and explicitly report unavailable user reviews.

### Manual verification

The [quickstart](quickstart.md) defines a 100-record fixture and 20 concrete
queries with expected row counts, order and response times. It also checks
byte-for-byte data preservation, add/delete/cancel/failure behavior, restart,
keyboard focus, totals, and the five-person usability criterion. Do not claim
the performance or participant outcomes until they have actually been observed.

## Complexity Tracking

No constitution violations or additional abstractions are planned.
