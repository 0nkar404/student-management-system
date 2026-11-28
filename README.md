# Student Management System

A Python-based application for managing student records using an SQLite database.

## Features

- Add new student records.
- View all student records.
- Update student marks using Student ID.
- Delete student records using Student ID.
- Automatically generate unique student IDs.
- Store student information in an SQLite database.

## Technologies Used

- Python
- SQLite3
- SQL
- Functions
- CRUD Operations

## Database Structure

**Table:** `student`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary Key (Auto Increment) |
| name | TEXT | Student Name |
| marks | INTEGER | Student Marks |

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/0nkar404/student-management-system
   ```

2. Open the project folder.

3. Run the Python file:

   ```bash
   python main.py
   ```

## Database

The application uses SQLite to store student records in `student.db`. The database and student table are automatically created when the program runs for the first time.
