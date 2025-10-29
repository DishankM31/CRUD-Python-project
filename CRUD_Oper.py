import sqlite3

# ---------- DATABASE SETUP ----------
def create_table():
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            course TEXT
        )
    ''')
    conn.commit()
    conn.close()

# ---------- CREATE ----------
def add_student(name, age, course):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()
    cur.execute('INSERT INTO students (name, age, course) VALUES (?, ?, ?)', (name, age, course))
    conn.commit()
    conn.close()
    print("✅ Student added successfully!\n")

# ---------- READ ----------
def view_students():
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()
    cur.execute('SELECT * FROM students')
    data = cur.fetchall()
    conn.close()

    print("\n📋 STUDENT RECORDS:")
    if not data:
        print("No records found!\n")
    else:
        for row in data:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}")
        print()

# ---------- UPDATE ----------
def update_student(student_id, new_name, new_age, new_course):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()
    cur.execute('UPDATE students SET name=?, age=?, course=? WHERE id=?', (new_name, new_age, new_course, student_id))
    conn.commit()
    conn.close()
    print("✏️ Student record updated successfully!\n")

# ---------- DELETE ----------
def delete_student(student_id):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()
    cur.execute('DELETE FROM students WHERE id=?', (student_id,))
    conn.commit()
    conn.close()
    print("🗑️ Student deleted successfully!\n")

# ---------- MAIN MENU ----------
def main():
    create_table()

    while True:
        print("========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '1':
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            course = input("Enter Course: ")
            add_student(name, age, course)

        elif choice == '2':
            view_students()

        elif choice == '3':
            view_students()
            student_id = int(input("Enter Student ID to Update: "))
            new_name = input("Enter New Name: ")
            new_age = int(input("Enter New Age: "))
            new_course = input("Enter New Course: ")
            update_student(student_id, new_name, new_age, new_course)

        elif choice == '4':
            view_students()
            student_id = int(input("Enter Student ID to Delete: "))
            delete_student(student_id)

        elif choice == '5':
            print("👋 Exiting program... Goodbye! See you again")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
