#create a class complex with private attributes real and imaginary parts. overload '>=' operator to find the greatest number.

import math

class Complex:
    def __init__(self, real, imag):
        self.__real = real
        self.__imag = imag

    def magnitude(self):
        return math.sqrt(self.__real**2 + self.__imag**2)

    def __ge__(self, other):
        return self.magnitude() >= other.magnitude()

    def display(self):
        sign = '+' if self.__imag >= 0 else '-'
        print(f"{self.__real} {sign} {abs(self.__imag)}i")



c1 = Complex(3, 4)   # magnitude = 5
c2 = Complex(1, 7)   # magnitude ≈ 7.07

print("Complex Number 1:")
c1.display()
print("Complex Number 2:")
c2.display()

if c1 >= c2:
    print("\nFirst complex number is greater or equal in magnitude.")
else:
    print("\nSecond complex number is greater in magnitude.")
