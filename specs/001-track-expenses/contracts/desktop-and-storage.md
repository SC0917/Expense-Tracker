# Desktop and Storage Contracts

## Desktop interaction

- The add form accepts name, amount, date, and either a predefined category or a
  custom category. It reports field-specific correction messages for invalid input.
- The expense list displays each record's ID, name, amount, category, and date;
  the total displays the exact sum, or `0.00` for an empty collection.
- Delete acts on a selected expense only after confirmation; cancel leaves data
  unchanged. Missing selection or a missing selected record produces a message.
- Add and delete success is shown only after persistence succeeds. On read or
  write failure, show an actionable error. An unreadable or invalid existing file
  must not be overwritten; mutations are unavailable until the data can be loaded.

## JSON document

An array contains zero or more records with exactly these required fields:

```json
[
  {
    "id": "a5b43f09-8f66-45a6-a2ac-019c9299c5e1",
    "name": "Lunch",
    "amount": "12.50",
    "category": "Food",
    "date": "2026-11-27"
  }
]
```

See [data-model.md](../data-model.md) for field and collection validity. Read
errors and invalid document shapes or values are reported to the management layer,
not converted to empty data. A missing file at initial startup yields an empty
collection. A save replaces the file only after the new complete document has been
written successfully; on failure the previous saved file remains available.

The planned default location is `data/expenses.json` relative to the project root.
The application and README must explain this location and that its content is not
encrypted. Tests use temporary locations, never the user's live data.
