#Create class Rectangle (length, breadth). Derive class Cuboid (height) from Rectangle. Compare 2 Cuboid based on volume by overloading '<=' operator.

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

class Cuboid(Rectangle):
    def __init__(self, length, breadth, height):
        super().__init__(length, breadth)
        self.height = height

    def volume(self):
        return self.length * self.breadth * self.height

    # Overload <= operator to compare cuboid volumes
    def __le__(self, other):
        if isinstance(other, Cuboid):
            return self.volume() <= other.volume()
        return NotImplemented

    def display(self):
        print(f"Length: {self.length}, Breadth: {self.breadth}, Height: {self.height}")
        print(f"Volume: {self.volume()}")
        print()

# first cuboid
print("Enter details for Cuboid 1:")
length1 = float(input("Enter length: "))
breadth1 = float(input("Enter breadth: "))
height1 = float(input("Enter height: "))
cuboid1 = Cuboid(length1, breadth1, height1)

# second cuboid
print("\nEnter details for Cuboid 2:")
length2 = float(input("Enter length: "))
breadth2 = float(input("Enter breadth: "))
height2 = float(input("Enter height: "))
cuboid2 = Cuboid(length2, breadth2, height2)

print("\n--- Cuboid Details ---\n")
cuboid1.display()
cuboid2.display()

if cuboid1 <= cuboid2:
    print("Cuboid 1 has volume less than or equal to Cuboid 2.")
else:
    print("Cuboid 1 has volume greater than Cuboid 2.")
