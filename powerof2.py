#check whether a given positive integer is power of 2.raise exception for negative input

def is_power_of_two(n):
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    return n > 0 and (n & (n - 1)) == 0

print(is_power_of_two(8))
print(is_power_of_two(12))
print(is_power_of_two(1))
