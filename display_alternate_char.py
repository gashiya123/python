#Display alternate characters from a line of text using recursion.

def alternate_chars(s, index=0):
    # Base case: if index goes beyond string length
    if index >= len(s):
        return ""
    # Include current character and skip next (index+2)
    return s[index] + alternate_chars(s, index + 2)

line = input("Enter a line of text: ")

result = alternate_chars(line)
print("Alternate characters:", result)
