#Accept full name and display in reverse order with space between the words .

full_name = input("Enter your full name: ")


name_parts = full_name.split()

reversed_name_parts = name_parts[::-1]


reversed_name = " ".join(reversed_name_parts)
print("Reversed name:", reversed_name)



