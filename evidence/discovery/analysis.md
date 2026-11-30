# Candidate analysis and decisions

Coupling counts only dependencies on other raw business candidates, including
shared expense records; technical storage is identified separately.

## C-01: Record an expense
- Cohesion: HIGH — one operation, `src/expense_manager.py:127-135`.
- Coupling: HIGH (4): C-02, C-03 and C-04 share the collection, and C-05
  supplies persistence (`src/expense_manager.py:118-142`).
- Boundary: PARTIAL — the add operation belongs to the same manager and entity
  lifecycle as deletion (`src/expense_manager.py:104-142`).
- Action: MERGE into new C-06, Expense Management.

## C-02: Review expense history
- Cohesion: HIGH — lists the expense collection (`src/expense_manager.py:118-119`).
- Coupling: HIGH (4): C-01, C-03 and C-04 share the records, and C-05 loads
  them (`src/expense_manager.py:105-125`, `src/dashboard.py:200-209`).
- Boundary: PARTIAL — read access is one operation of the shared manager.
- Action: MERGE into C-06.

## C-03: Delete an expense
- Cohesion: HIGH — removes one selected record
  (`src/expense_manager.py:137-142`, `src/dashboard.py:231-253`).
- Coupling: HIGH (4): C-01, C-02 and C-04 share the records, and C-05 saves
  the updated collection (`src/expense_manager.py:118-142`).
- Boundary: PARTIAL — deletion participates in the same entity lifecycle as add.
- Action: MERGE into C-06.

## C-04: Review spending summary
- Cohesion: HIGH — derives total and count (`src/expense_manager.py:121-125`).
- Coupling: HIGH (4): C-01, C-02 and C-03 share the underlying collection,
  which C-05 loads (`src/expense_manager.py:105-125`).
- Boundary: PARTIAL — derived values are computed by the same manager.
- Action: MERGE into C-06.

## C-05: Load and persist local expenses
- Cohesion: HIGH — JSON read/write support (`src/storage.py:13-46`).
- Coupling: HIGH (4): supports C-01 through C-04 via the collection loaded or
  saved by the manager (`src/expense_manager.py:105-107`, `127-142`).
- Boundary: CLEAR — `JsonStorage.load` and `save` form a technical interface.
- Action: DE-SCOPE as persistence infrastructure; map the file as supporting
  C-06 rather than claiming it is a separate business capability.

## C-06: Expense Management (new from coverage)
- Cohesion: HIGH — manages one Expense lifecycle and its derived views
  (`src/expense_manager.py:73-142`, `src/dashboard.py:124-253`).
- Coupling: LOW (0 outward business-capability dependencies); uses local
  storage as infrastructure (`src/expense_manager.py:105-107`, `127-142`).
- Boundary: CLEAR — `ExpenseManager` owns record creation, retrieval,
  aggregation, deletion and validation; the desktop is a delivery channel.
- Action: CONFIRM as BC-001; absorbs C-01 through C-04.
- Confidence: MEDIUM — carried from the source candidates and their S1/S4
  corroboration; clear code boundary does not increase scan confidence.

Ownership conflict review: the maintain operation includes both creation and
deletion and is the sole lifecycle owner. History and summary read the entity;
no competing ownership claim was identified.
