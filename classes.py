# Python Classes Tutorial: Immaculata University Example

# 1. Encapsulation: Using classes to group data and methods

class Person:
    def __init__(self, name, email):
        self.name = name            # public attribute
        self.__email = email        # private attribute (encapsulated)

    def get_email(self):
        return self.__email

    def set_email(self, email):
        self.__email = email

# 2. Inheritance: Creating subclasses from a base class

class Student(Person):
    def __init__(self, name, email, student_id):
        super().__init__(name, email)
        self.student_id = student_id

    def get_role(self):
        return "Student"

class Professor(Person):
    def __init__(self, name, email, department):
        super().__init__(name, email)
        self.department = department

    def get_role(self):
        return "Professor"

# 3. Polymorphism: Using the same method name with different behaviors

def print_role(person):
    print(f"{person.name} is a {person.get_role()} at Immaculata University.")

# Example usage

student = Student("Alice Smith", "alice@immaculata.edu", "S12345")
professor = Professor("Dr. Brown", "brown@immaculata.edu", "Mathematics")

print(student.get_email())           # Encapsulation: accessing private attribute via method
print(professor.get_email())

print_role(student)                  # Polymorphism: get_role() behaves differently
print_role(professor)