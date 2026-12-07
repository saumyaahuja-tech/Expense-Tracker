
-- Create database
CREATE DATABASE IF NOT EXISTS expense_tracker;

-- Select database
USE expense_tracker;

-- Create expenses table
CREATE TABLE IF NOT EXISTS expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expense_date DATE NOT NULL,
    category VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    amount DECIMAL(10,2) NOT NULL
);
USE expense_tracker;

SHOW TABLES;

DESCRIBE expenses;