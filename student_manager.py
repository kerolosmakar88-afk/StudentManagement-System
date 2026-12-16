"""Simple command-line Student Management System."""

def add_student(students, student_id, name, age, department):
    student_id = str(student_id).strip()
    name = str(name).strip()
    department = str(department).strip()

    if not student_id:
        raise ValueError("Student ID cannot be empty.")
    if not name:
        raise ValueError("Student name cannot be empty.")
    if not department:
        raise ValueError("Department cannot be empty.")
    if not str(age).isdigit() or int(age) <= 0:
        raise ValueError("Age must be a positive number.")
    if student_id in students:
        raise ValueError("A student with this ID already exists.")

    students[student_id] = {
        "name": name,
        "age": int(age),
        "department": department
    }
    return students[student_id]


def list_students(students):
    return list(students.items())


def find_student(students, student_id):
    return students.get(str(student_id).strip())


def remove_student(students, student_id):
    student_id = str(student_id).strip()
    if student_id not in students:
        return False
    del students[student_id]
    return True


def main():
    students = {}
    while True:
        print("\\n--- Student Management System ---")
        print("1. Add student")
        print("2. List students")
        print("3. Search student")
        print("4. Remove student")
        print("5. Count students")
        print("6. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                student_id = input("Student ID: ")
                name = input("Name: ")
                age = input("Age: ")
                department = input("Department: ")
                add_student(students, student_id, name, age, department)
                print("Student added successfully.")
            except ValueError as error:
                print(f"Error: {error}")
        elif choice == "2":
            records = list_students(students)
            if not records:
                print("No students found.")
            for student_id, data in records:
                print(f"{student_id}: {data['name']} | Age: {data['age']} | Department: {data['department']}")
        elif choice == "3":
            student_id = input("Enter student ID: ")
            student = find_student(students, student_id)
            print(student if student else "Student not found.")
        elif choice == "4":
            student_id = input("Enter student ID: ")
            print("Student removed." if remove_student(students, student_id) else "Student not found.")
        elif choice == "5":
            print(f"Total students: {len(students)}")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    main()
