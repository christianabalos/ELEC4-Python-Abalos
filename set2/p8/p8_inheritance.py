# Name: Abalos, Christian James S.
# Section: IV-BSIT-C
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"I am {self.name}, {self.age} years old.")


# Child class: Student
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    # Override the introduce method
    def introduce(self):
        print(f"Student: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")


# Child class: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override the introduce method
    def introduce(self):
        print(f"Teacher: {self.name}")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")


def main():
    print("===== INHERITANCE AND POLYMORPHISM =====")
    print("Name: Abalos, Christian James S.\n")

    # Create objects from different classes
    people = [
        Person("Reiji Reyes", 22),
        Student("Marida Cruz", 21, "BSIT"),
        Teacher("Maria Santos", 35, "Python Programming")
    ]

    # Demonstrate polymorphism
    for person in people:
        person.introduce()
        print("---------------------------")


if __name__ == "__main__":
    main()


# Inheritance allows Student and Teacher to reuse the
# attributes and methods of the Person class.
# The super() function calls the parent constructor.
# Polymorphism allows different objects to use the same
# introduce() method but produce different outputs.
