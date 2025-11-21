# Create class Person (name, phno). Create class Dept (name, location). Derive class Employee (designation, Salary) from Person and Dept. Display details of an employee after giving 10% increment to salary.

# Parent class Person
class Person:
    def __init__(self, name, phno):
        self.name = name
        self.phno = phno

# Parent class Dept
class Dept:
    def __init__(self, dept_name, location):
        self.dept_name = dept_name
        self.location = location

# Child class Employee inherits from Person and Dept
class Employee(Person, Dept):
    def __init__(self, name, phno, dept_name, location, designation, salary):
        Person.__init__(self, name, phno)
        Dept.__init__(self, dept_name, location)
        self.designation = designation
        self.salary = salary

    def give_increment(self, percent):
        self.salary += (self.salary * percent / 100)

    def display(self):
        print(f"Name: {self.name}")
        print(f"Phone Number: {self.phno}")
        print(f"Department: {self.dept_name}")
        print(f"Location: {self.location}")
        print(f"Designation: {self.designation}")
        print(f"Salary after increment: {self.salary:.2f}")

name = input("Enter employee name: ")
phno = input("Enter phone number: ")
dept_name = input("Enter department name: ")
location = input("Enter department location: ")
designation = input("Enter designation: ")
salary = float(input("Enter salary: "))

# Employee object
emp = Employee(name, phno, dept_name, location, designation, salary)

# Give 10% increment
emp.give_increment(10)

print("\n--- Employee Details ---")
emp.display()
