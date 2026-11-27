"""Read and safely replace the local JSON expense file."""

import json
import os
import tempfile
from pathlib import Path


class StorageError(Exception):
    """Expense data could not be read, validated, or saved."""


class JsonStorage:
    def __init__(self, path: Path):
        self.path = Path(path)

    def load(self) -> object:
        try:
            with self.path.open("r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return []
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            raise StorageError(f"Cannot read expense data at {self.path}: {error}") from error

    def save(self, records: list[dict[str, str]]) -> None:
        temporary_path = None
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=self.path.parent,
                prefix=".expenses-", suffix=".tmp", delete=False,
            ) as file:
                temporary_path = Path(file.name)
                json.dump(records, file, ensure_ascii=False, indent=2)
                file.write("\n")
                file.flush()
            os.replace(temporary_path, self.path)
        except (OSError, TypeError, ValueError) as error:
            cleanup_error = ""
            if temporary_path is not None:
                try:
                    temporary_path.unlink(missing_ok=True)
                except OSError as cleanup:
                    cleanup_error = f" Temporary file {temporary_path} could not be removed: {cleanup}."
            raise StorageError(f"Cannot save expense data at {self.path}: {error}.{cleanup_error}") from error
