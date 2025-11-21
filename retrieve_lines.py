#Write a program that retrieves all lines from a file having words starting with 's' and ending with 'e'

filename = "sample.txt"  # specify the file

try:
    with open(filename, 'r') as file:
        lines = file.readlines()

    print("Lines with words starting with 's' and ending with 'e':")
    
    for line in lines:
        words = line.strip().split()
        # Check if any word starts with 's' and ends with 'e'
        if any(word.lower().startswith('s') and word.lower().endswith('e') for word in words):
            print(line.strip())

except FileNotFoundError:
    print(f"File '{filename}' not found.")

