# FinTrack

## Description
FinTrack is a Python program that helps users keep track of their spending and manage their budgets. Users can add and view transactions, set spending limits, find refunds, search for transactions by date, and export spending reports.

## How to Run
Open the terminal and enter:
python3 main.py

## Menu Options
1. Load transactions
2. View transactions
3. Add transaction
4. Category summary
5. Monthly spending matrix
6. Set budget limit
7. Find refund matches
8. Search by date
9. Export report
10. Save session
11. Load session
12. Quit

## Data Format
MM/DD/YYYY,description,category,amount

Negative amounts represent expenses.
Positive amounts represent income or refunds.

## Python Concepts Used
- Classes and objects
- Lists and dictionaries
- Loops and conditionals
- File reading and writing
- Two-pointer algorithm
- Recursive binary search
- Two-dimensional lists
- Exception handling

## Known Limitations
- Category names are case-sensitive.
- Dates must be entered in the correct format.
- Loading transactions multiple times creates duplicates.
- Refund matches are based on transaction amounts.
- Monthly spending does not separate different years.
- The program uses a terminal-based interface.