# Demonstrate slicing operations on 2D and 3D arrays 

import numpy as np

def slicing_operations():
    arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print("2D Array:")
    print(arr_2d)

    sliced_2d = arr_2d[:2, :]
    print("\nSliced 2D Array (first two rows, all columns):")
    print(sliced_2d)

    sliced_2d_last_column = arr_2d[:, -1]
    print("\nSliced 2D Array (all rows, last column):")
    print(sliced_2d_last_column)

    sliced_2d_second_row = arr_2d[1, :]
    print("\nSliced 2D Array (second row, all columns):")
    print(sliced_2d_second_row)

    arr_3d = np.array([[[1, 2], [3, 4]], 
                       [[5, 6], [7, 8]], 
                       [[9, 10], [11, 12]]])
    print("\n3D Array:")
    print(arr_3d)

    sliced_3d = arr_3d[:2, :, 1]
    print("\nSliced 3D Array (first two 2D arrays, all rows, second column):")
    print(sliced_3d)

    sliced_3d_first_row = arr_3d[:, 0, :]
    print("\nSliced 3D Array (all 2D arrays, first row, all columns):")
    print(sliced_3d_first_row)

    sliced_3d_first_column = arr_3d[:2, 0, 0]
    print("\nSliced 3D Array (first two 2D arrays, first row, first column):")
    print(sliced_3d_first_column)

if __name__ == "__main__":
    slicing_operations()
