# Write a function which reverses each item in a list and return the new list.

def reverse_each(items):
    return [item[::-1] for item in items]

lst = input("Enter list items: ").split()
new_list = reverse_each(lst)
print("Reversed items list:", new_list)
