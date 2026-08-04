import sqlite3

# Register Student
def register_student():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    name = input("Enter Name: ")
    email = input("Enter Email: ")
    password = input("Enter Password: ")

    try:
        cursor.execute(
            "INSERT INTO students(name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )
        conn.commit()
        print("\nStudent Registered Successfully!")
    except sqlite3.IntegrityError:
        print("\nEmail already exists!")

    conn.close()


# View Students
def view_students():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, email FROM students")
    students = cursor.fetchall()

    if not students:
        print("\nNo Students Found!")
    else:
        print("\n========== Students List ==========")
        print("ID\tName\tEmail")
        print("-" * 40)

        for student in students:
            print(f"{student[0]}\t{student[1]}\t{student[2]}")

    conn.close()


# Search Student
def search_student():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    email = input("Enter Student Email: ")

    cursor.execute(
        "SELECT id, name, email FROM students WHERE email=?",
        (email,)
    )

    student = cursor.fetchone()

    if student:
        print("\n===== Student Details =====")
        print("ID :", student[0])
        print("Name :", student[1])
        print("Email :", student[2])
    else:
        print("\nStudent Not Found!")

    conn.close()


# Update Student
def update_student():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    email = input("Enter Student Email to Update: ")

    cursor.execute("SELECT * FROM students WHERE email=?", (email,))
    student = cursor.fetchone()

    if student:
        new_name = input("Enter New Name: ")
        new_password = input("Enter New Password: ")

        cursor.execute(
            "UPDATE students SET name=?, password=? WHERE email=?",
            (new_name, new_password, email)
        )

        conn.commit()
        print("\nStudent Updated Successfully!")
    else:
        print("\nStudent Not Found!")

    conn.close()


# Delete Student
def delete_student():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    email = input("Enter Student Email to Delete: ")

    cursor.execute("SELECT * FROM students WHERE email=?", (email,))
    student = cursor.fetchone()

    if student:
        cursor.execute("DELETE FROM students WHERE email=?", (email,))
        conn.commit()
        print("\nStudent Deleted Successfully!")
    else:
        print("\nStudent Not Found!")

    conn.close()