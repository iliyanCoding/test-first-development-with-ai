"""Unit tests for library.py (CS2513 Assignment 2).

Part 1: write your tests here, working only from the requirements document.
There is no library.py yet, so running this file will fail with an import
error until Part 2. That is expected.

Run with:  python -m unittest -v test_library
"""

import unittest

from library import LoanError, LibraryItem, Book, DVD


class TestBook(unittest.TestCase):
    def setUp(self):
        # A valid Book, created fresh before every test in this class.
        self.book = Book("100", "Brave New World", "Aldous Huxley")

    # Worked example. Covers R4: is_on_loan is False when an item is created.
    def test_new_book_is_not_on_loan(self):
        self.assertFalse(self.book.is_on_loan)

    def fine_after(self, days_on_loan):
        self.book.borrow(10)
        return self.book.return_item(10 + days_on_loan)

    # R8
    def test_book_inherits_from_library_item(self):
        self.assertTrue(issubclass(Book, LibraryItem))

    def test_non_string_author_raises_type_error(self):
        with self.assertRaises(TypeError):
            Book("100", "Brave New World", 1882)

    def test_empty_author_raises_value_error(self):
        with self.assertRaises(ValueError):
            Book("100", "Brave New World", "")

    # R9
    def test_book_returned_after_14_days_has_no_fine(self):
        self.assertEqual(self.fine_after(14), 0.0)

    def test_book_returned_one_day_late_is_fined_20_cent(self):
        self.assertEqual(self.fine_after(15), 0.20)

    def test_book_returned_24_days_late_is_fined_4_80_just_below_cap(self):
        self.assertEqual(self.fine_after(38), 4.80)

    def test_book_returned_25_days_late_is_fined_cap_of_5_00(self):
        self.assertEqual(self.fine_after(39), 5.00)


class TestLoanError(unittest.TestCase):
    def test_loan_error_inherits_from_exception(self):
        self.assertTrue(issubclass(LoanError, Exception))


class TestLibraryItem(unittest.TestCase):
    def setUp(self):
        self.item = LibraryItem("27", "Map")

    # R2
    def test_valid_item_stores_id_and_title(self):
        self.assertEqual((self.item.item_id, self.item.title), ("27", "Map"))

    def test_non_string_item_id_raises_type_error(self):
        with self.assertRaises(TypeError):
            LibraryItem(17, "Map")

    def test_non_string_title_raises_type_error(self):
        with self.assertRaises(TypeError):
            LibraryItem("27", None)

    def test_empty_item_id_raises_value_error(self):
        with self.assertRaises(ValueError):
            LibraryItem("", "Map")

    def test_all_space_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            LibraryItem("27", "   ")

    # R3
    def test_item_id_is_read_only(self):
        with self.assertRaises(AttributeError):
            self.item.item_id = "28"

    def test_title_setter_non_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.item.title = 123

    def test_title_setter_empty_string_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.item.title = ""

    # R4
    def test_new_item_is_not_on_loan(self):
        self.assertFalse(self.item.is_on_loan)

    def test_is_on_loan_is_read_only(self):
        with self.assertRaises(AttributeError):
            self.item.is_on_loan = True


class TestBorrowAndReturn(unittest.TestCase):
    """R5, R6, R7"""

    def setUp(self):
        self.book = Book("100", "Brave New World", "Aldous Huxley")

    # R5
    def test_borrow_on_day_1_puts_item_on_loan(self):
        self.book.borrow(1)
        self.assertTrue(self.book.is_on_loan)

    def test_borrow_on_day_0_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.book.borrow(0)

    def test_borrow_float_day_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.book.borrow(3.0)

    def test_borrow_item_already_on_loan_raises_loan_error(self):
        self.book.borrow(1)
        with self.assertRaises(LoanError):
            self.book.borrow(2)

    # R6
    def test_return_ends_loan(self):
        self.book.borrow(1)
        self.book.return_item(5)
        self.assertFalse(self.book.is_on_loan)

    def test_return_fine_is_a_float(self):
        self.book.borrow(1)
        self.assertIsInstance(self.book.return_item(5), float)

    def test_return_item_not_on_loan_raises_loan_error(self):
        with self.assertRaises(LoanError):
            self.book.return_item(5)

    def test_return_day_before_borrow_day_raises_value_error(self):
        self.book.borrow(10)
        with self.assertRaises(ValueError):
            self.book.return_item(9)

    def test_return_float_day_raises_type_error(self):
        self.book.borrow(1)
        with self.assertRaises(TypeError):
            self.book.return_item(5.0)

    # R7
    def test_return_on_borrow_day_gives_zero_fine(self):
        self.book.borrow(10)
        self.assertEqual(self.book.return_item(10), 0.0)


