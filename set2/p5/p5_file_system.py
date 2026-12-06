
# Name: Abalos, Christian James S.
# Section: IV-BSIT-C
# Activity: P5 - Student Information File System
# Date: December 6, 2026

from pathlib import Path
import csv

FILE_NAME = Path(__file__).with_name("students.txt")


# Load existing student records
def load_students():
    try:
        with open(FILE_NAME, "r", encoding="utf-8", newline="") as file:
            return list(csv.reader(file))
    except FileNotFoundError:
        return []


# Save student records to the file
def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8", newline="") as file:
        csv.writer(file).writerows(students)


# Find a student using an ID
def find_student(students, student_id):
    for student in students:
        if student[0] == student_id:
            return student
    return None


# Accept and validate the general average
def enter_average():
    while True:
        try:
            average = float(input("General Average: "))

            if 0 <= average <= 100:
                return str(average)

            print("Average must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Enter a number.")


# Add a student record
def add_student(students):
    student_id = input("Student ID: ").strip()

    if find_student(students, student_id):
        print("Student ID already exists!")
        return

    name = input("Full Name: ")
    section = input("Course/Section: ")
    average = enter_average()

    students.append([student_id, name, section, average])
    save_students(students)

    print("Student saved successfully!")


# Display all student records
def display_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Course/Section: {student[2]}")
        print(f"General Average: {student[3]}")
        print("---------------------------")

    print(f"Total Students: {len(students)}")


# Search for a student
def search_student(students):
    student_id = input("Enter Student ID: ").strip()
    student = find_student(students, student_id)

    if student:
        display_students([student])
    else:
        print("Student not found!")


# Update student information
def update_student(students):
    student_id = input("Enter Student ID: ").strip()
    student = find_student(students, student_id)

    if student:
        student[1] = input("New Full Name: ")
        student[2] = input("New Course/Section: ")
        student[3] = enter_average()

        save_students(students)
        print("Student updated successfully!")
    else:
        print("Student not found!")


# Main menu
def main():
    students = load_students()

    while True:
        print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
        print("Name: Abalos, Christian James S.")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
