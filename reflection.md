# Reflection

Student name: Iliyan Muradilov

Student number: 125707809

## Baseline compared with the final result

The baseline prompt's code passed 0 of my 48 tests; mine passed all 48. The tests couldn't even run, since the baseline code called the base class Item instead of LibraryItem and never defined LoanError. The AI built what it was asked for. The prompt was the difference.

## What the tests caught that reading would miss

Rounding, mainly. A Book returned 24 days late should owe 4.80, but in Python 24 \* 0.2 is 4.800000000000001. Code that multiplies days by the rate looks fine but fails assertEqual. Boundary tests caught off-by-one errors the same way. They also caught my own mistake: the expected string in test_str_book was wrong. I made a typo.

## Hardest requirements and R13

R6 packs loan state, day validation, ordering and rounding into one sentence, so I gave each rule its own test. R13 says almost nothing, so I decided: renew(day) restarts the loan period, overdue items can't be renewed, each loan allows two renewals, and renewing an item not on loan raises LoanError.

## Comparison with the lab

In the lab I had no tests, so reading the output was my only check. This time "correct" was defined before any code existed, and one command checked it in seconds. I'd rather put effort into a precise spec than into rounds of vague prompts.

## Where the AI's code differed from mine

It was tidier than mine: shared class constants mean Book and DVD don't repeat the fine logic. It also rejects True and False as days, since bool is a subclass of int. I wouldn't have thought of that, and no test checks it.
