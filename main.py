import sqlite3

# Initialize Database and Create Table
conn = sqlite3.connect("student.db")
cursor = conn.cursor()
cursor.execute(
    """
CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    marks INTEGER NOT NULL
)
"""
)

# Function to Add a Student
def add_student(name, marks):
    cursor.execute(
        "INSERT INTO student (name, marks) VALUES (?, ?)", (name, marks)
    )
    conn.commit()
    print("Student added successfully!")
    
def show_student():
    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()

    if not rows:
        print("\nNo student records found.")
    else:
        print("\n--- Student List ---")
        for student in rows:
            print(f"ID: {student[0]} | Name: {student[1]} | Marks: {student[2]}")
            

def update_student(student_id, new_marks):
    cursor.execute(
        "UPDATE student SET marks = ? WHERE id = ?", (new_marks, student_id)
    )
    conn.commit()
    print("Student updated successfully!")

def delete_student(student_id):
    cursor.execute("DELETE FROM student WHERE id = ?", (student_id,))
    conn.commit()
    print("Student deleted successfully!")

# Main Menu Loop
def menu():
    while True:
        print(" | Student Management System via SQLite DB |")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            name = input("Enter Student Name: ")
            marks = input("Enter Student Marks: ")
            add_student(name, marks)

        elif choice == "2":
            show_student()

        elif choice == "3":
            student_id = input("Enter Student ID to update: ")
            new_marks = input("Enter New Marks: ")
            update_student(student_id, new_marks)

        elif choice == "4":
            student_id = input("Enter Student ID to delete: ")
            delete_student(student_id)

        elif choice == "5":
            print("Exiting the system. Goodbye!")
            break

        else:
            print("Invalid choice ! Please try again.")

    


if __name__ == "__main__":
    menu()

conn.close()