# Feature Specification: Personal Expense Tracker

**Feature Branch**: None

**Created**: 2026-11-27

**Status**: Draft

**Input**: Create a personal expense tracker that adds, displays, categorizes, and
deletes expenses; calculates totals; and retains expenses after restart.

## Clarifications

### Session 2026-11-27

- Q: Should the application ask for confirmation before deleting an expense? → A: Yes, ask for confirmation before deletion.
- Q: How should users choose an expense category? → A: Select from a predefined list or enter a custom category.
- Q: Which predefined categories should be offered initially? → A: Food, Transport, Housing, Utilities, Entertainment, and Other.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Record an Expense (Priority: P1)

As a person tracking spending, I want to record an expense with its name, amount,
category, and date so that I can keep a reliable history of spending.

**Why this priority**: Recording expenses is the foundation of the tracker.

**Independent Test**: Add a valid expense, close and reopen the application, and
verify that the expense and all its details are still present.

**Acceptance Scenarios**:

1. **Given** valid expense details, **When** the user adds the expense, **Then**
   it is saved with a unique ID and its name, amount, category, and date are shown.
2. **Given** a saved expense, **When** the application is restarted, **Then**
   the same expense and ID remain available.
3. **Given** invalid or missing details, **When** the user attempts to add an expense,
   **Then** an actionable validation message is shown and no expense is added.
4. **Given** expense data cannot be saved, **When** the user attempts to add an
   expense, **Then** an error is shown, success is not reported, and previously
   saved records are preserved.
5. **Given** the category choices, **When** the user selects a predefined category
   or enters a valid custom category, **Then** the chosen category is saved with
   the expense.
6. **Given** the user is adding an expense, **When** the category choices are
   displayed, **Then** Food, Transport, Housing, Utilities, Entertainment, and
   Other are available.

### User Story 2 - Review Expenses and Total (Priority: P2)

As a person tracking spending, I want to see all recorded expenses and their total
so that I can understand what I have spent.

**Why this priority**: Recorded expenses are useful when they can be reviewed and
summed.

**Independent Test**: Open a collection of known expenses and verify each record,
its category and date, and the sum of all amounts.

**Acceptance Scenarios**:

1. **Given** recorded expenses, **When** the user views them, **Then** every
   expense is shown with its ID, name, amount, category, and date.
2. **Given** expenses of 12.50 and 7.25, **When** the user views the total,
   **Then** the total is 19.75.
3. **Given** no recorded expenses, **When** the user views expenses, **Then**
   an empty state and a total of 0.00 are shown.
4. **Given** existing data cannot be read, **When** the user opens the application,
   **Then** an error is shown and the data is not treated as an empty collection
   or overwritten.

### User Story 3 - Delete an Expense (Priority: P3)

As a person tracking spending, I want to delete a specific expense so that
incorrect or unwanted entries no longer affect my records or total.

**Why this priority**: Removal lets users correct their records.

**Independent Test**: Select one of two saved expenses, delete it, and verify that
the other remains and the deletion persists after restart.

**Acceptance Scenarios**:

1. **Given** multiple recorded expenses, **When** the user selects an expense
   for deletion and confirms, **Then** only that expense is removed and the total
   is updated.
2. **Given** a deleted expense, **When** the application is restarted, **Then**
   the deleted expense remains absent.
3. **Given** no expense is selected, **When** the user attempts deletion, **Then**
   an actionable message is shown and no records are changed.
4. **Given** the deletion cannot be saved, **When** the user attempts to delete,
   **Then** an error is shown, success is not reported, and the saved record remains.
5. **Given** a selected expense, **When** the user cancels the deletion confirmation,
   **Then** the expense and total remain unchanged.

### Edge Cases

- Duplicate names, amounts, categories, or dates are allowed; IDs distinguish records.
- Invalid dates, blank fields, zero or negative amounts, and amounts with more than
  two decimal places are rejected without changing saved data.
- Missing storage on first use produces an empty collection; unreadable or malformed
  existing data produces an error and is not overwritten.
