# Data Model: Search Expense History

## Expense

The existing immutable expense record has `id`, `name`, `amount`, `category`,
and `date`. IDs remain unique and stable; the existing validation, JSON array
format, and record lifecycle are unchanged. Search reads names and displays
existing fields without modifying records.

## Search term

- **Raw text**: User-entered text held only during the current application
  session; it is never saved to JSON.
- **Effective term**: Raw text with leading/trailing whitespace stripped and
  Unicode case folding applied. Empty effective text matches every record.
- **Matching**: A record matches when its case-folded name contains the effective
  term as literal text. No other fields are searched and relative record order
  is retained.
- **State transitions**: Start empty; edit or clear to recompute displayed rows;
  retain across view navigation and successful add/delete refresh; reset on
  application restart.

## Derived view and selection

The displayed rows are a transient ordered subset of the full collection. Cards
continue to derive total and count from the full collection. An ID selected
before a redraw remains selected only if it is still visible; otherwise the
selection is cleared. Neither the subset nor selection changes saved data.
