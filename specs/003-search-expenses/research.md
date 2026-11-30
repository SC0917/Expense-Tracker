# Research: Search Expense History

## Live change detection

- **Decision**: Use a Tkinter `StringVar` write trace registered after the
  history widgets exist.
- **Rationale**: It responds to text changes, including typing, deletion and
  paste, without a separate button or external dependency. The existing app
  already uses `StringVar` for UI state.
- **Alternatives considered**: A key-release binding may miss non-keyboard
  text changes; a search button is not live. Debouncing is unnecessary unless
  the specified 100-record response target cannot be met.

## Filtering and ownership

- **Decision**: Redraw the history from `ExpenseManager.list_expenses()` using
  `strip().casefold()` on the query and `casefold()` on names, followed by
  literal substring matching.
- **Rationale**: The collection already has stable IDs and order; case folding
  supports Unicode-aware caseless comparison. The normalized query is transient.
- **Alternatives considered**: Filtering on disk or saving a filtered list risks
  data loss; regex introduces syntax and error behavior outside the specification.
  Changing the manager API is unnecessary for this display-only feature.

## Refresh and selection

- **Decision**: Separate history redraw from full action refresh and preserve
  selection only while the same ID remains visible.
- **Rationale**: Search need not recalculate cards or write data. Add/delete
  still recalculate all-record summaries and apply the active term; a hidden
  selection cannot accidentally be deleted.
- **Alternatives considered**: Clearing selection on every keystroke is safe but
  unnecessarily disrupts users whose selected record remains visible.

## Verification

- **Decision**: Use a disposable copy and the manual cases in
  [quickstart.md](quickstart.md), including exact fixture counts and file hashes.
- **Rationale**: The user forbids an automated suite and real expense records
  must not be changed. A hash comparison catches a search-triggered rewrite.
- **Alternatives considered**: Creating a test suite or using real expense data
  conflicts with the request or data-preservation requirements.