- Deleting the final expense leaves an empty collection with a total of 0.00.
- If an expense selected for deletion no longer exists, the user is informed and
  no other record is deleted.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST allow users to add an expense by providing a name,
  amount, category, and date. Users MUST be able to select a predefined category
  or enter a custom category. The predefined choices MUST be Food, Transport,
  Housing, Utilities, Entertainment, and Other.
- **FR-002**: The system MUST assign every new expense a unique ID that remains
  unchanged for the lifetime of that expense, including after restart.
- **FR-003**: The system MUST display all recorded expenses, including each ID,
  name, amount, category, and date.
- **FR-004**: The system MUST ask for confirmation before deleting a selected
  expense; confirming deletes only that expense, while canceling changes nothing.
- **FR-005**: The system MUST display the sum of all recorded expense amounts,
  update it after successful additions and deletions, and show 0.00 when empty.
- **FR-006**: The system MUST retain successfully added expenses and deletions
  after application restart.
- **FR-007**: The system MUST validate all expense inputs against the rules below
  before saving and display an actionable message for invalid input.
- **FR-008**: The system MUST report read and write failures without reporting
  success, and MUST NOT overwrite existing data that could not be read.
- **FR-009**: The system MUST report an attempt to delete an unselected or missing
  expense without changing other records.
- **FR-010**: The system MUST show an empty state when no expenses exist.

### Input Validation Rules

- **Name**: Required text; leading and trailing whitespace is removed and the
  remaining name must not be empty.
- **Amount**: Required positive decimal number with at most two fractional digits;
  zero, negative values, non-numeric values, and non-finite values are invalid.
- **Category**: A predefined category or required custom text; leading and trailing
  whitespace is removed from custom text and the remaining category must not be empty.
- **Date**: Required valid calendar date in `YYYY-MM-DD` form; past, present, and
  future dates are accepted.
- The application assigns the ID; users do not enter or edit it.
- If any field is invalid, no expense is saved and the message identifies what
  must be corrected.

### Non-Functional Requirements

- **NFR-001**: The application MUST follow the project constitution's desktop,
  persistence, modularity, dependency, and maintainability constraints.
- **NFR-002**: Automated tests MUST cover expense logic, persistence across
  restart, input validation, and relevant read and write failures; non-interface
  logic tests MUST run without opening a desktop window.
- **NFR-003**: User-facing errors MUST explain the failure and an appropriate next
  action without exposing a technical traceback as the sole explanation.
- **NFR-004**: Setup and usage guidance MUST explain how to start the application,
  run tests, and locate persistent data.

### Key Entities *(include if feature involves data)*

- **Expense**: A recorded spending entry with a unique ID, name, positive amount,
  category, and calendar date. Each expense has exactly one category.
- **Expense collection**: The set of recorded expenses whose amounts form the
  displayed total.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In an acceptance test of 10 valid expenses, all 10 can be added and
  retain their exact details and distinct IDs after restart.
- **SC-002**: In an acceptance test with 10 known expenses, all 10 appear and the
  displayed total equals the exact sum; after deleting one, the remaining nine
  and revised total remain correct after restart.
- **SC-003**: In tests covering every invalid-input rule, 100% of invalid
  submissions receive a correction message and leave saved expenses unchanged.
- **SC-004**: In a usability check, at least 4 of 5 first-time users can add,
  locate, and delete an expense without assistance within 3 minutes.
- **SC-005**: In tests of unreadable data and failed saves, 100% of failures are
  reported and previously saved records are not overwritten.

## Assumptions

- This is a local, single-user desktop application; accounts, synchronization,
  sharing, and multi-user access are outside the initial scope.
- Category management, filtering, editing expenses, recurring expenses, and reporting
  beyond the overall total are outside the initial scope. Custom categories can be
  entered for individual expenses.
- All amounts use one unspecified currency; currency conversion and multiple
  currencies are outside the initial scope.
- Expense records are retained until the user deletes them. A new installation
  starts with no expenses.
- This feature depends on the project constitution and access to a writable local
  location for persistent data.
