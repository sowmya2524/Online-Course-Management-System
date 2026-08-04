from student import (
    register_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

from course import (
    add_course,
    view_courses,
    search_course,
    update_course,
    delete_course
)

from enrollment import (
    enroll_student,
    view_enrollments,
    delete_enrollment
)

from reports import show_reports

while True:
    print("\n========== ONLINE COURSE MANAGEMENT SYSTEM ==========")
    print("1. Register Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Add Course")
    print("7. View Courses")
    print("8. Search Course")
    print("9. Update Course")
    print("10. Delete Course")
    print("11. Enroll Student")
    print("12. View Enrollments")
    print("13. Delete Enrollment")
    print("14. Show Reports")
    print("15. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        register_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        add_course()

    elif choice == "7":
        view_courses()

    elif choice == "8":
        search_course()

    elif choice == "9":
        update_course()

    elif choice == "10":
        delete_course()

    elif choice == "11":
        enroll_student()

    elif choice == "12":
        view_enrollments()

    elif choice == "13":
        delete_enrollment()

    elif choice == "14":
        show_reports()

    elif choice == "15":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")