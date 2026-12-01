
from sqlalchemy import select

from database import SessionLocal
from models import Student


# CREATE
def create_student(full_name, roll_no, age, department, gpa=0.0):

    session = SessionLocal()

    try:
        student = Student(
            full_name=full_name,
            roll_no=roll_no,
            age=age,
            department=department,
            gpa=gpa
        )

        session.add(student)
        session.commit()
        session.refresh(student)

        print(f"Student {full_name} created successfully!")
        return student

    except Exception as error:
        session.rollback()
        print("Creation failed:", error)

    finally:
        session.close()


# READ ALL
def get_all_students():

    session = SessionLocal()

    try:
        statement = select(Student)
        students = session.scalars(statement).all()

        return students

    except Exception as error:
        print("Retrieval failed:", error)
        return []

    finally:
        session.close()


# READ ONE
def get_student_by_roll(roll_no):

    session = SessionLocal()

    try:
        statement = select(Student).where(
            Student.roll_no == roll_no
        )

        student = session.scalars(statement).first()

        return student

    except Exception as error:
        print("Search failed:", error)
        return None

    finally:
        session.close()


# UPDATE
def update_student_department(roll_no, new_department):

    session = SessionLocal()

    try:
        statement = select(Student).where(
            Student.roll_no == roll_no
        )

        student = session.scalars(statement).first()

        if student:
            student.department = new_department

            session.commit()

            print("Student updated successfully!")

        else:
            print("Student not found.")

    except Exception as error:
        session.rollback()
        print("Update failed:", error)

    finally:
        session.close()


# DELETE
def delete_student(roll_no):

    session = SessionLocal()

    try:
        statement = select(Student).where(
            Student.roll_no == roll_no
        )

        student = session.scalars(statement).first()

        if student:
            session.delete(student)
            session.commit()

            print("Student deleted successfully!")

        else:
            print("Student not found.")

    except Exception as error:
        session.rollback()
        print("Deletion failed:", error)

    finally:
        session.close()
