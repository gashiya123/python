#Create class Person (name, roll) and Marks (Maths, Computer). Create class Student from Person and Marks. Display student details and pass/fail, if 50% is needed for a pass.Compare above 2 students based on pass percentage.

class Person:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

class Marks:
    def __init__(self, maths, computer):
        self.maths = maths
        self.computer = computer

class Student(Person, Marks):
    def __init__(self, name, roll, maths, computer, max_marks=100):
        Person.__init__(self, name, roll)
        Marks.__init__(self, maths, computer)
        self.max_marks = max_marks  

    def get_percentage(self):
        total_subjects = 2
        total_marks_obtained = self.maths + self.computer
        total_max_marks = self.max_marks * total_subjects
        return (total_marks_obtained / total_max_marks) * 100

    def display(self):
        percentage = self.get_percentage()
        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll}")
        print(f"Maths: {self.maths}")
        print(f"Computer: {self.computer}")
        print(f"Percentage: {percentage:.2f}%")
        print("Result: Pass" if percentage >= 50 else "Result: Fail")
        print()


# details of 1st student
print("Enter details for Student 1:")
name1 = input("Enter name: ")
roll1 = input("Enter roll number: ")
maths1 = float(input("Enter Maths marks: "))
computer1 = float(input("Enter Computer marks: "))

student1 = Student(name1, roll1, maths1, computer1)

#details of 2nd student
print("\nEnter details for Student 2:")
name2 = input("Enter name: ")
roll2 = input("Enter roll number: ")
maths2 = float(input("Enter Maths marks: "))
computer2 = float(input("Enter Computer marks: "))

student2 = Student(name2, roll2, maths2, computer2)

print("\n--- Student Details ---\n")
student1.display()
student2.display()

# Compare based on percentage
perc1 = student1.get_percentage()
perc2 = student2.get_percentage()

if perc1 > perc2:
    print(f"{student1.name} performed better.")
elif perc2 > perc1:
    print(f"{student2.name} performed better.")
else:
    print("Both students have the same percentage.")
