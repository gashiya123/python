#Extract all odd numbers from an array 

import numpy as np

def extract_odd_numbers():
    arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    odd_numbers = arr[arr % 2 != 0]
    print("Original Array:", arr)
    print("Odd Numbers:", odd_numbers)

if __name__ == "__main__":
    extract_odd_numbers()
