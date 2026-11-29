import sqlite3


class StudentManager:
    def __init__(self, db_name="student.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS student (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                marks INTEGER NOT NULL
            )
            """
        )
        self.conn.commit()

    def add_student(self, name, marks):
        self.cursor.execute(
            "INSERT INTO student (name, marks) VALUES (?, ?)", (name, marks)
        )
        self.conn.commit()
        print("Student added successfully!")

    def show_student(self):
        self.cursor.execute("SELECT * FROM student")
        rows = self.cursor.fetchall()

        if not rows:
            print("\nNo student records found.")
        else:
            print("\n--- Student List ---")
            for student in rows:
                print(f"ID: {student[0]} | Name: {student[1]} | Marks: {student[2]}")

    def update_student(self, student_id, new_marks):
        self.cursor.execute(
            "UPDATE student SET marks = ? WHERE id = ?", (new_marks, student_id)
        )
        self.conn.commit()
        print("Student updated successfully!")

    def delete_student(self, student_id):
        self.cursor.execute("DELETE FROM student WHERE id = ?", (student_id,))
        self.conn.commit()
        print("Student deleted successfully!")

    def close(self):
        self.conn.close()


def menu():
    manager = StudentManager()

    while True:
        print("\n" + "=" * 40)
        print("   STUDENT MANAGEMENT SYSTEM (SQLite)")
        print("=" * 40)
        print("  1. Add Student")
        print("  2. Show All Students")
        print("  3. Update Student")
        print("  4. Delete Student")
        print("  5. Exit")
        print("-" * 40)

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            name = input("Enter Student Name: ")
            marks = int(input("Enter Student Marks: "))
            manager.add_student(name, marks)

        elif choice == "2":
            manager.show_student()

        elif choice == "3":
            student_id = int(input("Enter Student ID to update: "))
            new_marks = int(input("Enter New Marks: "))
            manager.update_student(student_id, new_marks)

        elif choice == "4":
            student_id = int(input("Enter Student ID to delete: "))
            manager.delete_student(student_id)

        elif choice == "5":
            print("Exiting the system. Goodbye!")
            manager.close()
            break

        else:
            print("Invalid choice ! Please try again.")


if __name__ == "__main__":
    menu()