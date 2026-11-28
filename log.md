# Prompt log

Student name: Iliyan Muradilov

Student number: 125707809

## Tools

AI tool and model used: Claude Code (Opus 5.5)

AI help with drafting tests in Part 1 (which tests, and what you changed), or "None": I wrote about half of the test cases myself, mainly the lower-boundary and invalid-input tests. I then told Claude Code to write the upper-boundary ones, based on the tests I had already written. No implementation code existed at that point. I replaced the example data with my own (Brave New World by Aldous Huxley, the DVD Nu, Pogodi, the item "Map", and my own IDs). Claude Code then reviewed the finished tests against the requirements and found a mistake I had made in the expected string of test_str_book, which I fixed.

## Step 1: Baseline

Tests passing with the baseline prompt: **0 of 48**

Observations: The import fails straight away because LoanError and LibraryItem don't exist. The AI called the base class Item instead. It also went with check_out/check_in taking datetime.date objects, when it should have been borrow/return_item with day numbers, and it stores DVD length in hours rather than runtime in minutes. On top of that, fines have no cap, there are no exceptions anywhere, and there's a display() method where str should be.

## Step 2: Iterations

Copy this block for each iteration.

### Iteration 1

Prompt, in full:

```
I have attached test_library.py, a unittest suite. Treat it as the specification.

Write library.py so that every test in test_library.py passes when run with:
    python -m unittest -v test_library

Rules:
- Do not modify, remove or skip any test.
- Read every test carefully, including expected exception types, boundary values,
  exact str() output and float rounding.
- Put everything in a single module, library.py, defining LoanError, LibraryItem,
  Book and DVD. Use no imports.
- Follow PEP 8 and store data in protected attributes (e.g. self._title), exposed
  through properties where the tests need them.

Requirements, for context:
Days are whole numbers counted from the day the library opened, so day 1 is the
first day and no dates or imports are needed.

R1  LoanError is an exception class that inherits from Exception.
R2  LibraryItem(item_id, title) creates an item. Both arguments must be strings:
    any other type raises TypeError, and an empty or all-space string raises
    ValueError.
R3  item_id is a read-only property. title is a property whose setter applies the
    same validation as the constructor.
R4  is_on_loan is a read-only property that is False when an item is created.
R5  borrow(day) lends the item. day must be an integer (TypeError otherwise) of 1
    or more (ValueError otherwise). Borrowing an item already on loan raises
    LoanError.
R6  return_item(day) ends the loan and returns the fine as a float rounded to 2
    decimal places. Returning an item not on loan raises LoanError. day follows
    the R5 rules, and a day earlier than the borrowing day raises ValueError.
R7  Days on loan = return day minus borrowing day. No fine is due if the days on
    loan do not exceed the item's loan period.
R8  Book(item_id, title, author) inherits from LibraryItem. author follows the R2
    rules for strings.
R9  A Book's loan period is 14 days. Each day late costs 0.20, and the fine is
    capped at 5.00.
R10 DVD(item_id, title, runtime) inherits from LibraryItem. runtime is in minutes:
    it must be an integer (TypeError otherwise) from 1 to 600 inclusive
    (ValueError otherwise).
R11 A DVD's loan period is 7 days. Each day late costs 1.00, and the fine is
    capped at 10.00.
R12 str() of a Book gives "B-17: Dubliners by James Joyce" and of a DVD gives
    "D-04: Brooklyn (112 min)". If the item is on loan, " [on loan]" is added to
    the end.
R13 A borrower may renew an item that is on loan.

R13 is open-ended in the requirements. My tests follow these assumptions.
Renewal is a method renew(day), where day is a day number like in borrow(day).
A1 Renewing an item that is not on loan raises LoanError.
A2 Renewing on a day earlier than the borrowing day raises ValueError.
A3 Renewal restarts the full loan period from the renewal day, so any fine is
   counted from the renewal day, not the original borrowing day.
A4 An overdue item cannot be renewed (raises LoanError). Renewing on the last day
   of the loan period is still allowed.
A5 An item can be renewed at most 2 times per loan. A third renewal raises
   LoanError.
```

Tests passing afterwards: **48 of 48**

What you will change in the next prompt, and why: I will not change anything in the next prompt since all the tests passed from the first time with a well written prompt i took my time to write. What I realised from using AI is that it is much better to spend some time on constructing one well written prompt that will do most of the job if not all of it, instead of iterating over and over with vague messages.

## Changes to my tests after Part 1

List each change and the reason, or write "None". NONE

## Continuous integration (optional)

Repository link or screenshot of a passing run: <https://github.com/iliyanCoding/test-first-development-with-ai>
Passing run: <https://github.com/iliyanCoding/test-first-development-with-ai/actions/runs/46172823200>
(The workflow file was not on Canvas so I added my own)

## Declaration

I wrote and reviewed the tests in test_library.py before generating any implementation. AI assistance with the tests, if any, is listed in this log. Every prompt I used in Part 2 is recorded here in full. Any change to my tests after Part 1 is listed with its reason.

Signed: Iliyan Muradilov

Date: 26.11.2026
