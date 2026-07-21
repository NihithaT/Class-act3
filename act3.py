# Create Student Class
class Student:
    # Special Method to initialize objects
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    # Custom method

    def intro(self):
        print("Welcome to Student Info Section")

    def details(self):
        print(f"My name is {self.name} and i am in {self.grade}th grade")

s1 = Student("Jhon", "8th")
s2 = Student("David", "10th")

s1.intro()
s1.details()

s2.intro()
s2.details()