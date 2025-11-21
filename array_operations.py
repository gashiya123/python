#Demonstrate sum(), cumsum(), max() and min() axis wise on a 2D array

import numpy as np

def array_operations():
    arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

    print("2D Array:")
    print(arr)

    print("\nSum along axis 0 (columns):")
    print(np.sum(arr, axis=0))

    print("\nSum along axis 1 (rows):")
    print(np.sum(arr, axis=1))

    print("\nCumulative sum along axis 0 (columns):")
    print(np.cumsum(arr, axis=0))

    print("\nCumulative sum along axis 1 (rows):")
    print(np.cumsum(arr, axis=1))

    print("\nMax along axis 0 (columns):")
    print(np.max(arr, axis=0))

    print("\nMax along axis 1 (rows):")
    print(np.max(arr, axis=1))

    print("\nMin along axis 0 (columns):")
    print(np.min(arr, axis=0))

    print("\nMin along axis 1 (rows):")
    print(np.min(arr, axis=1))

if __name__ == "__main__":
    array_operations()
