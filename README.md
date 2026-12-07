
# Expense Tracker

A simple command-line Expense Tracker built using Python and MySQL.

## Features

- Add new expenses
- View all expenses
- Search expenses by category
- Update existing expenses
- Delete expenses
- Calculate total expenses

## Technologies Used

- Python
- MySQL
- MySQL Connector for Python
- python-dotenv

## Project Structure

ExpenseTracker/
│
├── expense_tracker.py
├── database.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

## Installation and Setup

1. Clone the repository.
2. Install the required packages:

   pip install -r requirements.txt

3. Create the MySQL database by executing database.sql.
4. Create a .env file using .env.example as a template.
5. Enter your MySQL credentials in the .env file.
6. Run the application:

   python expense_tracker.py

## Database

MySQL is used to store expense records permanently.

## Future Improvements

- Monthly expense reports
- Budget tracking
- Expense visualization
- Date-wise filtering
