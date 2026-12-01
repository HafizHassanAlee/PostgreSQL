from database import Base, engine
from operations import create_student, get_all_students

# Create tables if missing
Base.metadata.create_all(bind=engine)

# CREATE
create_student(
    "Hassan Ali",
    "CS001",
    18,
    "Computer Science",
    3.75
)

# READ
students = get_all_students()

print("\nAll Students:")

for student in students:
    print(
        student.id,
        student.full_name,
        student.roll_no,
        student.department,
        student.gpa
    )