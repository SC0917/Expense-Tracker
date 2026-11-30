# File-to-capability coverage

File-to-capability coverage: 100.0%

The denominator includes the three significant application files identified
by the scan. A file can support a capability while its technical role remains
infrastructure; mapping the storage file does not create a storage capability.

| File | Mapping | Evidence |
|---|---|---|
| `src/expense_manager.py` | BC-001 business logic and entity owner | `src/expense_manager.py:73-142` |
| `src/dashboard.py` | BC-001 desktop delivery channel | `src/dashboard.py:50-75`, `124-253` |
| `src/storage.py` | BC-001 supporting JSON infrastructure | `src/expense_manager.py:105-107`, `127-142`; `src/storage.py:13-46` |

`main.py` is the thin application entry point mapped to BC-001, and
`src/__init__.py` is a package marker; both are excluded from the significant
file denominator in the scan. There are no unmapped significant files and no
files classified as dead code. Mapping is architectural, not test coverage.
