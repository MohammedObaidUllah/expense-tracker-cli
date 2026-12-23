# Expense Tracker CLI

A command-line expense management application built using Python. It allows users to record expenses, view spending history, calculate total expenditure and generate category-wise spending summaries.

## Features

- Add expenses with unique IDs and automatic dates.
- View all recorded expenses.
- Calculate total expenditure.
- Generate category-wise expenditure summaries.
- Persist expense records using JSON storage.
- Validate user inputs.
- Handle missing files and malformed JSON gracefully.

## Technologies Used

- Python 3.12+
- JSON
- Python standard library: datetime, math and json

## Getting Started

Clone the repository or download the source code.

Navigate to the project directory and run:

```bash
python main.py
```

No external dependencies are required.

## Example

```text
========== EXPENSE TRACKER ==========

1. Add expense
2. View all expenses
3. View total expenses
4. View category summary
5. Exit
```

## Project Structure

```text
expense-tracker/
├── main.py
├── README.md
└── .gitignore
```

The expenses.json file is automatically created when expenses are saved.

## Concepts Applied

- Python functions
- Lists and dictionaries
- Generator expressions
- File handling
- JSON serialization and deserialization
- Exception handling and propagation
- Input validation
- Separation of concerns
- Dictionary-based aggregation

## Future Improvements

- Edit and delete expenses.
- Filter expenses by date and category.
- Monthly spending reports.
- Automated unit tests.
- SQLite database integration.
- REST API and web interface.

## Author

Mohammed Obaidullah