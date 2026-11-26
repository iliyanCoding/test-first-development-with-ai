"""Classes for a library that lends out items (books and DVDs).

Days are whole numbers counted from the day the library opened, so day 1
is the first day.
"""


class LoanError(Exception):
    """Raised when a loan operation is not allowed in the item's state."""


def _check_text(value, name):
    """Return value if it is a non-blank string, otherwise raise."""
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string")
    if not value.strip():
        raise ValueError(f"{name} must not be empty")
    return value


def _check_int(value, name, minimum, maximum=None):
    """Return value if it is an int within range, otherwise raise.

    bool is rejected even though it is a subclass of int.
    """
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{name} must be an integer")
    if value < minimum or (maximum is not None and value > maximum):
        raise ValueError(f"{name} is out of range")
    return value


class LibraryItem:
    """A generic lendable library item."""

    LOAN_PERIOD = 14    # days the item may be kept without a fine
    DAILY_FINE = 0.0    # fine per day late
    MAX_FINE = 0.0      # cap on the fine for one loan
    MAX_RENEWALS = 2    # renewals allowed per loan

    def __init__(self, item_id, title):
        self._item_id = _check_text(item_id, "item_id")
        self._title = _check_text(title, "title")
        self._borrow_day = None     # None means the item is not on loan
        self._loan_start = None     # borrow day, or day of latest renewal
        self._renewals = 0

    @property
    def item_id(self):
        return self._item_id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = _check_text(value, "title")

    @property
    def is_on_loan(self):
        return self._borrow_day is not None

    def borrow(self, day):
        """Lend the item out on the given day."""
        _check_int(day, "day", 1)
        if self.is_on_loan:
            raise LoanError("item is already on loan")
        self._borrow_day = day
        self._loan_start = day
        self._renewals = 0

    def renew(self, day):
        """Restart the loan period from the given day."""
        _check_int(day, "day", 1)
        if not self.is_on_loan:
            raise LoanError("item is not on loan")
        if day < self._loan_start:
            raise ValueError("day is before the start of the loan")
        if day - self._loan_start > self.LOAN_PERIOD:
            raise LoanError("an overdue item cannot be renewed")
        if self._renewals >= self.MAX_RENEWALS:
            raise LoanError("item has reached the renewal limit")
        self._loan_start = day
        self._renewals += 1

    def return_item(self, day):
        """End the loan and return the fine, rounded to 2 decimal places."""
        _check_int(day, "day", 1)
        if not self.is_on_loan:
            raise LoanError("item is not on loan")
        if day < self._borrow_day:
            raise ValueError("day is before the borrowing day")
        days_late = day - self._loan_start - self.LOAN_PERIOD
        self._borrow_day = None
        self._loan_start = None
        self._renewals = 0
        if days_late <= 0:
            return 0.0
        return float(round(min(days_late * self.DAILY_FINE, self.MAX_FINE), 2))

    def _description(self):
        return f"{self._item_id}: {self._title}"

    def __str__(self):
        text = self._description()
        if self.is_on_loan:
            text += " [on loan]"
        return text


class Book(LibraryItem):
    """A book: 14-day loan, 0.20 per day late, fine capped at 5.00."""

    LOAN_PERIOD = 14
    DAILY_FINE = 0.20
    MAX_FINE = 5.00

    def __init__(self, item_id, title, author):
        super().__init__(item_id, title)
        self._author = _check_text(author, "author")

    @property
    def author(self):
        return self._author

    def _description(self):
        return f"{super()._description()} by {self._author}"


class DVD(LibraryItem):
    """A DVD: 7-day loan, 1.00 per day late, fine capped at 10.00."""

    LOAN_PERIOD = 7
    DAILY_FINE = 1.00
    MAX_FINE = 10.00

    def __init__(self, item_id, title, runtime):
        super().__init__(item_id, title)
        self._runtime = _check_int(runtime, "runtime", 1, 600)

    @property
    def runtime(self):
        return self._runtime

    def _description(self):
        return f"{super()._description()} ({self._runtime} min)"
