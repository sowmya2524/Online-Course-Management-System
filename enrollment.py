import sqlite3

# Enroll Student
def enroll_student():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    email = input("Enter Student Email: ")
    course_name = input("Enter Course Name: ")

    cursor.execute("SELECT id FROM students WHERE email=?", (email,))
    student = cursor.fetchone()

    cursor.execute("SELECT id FROM courses WHERE course_name=?", (course_name,))
    course = cursor.fetchone()

    if student and course:
        cursor.execute(
            "INSERT INTO enrollments(student_id, course_id) VALUES (?, ?)",
            (student[0], course[0])
        )
        conn.commit()
        print("\nStudent Enrolled Successfully!")
    else:
        print("\nStudent or Course Not Found!")

    conn.close()


# View Enrollments
def view_enrollments():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT students.name,
               students.email,
               courses.course_name
        FROM enrollments
        JOIN students ON enrollments.student_id = students.id
        JOIN courses ON enrollments.course_id = courses.id
    """)

    rows = cursor.fetchall()

    if not rows:
        print("\nNo Enrollments Found!")
    else:
        print("\n========== Enrollment List ==========")
        print("Name\tEmail\tCourse")
        print("-" * 60)

        for row in rows:
            print(f"{row[0]}\t{row[1]}\t{row[2]}")

    conn.close()


# Delete Enrollment
def delete_enrollment():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    email = input("Enter Student Email: ")
    course_name = input("Enter Course Name: ")

    cursor.execute("SELECT id FROM students WHERE email=?", (email,))
    student = cursor.fetchone()

    cursor.execute("SELECT id FROM courses WHERE course_name=?", (course_name,))
    course = cursor.fetchone()

    if student and course:
        cursor.execute(
            "DELETE FROM enrollments WHERE student_id=? AND course_id=?",
            (student[0], course[0])
        )
        conn.commit()
        print("\nEnrollment Deleted Successfully!")
    else:
        print("\nStudent or Course Not Found!")

    conn.close()