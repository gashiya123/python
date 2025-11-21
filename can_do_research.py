#create a class person(name,age) with aconstructor and a methid display(). create a class employee(empid) from person,override display() to include the id. create a derived class faculty(department) from employeee, override display() to include the department. create a seperate class researcher with a method can_do_research() that returns a string indicating the person ca conduct research.create a final class professor which inherits from faculty and researcher.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Employee(Person):
    def __init__(self, name, age, empid):
        super().__init__(name, age)
        self.empid = empid

    def display(self):
        super().display()
        print(f"Employee ID: {self.empid}")


class Faculty(Employee):
    def __init__(self, name, age, empid, department):
        super().__init__(name, age, empid)
        self.department = department

    def display(self):
        super().display()
        print(f"Department: {self.department}")


class Researcher:
    def can_do_research(self):
        return "This person can conduct research."


class Professor(Faculty, Researcher):
    def __init__(self, name, age, empid, department):
        Faculty.__init__(self, name, age, empid, department)

    def display(self):
        super().display()
        print(self.can_do_research())


p1 = Professor("Gashiya Nazrin", 23, "EMP1023", "Computer Science")
p1.display()
