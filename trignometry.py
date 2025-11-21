#Write a program to perform element-wise trigonometric functions (sin, cos, tan) on an array

import numpy as np

def trig_operations():
    arr = np.array([0, np.pi/4, np.pi/2, np.pi])
    print("Array:", arr)
    print("sin:", np.sin(arr))
    print("cos:", np.cos(arr))
    print("tan:", np.tan(arr))

if __name__ == "__main__":
    trig_operations()
