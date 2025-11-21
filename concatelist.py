#Accept a list of single digit numbers as input string. Concatenate the elements of the list as a single number

x = list(input("Enter single-digit numbers: ").split())
concatenated_number = "".join(x)
print("Concatenated number:", concatenated_number)