class TestDVD(unittest.TestCase):
    """R10, R11"""

    def setUp(self):
        self.dvd = DVD("200", "Nu, Pogodi", 112)

    def fine_after(self, days_on_loan):
        self.dvd.borrow(10)
        return self.dvd.return_item(10 + days_on_loan)

    # R10
    def test_dvd_inherits_from_library_item(self):
        self.assertTrue(issubclass(DVD, LibraryItem))

    def test_runtime_0_raises_value_error(self):
        with self.assertRaises(ValueError):
            DVD("200", "Nu, Pogodi", 0)

    def test_runtime_1_is_accepted(self):
        self.assertEqual(DVD("200", "Nu, Pogodi", 1).runtime, 1)

    def test_runtime_600_is_accepted(self):
        self.assertEqual(DVD("200", "Nu, Pogodi", 600).runtime, 600)

    def test_runtime_601_raises_value_error(self):
        with self.assertRaises(ValueError):
            DVD("200", "Nu, Pogodi", 601)

    def test_float_runtime_raises_type_error(self):
        with self.assertRaises(TypeError):
            DVD("200", "Nu, Pogodi", 112.0)

    # R11
    def test_dvd_returned_after_7_days_has_no_fine(self):
        self.assertEqual(self.fine_after(7), 0.0)

    def test_dvd_returned_one_day_late_is_fined_1_00(self):
        self.assertEqual(self.fine_after(8), 1.00)

    def test_dvd_returned_9_days_late_is_fined_9_00_just_below_cap(self):
        self.assertEqual(self.fine_after(16), 9.00)

    def test_dvd_returned_10_days_late_is_fined_cap_of_10_00(self):
        self.assertEqual(self.fine_after(17), 10.00)


class TestStr(unittest.TestCase):
    """R12"""

    def setUp(self):
        self.book = Book("100", "Brave New World", "Aldous Huxley")
        self.dvd = DVD("200", "Nu, Pogodi", 112)

    def test_str_book(self):
        self.assertEqual(str(self.book), "100: Brave New World by Aldous Huxley")

    def test_str_book_on_loan(self):
        self.book.borrow(1)
        self.assertEqual(
            str(self.book), "100: Brave New World by Aldous Huxley [on loan]"
        )

    def test_str_dvd(self):
        self.assertEqual(str(self.dvd), "200: Nu, Pogodi (112 min)")

    def test_str_dvd_on_loan(self):
        self.dvd.borrow(1)
        self.assertEqual(str(self.dvd), "200: Nu, Pogodi (112 min) [on loan]")


class TestRenew(unittest.TestCase):
    """R13 (see assumptions A1-A5 in traceability.md)"""

    def setUp(self):
        self.book = Book("100", "Brave New World", "Aldous Huxley")

    def test_renew_item_not_on_loan_raises_loan_error(self):
        with self.assertRaises(LoanError):
            self.book.renew(5)

    def test_renew_before_borrow_day_raises_value_error(self):
        self.book.borrow(10)
        with self.assertRaises(ValueError):
            self.book.renew(9)

    def test_renewed_book_is_fined_15_days_after_renewal(self):
        self.book.borrow(10)
        self.book.renew(24)
        self.assertEqual(self.book.return_item(39), 0.20)

    def test_renew_overdue_book_raises_loan_error(self):
        self.book.borrow(10)
        with self.assertRaises(LoanError):
            self.book.renew(25)

    def test_third_renewal_raises_loan_error(self):
        self.book.borrow(1)
        self.book.renew(5)
        self.book.renew(10)
        with self.assertRaises(LoanError):
            self.book.renew(15)


if __name__ == "__main__":
    unittest.main()
