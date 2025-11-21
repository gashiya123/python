# Write a recursive function to join items in a list using'-'.

def join_with_dash(lst, index=0):
    
    if not lst:
        return ''
    if index == len(lst) - 1:
        return str(lst[index])
    return str(lst[index]) + '-' + join_with_dash(lst, index + 1)

items = input("Enter list items separated by spaces: ").split()
result = join_with_dash(items)
print("Joined string:", result)
