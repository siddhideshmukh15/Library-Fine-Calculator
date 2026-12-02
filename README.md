# Library Fine Management System

## Description
A Python-based application to calculate library fines, manage student records, track payments, and organize fine details.

## Features
- Enter student and book details.
- Calculate fines based on late days.
- View all fine records.
- Pay pending fines.
- Search students by name.
- Delete fine records.
- View total, paid, and pending fine amounts.
- View paid and unpaid records.
- Update unpaid records.
- Sort records by highest fine.
- Count total book records.
- Menu-driven interface.

## Fine Calculation Rules
- 0 days: No fine
- 1–5 days: ₹2 per day
- 6–10 days: ₹5 per additional day after the first 5 days.
- Above 10 days: ₹10 per additional day after the first 10 days.

## Technologies Used
- Python 3
- VS Code

## Concepts Learned
- Variables and data types
- Lists and nested lists
- While loops and for loops
- Conditional statements
- User input
- List methods (`append()`, `pop()` and `sort()`)
- List indexing
- `enumerate()` function
- String methods (`lower()`)
- Lambda functions
- Arithmetic operators

 ## Return Book Feature

- Allows users to mark a book as returned using its Record ID.
- Checks whether the book has already been returned.
- Prevents duplicate return entries.
- Displays a confirmation message after successful return.
- Tracks returned and not returned books.

### Concepts Learned
- Conditional statements (`if-else`)
- For loops
- List indexing
- Updating list elements
- User input and validation

## Future Improvements
- Store records permanently.
- Add book return dates.
- Generate fine receipts.
- Maintain payment history.
- Create a graphical user interface.

## Author
**Siddhi Deshmukh**
