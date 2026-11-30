# Feature Specification: Search Expense History

**Feature Branch**: None created for this feature

**Created**: 2026-11-30

**Status**: Draft

**Input**: Add a search bar above the expense history table to filter displayed
expenses by name as the user types, without changing saved expense data.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Find Expenses by Name (Priority: P1)

As a person reviewing expenses, I want to search names directly above the
history table so that I can find relevant records without scanning the full list.

**Why this priority**: Live name filtering is the core requested improvement.

**Independent Test**: With expenses named "Coffee", "Coffee beans", and "Lunch",
enter and change a search term and verify the displayed rows after each change.

**Acceptance Scenarios**:

1. **Given** those three expenses, **When** the user types `cof`, **Then**
   "Coffee" and "Coffee beans" remain visible and "Lunch" is hidden, without
   submitting a form or pressing a search button.
2. **Given** an active term `cof`, **When** the user changes it to `beans`,
   **Then** only "Coffee beans" is visible; matching ignores letter case.
3. **Given** an active term, **When** the user clears it, **Then** all recorded
   expenses reappear in their original history order.
4. **Given** a term with no matching name and at least one recorded expense,
   **When** filtering finishes, **Then** the table is empty and a clear
   no-matching-expenses message is displayed.
5. **Given** no recorded expenses, **When** the user opens or searches history,
   **Then** the existing no-expenses-recorded message is displayed.

### User Story 2 - Preserve and Manage Expenses While Searching (Priority: P1)

As a person managing expenses, I want search to affect only what I see so that
my saved records and existing actions remain reliable.

**Why this priority**: Filtering must not change financial records or interfere
with existing expense management.

**Independent Test**: Search a prepared collection, clear the search, restart,
and compare all saved records and dashboard summaries; then delete a visible
record with confirmation and verify only that record is removed.

**Acceptance Scenarios**:

1. **Given** saved expenses, **When** the user types, edits, or clears a search
   term without adding or deleting expenses, **Then** saved data and all expense
   IDs and fields remain unchanged, including after restart.
2. **Given** an active search, **When** the user opens the dashboard, **Then**
   total spending and expense count still reflect all recorded expenses, not
   only matching rows.
3. **Given** an active search and a visible selected expense, **When** the user
   confirms deletion, **Then** only that expense is deleted and the remaining
   matching rows and overall summaries reflect the resulting collection.
4. **Given** an active search and a visible selected expense, **When** the user
   cancels deletion or saving fails, **Then** the expense remains saved and the
   existing cancellation or error behavior is preserved.
5. **Given** an active search, **When** the user adds a valid expense and returns
   to history, **Then** the search term is still active and the new expense is
   shown if and only if its name matches.

### Edge Cases

- A blank or whitespace-only term displays all expenses; leading and trailing
  whitespace in a nonblank search term is ignored.
- Matching uses a literal, case-insensitive substring of the expense name;
  punctuation and other characters are treated as ordinary text. No other field
  participates in matching.
- Duplicate names remain separate rows and each matching expense retains its
  own ID and details.
- If changing the search hides the selected row, the hidden row is no longer
  selected for deletion; requesting deletion with no visible selection follows
  the existing no-selection behavior.
- A term that matches no records is distinguished from a genuinely empty
  collection. A search term may remain active even when the collection is empty.
- Search results update after successful additions or deletions; failed writes
  do not remove or add records from the displayed collection.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The history view MUST provide a clearly labeled search input above
  the expense history table.
- **FR-002**: The table MUST update as the search text changes, without a
  separate submission action, and MUST display exactly the expenses whose names
  contain the search term, ignoring letter case.
- **FR-003**: The search MUST treat the entered term as literal text, ignore its
  leading and trailing whitespace, and search only expense names.
- **FR-004**: A blank or whitespace-only search MUST display all recorded
  expenses in their existing history order. Matching rows MUST retain that
  relative order and display their existing IDs and fields unchanged.
- **FR-005**: When expenses exist but none match, the view MUST show a clear
  no-matches message; when no expenses exist, it MUST retain a distinct
  no-expenses-recorded message.
- **FR-006**: Entering, changing, or clearing search text MUST NOT create, modify,
  delete, or rewrite saved expense data. Search text itself MUST NOT be saved.
- **FR-007**: Search MUST NOT change dashboard totals or counts, which remain
  based on all recorded expenses.
- **FR-008**: Existing add, history, navigation, validation, confirmed deletion,
  persistence, and error-handling behavior MUST remain available. Deletion MUST
  act only on a visible selected expense and retain existing confirmation and
  failure behavior.
- **FR-009**: An active search MUST be reapplied after a successful add or delete
  and remain active when navigating between views during the current session.
  Search MUST start empty when the application is restarted.
- **FR-010**: If filtering hides a selected expense, that expense MUST NOT remain
  selected for deletion. If no visible expense is selected, the existing
  no-selection message MUST be shown.

### Non-Functional Requirements

- **NFR-001**: The feature MUST follow the
  [project constitution](../../.specify/memory/constitution.md), including
  existing technology, storage, dependency, and data-preservation constraints.
- **NFR-002**: The search control MUST be reachable and usable by keyboard, have
  a visible label and focus indication, and match the existing interface's
  readability, spacing, and contrast requirements.
- **NFR-003**: No automated testing suite or tests folder is required or created
  for this feature. Verification MAY be performed manually with disposable data.

### Key Entities *(include if feature involves data)*

- **Expense**: An existing recorded item with a stable ID, name, amount, category,
  and date. Search reads its name and does not change any field.
- **Search term**: Temporary text entered by the user for the current session;
  it determines which expense rows are displayed and is not saved.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For a prepared collection of 100 expenses and 20 representative
  search changes, including mixed case, partial names, punctuation, and empty
  text, every result set contains exactly the expected records in original order.
- **SC-002**: For each of those 20 changes, the updated rows and applicable empty
  message appear within one second on the user's target desktop.
- **SC-003**: After a search-only session and restart, all 100 prepared records,
  their IDs and fields, and the overall spending total and count are unchanged.
- **SC-004**: In a manual review of five first-time users, at least four find a
  named expense and restore the full history without assistance in one minute.

## Assumptions

- Search is a case-insensitive literal substring match, not a prefix-only,
  regular-expression, category, date, amount, or ID search.
- The search term is temporary for the current session, persists across view
  navigation, and resets on restart.
- The existing dashboard specification remains applicable; its former exclusion
  of filtering is superseded only for this name-search feature.
- Existing local JSON storage and the Python, Tkinter, and ttk application remain
  in place; no database, new dependency, or additional search feature is added.
- The feature depends on the existing expense history and expense management
  behavior; verification uses disposable records without changing real user data.
