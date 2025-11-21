#Remove lines from file with words starting with 'a' and ends with 'e'

filename = "sample.txt"  

try:
    with open(filename, 'r') as file:
        lines = file.readlines()

    filtered_lines = []
    for line in lines:
        words = line.strip().split()
        if not any(word.lower().startswith('a') and word.lower().endswith('e') for word in words):
            filtered_lines.append(line)

    # Write back the filtered lines
    with open(filename, 'w') as file:
        file.writelines(filtered_lines)

    print("Lines with words starting with 'a' and ending with 'e' have been removed.\n")
    print("Remaining lines in the file:")
    for line in filtered_lines:
        print(line.strip())  

except FileNotFoundError:
    print(f"File '{filename}' not found.")
