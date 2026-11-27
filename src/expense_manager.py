"""Expense validation and management, independent of the desktop interface."""

import re
from dataclasses import asdict, dataclass
from datetime import date as calendar_date
from uuid import UUID, uuid4

from .storage import JsonStorage, StorageError


class ValidationError(ValueError):
    def __init__(self, field: str, message: str):
        self.field = field
        super().__init__(message)


class ExpenseNotFoundError(ValueError):
    """The selected expense no longer exists."""


def _text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(field, f"Enter a {field}.")
    return value.strip()


def _amount(value: object) -> str:
    if not isinstance(value, str):
        raise ValidationError("amount", "Enter a positive amount with at most two decimal places.")
    value = value.strip()
    if not re.fullmatch(r"\+?(?:[0-9]+(?:\.[0-9]{0,2})?|\.[0-9]{1,2})", value):
        raise ValidationError("amount", "Enter a positive amount with at most two decimal places.")
    whole, _, fraction = value.lstrip("+").partition(".")
    whole = whole.lstrip("0") or "0"
    fraction = fraction.ljust(2, "0")
    if whole == "0" and fraction == "00":
        raise ValidationError("amount", "Amount must be greater than zero.")
    return f"{whole}.{fraction}"


def _date(value: object) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValidationError("date", "Enter a valid date in YYYY-MM-DD format.")
    try:
        calendar_date.fromisoformat(value)
    except ValueError as error:
        raise ValidationError("date", "Enter a valid date in YYYY-MM-DD format.") from error
    return value


def _minor_units(amount: str) -> int:
    # Convert in chunks so Python's integer string conversion limit does not truncate valid amounts.
    digits = amount.replace(".", "")
    result = 0
    for start in range(0, len(digits), 9):
        chunk = digits[start:start + 9]
        result = result * (10 ** len(chunk)) + int(chunk)
    return result


def _format_total(minor_units: int) -> str:
    whole, fraction = divmod(minor_units, 100)
    chunks = []
    while whole:
        whole, chunk = divmod(whole, 1_000_000_000)
        chunks.append(chunk)
    if not chunks:
        return f"0.{fraction:02d}"
    digits = str(chunks.pop()) + "".join(f"{chunk:09d}" for chunk in reversed(chunks))
    return f"{digits}.{fraction:02d}"


@dataclass(frozen=True)
class Expense:
    id: str
    name: str
    amount: str
    category: str
    date: str

    @classmethod
    def create(cls, name: str, amount: str, category: str, date: str) -> "Expense":
        return cls(str(uuid4()), _text(name, "name"), _amount(amount),
                   _text(category, "category"), _date(date))

    @classmethod
    def from_record(cls, record: object) -> "Expense":
        if not isinstance(record, dict) or set(record) != {"id", "name", "amount", "category", "date"}:
            raise ValueError("Expense record must contain exactly the required fields.")
        identifier = record["id"]
        if not isinstance(identifier, str):
            raise ValueError("Expense ID must be a UUID string.")
        try:
            UUID(identifier)
        except ValueError as error:
            raise ValueError("Expense ID must be a UUID string.") from error
        return cls(identifier, _text(record["name"], "name"), _amount(record["amount"]),
                   _text(record["category"], "category"), _date(record["date"]))

    def to_record(self) -> dict[str, str]:
        return asdict(self)


class ExpenseManager:
    def __init__(self, storage: JsonStorage):
        self.storage = storage
        records = storage.load()
        if not isinstance(records, list):
            raise StorageError("Expense data must be a list of expenses.")
        try:
            expenses = [Expense.from_record(record) for record in records]
            if len({UUID(expense.id) for expense in expenses}) != len(expenses):
                raise ValueError("Expense IDs must be unique.")
        except (ValueError, TypeError) as error:
            raise StorageError(f"Expense data is invalid: {error}") from error
        self._expenses = expenses

    def list_expenses(self) -> tuple[Expense, ...]:
        return tuple(self._expenses)

    def count(self) -> int:
        return len(self._expenses)

    def total(self) -> str:
        return _format_total(sum(_minor_units(expense.amount) for expense in self._expenses))

    def add(self, name: str, amount: str, category: str, date: str) -> Expense:
        expense = Expense.create(name, amount, category, date)
        existing_ids = {UUID(item.id) for item in self._expenses}
        while UUID(expense.id) in existing_ids:
            expense = Expense.create(name, amount, category, date)
        updated = [*self._expenses, expense]
        self.storage.save([item.to_record() for item in updated])
        self._expenses = updated
        return expense

    def delete(self, identifier: str) -> None:
        if not any(expense.id == identifier for expense in self._expenses):
            raise ExpenseNotFoundError("The selected expense no longer exists.")
        updated = [expense for expense in self._expenses if expense.id != identifier]
        self.storage.save([item.to_record() for item in updated])
        self._expenses = updated
