#Write a program to search an item in a given list and display the number of occurrences of the given item.

lst = input("Enter list items: ").split()
item = input("Enter the item to search: ")

if item in lst:
    print(f'Item {item} found')
else:
    print(f'Item {item} not found')

count = lst.count(item)
print("Number of occurrences:", count)

