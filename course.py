import sqlite3

# Add Course
def add_course():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    course_name = input("Enter Course Name: ")
    trainer = input("Enter Trainer Name: ")
    duration = input("Enter Course Duration: ")

    cursor.execute(
        "INSERT INTO courses(course_name, trainer, duration) VALUES (?, ?, ?)",
        (course_name, trainer, duration)
    )

    conn.commit()
    conn.close()

    print("\nCourse Added Successfully!")


# View Courses
def view_courses():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM courses")
    courses = cursor.fetchall()

    if not courses:
        print("\nNo Courses Found!")
    else:
        print("\n========== Course List ==========")
        print("ID\tCourse\t\tTrainer\t\tDuration")
        print("-" * 60)

        for course in courses:
            print(f"{course[0]}\t{course[1]}\t\t{course[2]}\t\t{course[3]}")

    conn.close()


# Search Course
def search_course():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    course_name = input("Enter Course Name: ")

    cursor.execute(
        "SELECT * FROM courses WHERE course_name=?",
        (course_name,)
    )

    course = cursor.fetchone()

    if course:
        print("\n===== Course Details =====")
        print("ID :", course[0])
        print("Course :", course[1])
        print("Trainer :", course[2])
        print("Duration :", course[3])
    else:
        print("\nCourse Not Found!")

    conn.close()


# Update Course
def update_course():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    course_name = input("Enter Course Name to Update: ")

    cursor.execute(
        "SELECT * FROM courses WHERE course_name=?",
        (course_name,)
    )

    course = cursor.fetchone()

    if course:
        new_trainer = input("Enter New Trainer: ")
        new_duration = input("Enter New Duration: ")

        cursor.execute(
            "UPDATE courses SET trainer=?, duration=? WHERE course_name=?",
            (new_trainer, new_duration, course_name)
        )

        conn.commit()
        print("\nCourse Updated Successfully!")
    else:
        print("\nCourse Not Found!")

    conn.close()


# Delete Course
def delete_course():
    conn = sqlite3.connect("course.db")
    cursor = conn.cursor()

    course_name = input("Enter Course Name to Delete: ")

    cursor.execute(
        "SELECT * FROM courses WHERE course_name=?",
        (course_name,)
    )

    course = cursor.fetchone()

    if course:
        cursor.execute(
            "DELETE FROM courses WHERE course_name=?",
            (course_name,)
        )

        conn.commit()
        print("\nCourse Deleted Successfully!")
    else:
        print("\nCourse Not Found!")

    conn.close()