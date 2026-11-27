# Research and Design Decisions

## Application structure

- **Decision**: Use Python 3.10+ and standard-library Tkinter with separate UI,
  expense management, and JSON storage modules.
- **Rationale**: This meets the constitution and keeps the entry point and
  responsibilities accessible to beginners.
- **Alternatives considered**: A single GUI-and-storage file obscures boundaries;
  third-party GUI frameworks and databases conflict with project constraints.

## Monetary values and identifiers

- **Decision**: Validate monetary input as a positive decimal with at most two
  fractional digits; represent persisted amounts as decimal strings and calculate
  totals using integer minor units with arbitrary-precision integers. Generate
  UUIDs with the standard library and check uniqueness within the collection.
- **Rationale**: Integer arithmetic avoids floating-point rounding in sums; strings
  preserve exact JSON values and UUIDs avoid dependence on record order.
- **Alternatives considered**: Binary floating point can produce incorrect totals;
  sequential IDs require additional state and can be reused after deletion.

## Storage and failure handling

- **Decision**: Load and validate the entire collection before enabling mutations.
  At startup, a missing file denotes an empty first-use collection. Reject malformed,
  invalid, or unreadable existing files and prevent writes. For each change, prepare
  a complete new collection, write it to a temporary file in the same directory,
  flush and close it, then replace the target with `os.replace`. Publish the updated
  collection only after replacement succeeds. Report failures and clean up temporary
  files when possible.
- **Rationale**: Validating before writes and replacing rather than truncating the
  original protects existing data on validation, read, and ordinary write failures.
  A same-directory temporary file keeps replacement on the same filesystem.
- **Alternatives considered**: Directly overwriting the target risks truncating
  saved data; silently resetting invalid data violates the constitution.
- **Boundary**: Startup cannot distinguish first use from a file removed outside
  the application. This single-user design does not promise concurrent-writer
  coordination or recovery from every power-loss scenario.

## Privacy

- **Decision**: As clarified by the user during planning, do not add application
  password protection or encryption. Store ordinary readable JSON locally.
- **Rationale**: The user explicitly requested no protection; this keeps the first
  version minimal. Document that anyone with file access can read the records.
- **Alternatives considered**: Password-protected or encrypted storage adds a
  different security and recovery design and was not selected.

## Testing

- **Decision**: Use `unittest` and temporary directories for automated headless
  validation, storage round trips, corruption and failed writes; supplement with
  manual desktop acceptance checks.
- **Rationale**: Standard-library testing meets the dependency and headless
  constraints while covering user-visible flows.
- **Alternatives considered**: A third-party testing framework or GUI automation
  dependency is unnecessary for the requested initial scope.
