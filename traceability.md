# Traceability table

Student name: Iliyan Muradilov

Student number: 125707809

List the names of every test that checks each requirement. Every requirement must have at least one test.

| Requirement | Tests |
| --- | --- |
| R1 | test_loan_error_inherits_from_exception |
| R2 | test_valid_item_stores_id_and_title, test_non_string_item_id_raises_type_error, test_non_string_title_raises_type_error, test_empty_item_id_raises_value_error, test_all_space_title_raises_value_error |
| R3 | test_item_id_is_read_only, test_title_setter_non_string_raises_type_error, test_title_setter_empty_string_raises_value_error |
| R4 | test_new_item_is_not_on_loan, test_is_on_loan_is_read_only |
| R5 | test_borrow_on_day_1_puts_item_on_loan, test_borrow_on_day_0_raises_value_error, test_borrow_float_day_raises_type_error, test_borrow_item_already_on_loan_raises_loan_error |
| R6 | test_return_ends_loan, test_return_fine_is_a_float, test_return_item_not_on_loan_raises_loan_error, test_return_day_before_borrow_day_raises_value_error, test_return_float_day_raises_type_error, test_book_returned_24_days_late_is_fined_4_80_just_below_cap (rounding to 2 decimal places) |
| R7 | test_return_on_borrow_day_gives_zero_fine, test_book_returned_after_14_days_has_no_fine, test_dvd_returned_after_7_days_has_no_fine |
| R8 | test_book_inherits_from_library_item, test_non_string_author_raises_type_error, test_empty_author_raises_value_error |
| R9 | test_book_returned_after_14_days_has_no_fine, test_book_returned_one_day_late_is_fined_20_cent, test_book_returned_24_days_late_is_fined_4_80_just_below_cap, test_book_returned_25_days_late_is_fined_cap_of_5_00 |
| R10 | test_dvd_inherits_from_library_item, test_runtime_0_raises_value_error, test_runtime_1_is_accepted, test_runtime_600_is_accepted, test_runtime_601_raises_value_error, test_float_runtime_raises_type_error |
| R11 | test_dvd_returned_after_7_days_has_no_fine, test_dvd_returned_one_day_late_is_fined_1_00, test_dvd_returned_9_days_late_is_fined_9_00_just_below_cap, test_dvd_returned_10_days_late_is_fined_cap_of_10_00 |
| R12 | test_str_book, test_str_book_on_loan, test_str_dvd, test_str_dvd_on_loan |
| R13 | test_renew_item_not_on_loan_raises_loan_error, test_renew_before_borrow_day_raises_value_error, test_renewed_book_is_fined_15_days_after_renewal, test_renew_overdue_book_raises_loan_error, test_third_renewal_raises_loan_error |

## Assumptions for R13 (renewal)

State each decision you made about renewal, and the tests that check it.

Renewal is a method renew(day), where day is a day number like in borrow(day).

| Assumption | Tests |
| --- | --- |
| A1: Renewing an item that is not on loan raises LoanError. | test_renew_item_not_on_loan_raises_loan_error |
| A2: Renewing on a day earlier than the borrowing day raises ValueError. | test_renew_before_borrow_day_raises_value_error |
| A3: Renewal restarts the full loan period from the renewal day, so any fine is counted from the renewal day, not the original borrowing day. | test_renewed_book_is_fined_15_days_after_renewal |
| A4: An overdue item cannot be renewed (raises LoanError). Renewing on the last day of the loan period is still allowed. | test_renew_overdue_book_raises_loan_error, test_renewed_book_is_fined_15_days_after_renewal |
| A5: An item can be renewed at most 2 times per loan. A third renewal raises LoanError. | test_third_renewal_raises_loan_error |
