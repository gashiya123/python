#  Create class Person (name, roll) and Marks (Maths, Computer). Create class Student from Person and Marks. Display student details and pass/fail, if 50% is needed for a pass.

# Parent class Person
class Person:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

# Parent class Marks
class Marks:
    def __init__(self, maths, computer):
        self.maths = maths
        self.computer = computer

# Child class Student inherits from Person and Marks
class Student(Person, Marks):
    def __init__(self, name, roll, maths, computer, max_marks=100):
        Person.__init__(self, name, roll)
        Marks.__init__(self, maths, computer)
        self.max_marks = max_marks  

    def display(self):
        total_subjects = 2
        total_marks_obtained = self.maths + self.computer
        total_max_marks = self.max_marks * total_subjects

        percentage = (total_marks_obtained / total_max_marks) * 100

        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll}")
        print(f"Maths: {self.maths}")
        print(f"Computer: {self.computer}")
        print(f"Percentage: {percentage:.2f}%")

        if percentage >= 50:
            print("Result: Pass")
        else:
            print("Result: Fail")


name = input("Enter student name: ")
roll = input("Enter roll number: ")
maths = float(input("Enter Maths marks: "))
computer = float(input("Enter Computer marks: "))

# Student object
s = Student(name, roll, maths, computer)

print("\n--- Student Details ---")
s.display()
