#arrange characters in a string such that lowercase letters must come first

def arrange_lowercase_first(s):
    lower = ""
    other = ""
    for ch in s:
        if ch.islower():
            lower += ch
        else:
            other += ch
    return lower + other

print(arrange_lowercase_first("PyThOn"))
print(arrange_lowercase_first("HeLLoWorld123"))
