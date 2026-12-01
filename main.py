
from database import Base, engine
from operations import (
    create_student,
    get_all_students,
    get_student_by_roll,
    update_student_department,
    delete_student
)

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)


# DISPLAY MENU
def display_menu():

    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student Department")
    print("5. Delete Student")
    print("6. Exit")

    print("================================================")


# CREATE
def add_student():

    print("\n--- Add New Student ---")

    name = input("Enter Name: ")
    roll_no = input("Roll No: ")
    age = int(input("Age: "))
    department = input("Department: ")
    gpa = float(input("GPA: "))

    create_student(
        name,
        roll_no,
        age,
        department,
        gpa
    )


# READ ALL
def view_all_students():

    students = get_all_students()

    print("\n--- All Students ---")

    if not students:
        print("No students found.")
        return

    for student in students:

        print("--------------------------------")
        print("ID:", student.id)
        print("Name:", student.full_name)
        print("Roll No:", student.roll_no)
        print("Age:", student.age)
        print("Department:", student.department)
        print("GPA:", student.gpa)


# READ ONE
def search_student():

    print("\n--- Search Student ---")

    roll_no = input("Enter Roll No: ")

    student = get_student_by_roll(roll_no)

    if student:

        print("\nStudent Found!")
        print("ID:", student.id)
        print("Name:", student.full_name)
        print("Roll No:", student.roll_no)
        print("Age:", student.age)
        print("Department:", student.department)
        print("GPA:", student.gpa)

    else:
        print("Student not found.")


# UPDATE
def update_student():

    print("\n--- Update Student Department ---")

    roll_no = input("Enter Student Roll No: ")
    new_department = input("Enter New Department: ")

    update_student_department(
        roll_no,
        new_department
    )


# DELETE
def remove_student():

    print("\n--- Delete Student ---")

    roll_no = input("Enter Student Roll No: ")

    delete_student(roll_no)


# MAIN APPLICATION
while True:

    display_menu()

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_all_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        remove_student()

    elif choice == "6":
        print("\nThank you for using Student Management System!")
        break

    else:
        print("\nInvalid choice! Please select between 1 and 6.")
