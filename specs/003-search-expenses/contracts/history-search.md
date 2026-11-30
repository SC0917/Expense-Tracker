# Desktop Interaction Contract: History Search

## Input and display

- The history view contains a labeled, keyboard-accessible text field above
  the existing table.
- Each text change updates the visible rows without submission. Matching is a
  case-insensitive literal substring of the expense name after trimming the
  search term; an empty effective term shows all rows in original order.
- Every shown row retains its original ID, name, amount, category, and date.
  Equal names do not merge records.
- No recorded expenses: show `No expenses recorded.`. Existing expenses but
  no matches: show a distinct understandable no-matches message.

## State and actions

- Search is session-only and remains active across view navigation and
  successful add/delete operations; restart clears it.
- Search changes never write, create, or delete stored expense data. Dashboard
  count and total always include all recorded expenses.
- After filtering, only visible rows can be selected for deletion. If the
  previously selected ID remains visible it may remain selected; otherwise it
  must be cleared. The existing confirmation, cancellation, no-selection,
  missing-record, and storage-error behavior remains in effect.
- When a successful add/delete changes the collection, the active search is
  reapplied. Failed operations do not change saved or displayed records.

## Accessibility and response

The field has a visible label, keyboard focus indicator, and styling consistent
with the existing dashboard. For the 100-record, 20-change manual scenario in
[quickstart.md](../quickstart.md), each correct update must appear within one
second on the target desktop.
