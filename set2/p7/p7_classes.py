# Name: Abalos, Christian James S.
# Section: IV-BSIT-C
# Activity: P7 - Student Management System with Classes
# Date: December 6, 2026


# Student class
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    # Read the private grade
    def get_grade(self):
        return self.__grade

    # Update the grade with validation
    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade! Must be between 0 and 100.")
        return False

    # Update student information
    def update_info(self, name, grade):
        if self.set_grade(grade):
            self.name = name
            print("Student updated successfully!")

    # Display student information
    def display(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Grade: {self.get_grade()}")
        print("---------------------------")


# Subject class
class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(f"Subject: {self.code} - {self.title}")


# Section class
class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"Section: {self.name}")
        self.subject.display()
        print("---------------------------")

        for student in self.students:
            student.display()

        print(f"Total Students: {len(self.students)}")


def main():
    print("===== STUDENT MANAGEMENT SYSTEM =====")
    print("Name: Abalos, Christian James S.\n")

    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT-C", subject)

    # Create three student objects
    student1 = Student("001", "Marida Cruz", 92)
    student2 = Student("002", "Tiffanie Elina", 90)
    student3 = Student("003", "Reiji Reyes", 85)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Update one student
    print("===== UPDATE STUDENT =====")
    student3.update_info("Reiji Reyes", 89)

    # Demonstrate grade validation
    print("\n===== INVALID GRADE TEST =====")
    student3.set_grade(110)

    # Display all students
    print("\n===== STUDENT RECORDS =====")
    section.display_students()


if __name__ == "__main__":
    main()
