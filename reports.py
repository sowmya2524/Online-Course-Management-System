import sqlite3

def show_reports():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    # Total Students
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    # Total Courses
    cursor.execute("SELECT COUNT(*) FROM courses")
    total_courses = cursor.fetchone()[0]

    # Total Enrollments
    cursor.execute("SELECT COUNT(*) FROM enrollments")
    total_enrollments = cursor.fetchone()[0]

    print("\n========== PROJECT REPORT ==========")
    print(f"Total Students    : {total_students}")
    print(f"Total Courses     : {total_courses}")
    print(f"Total Enrollments : {total_enrollments}")

    conn.close()