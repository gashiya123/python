#given a string of odd length greater than 7,return a new string made of the middle three characters of the given string

def middle_three(s):
    mid = len(s) // 2
    return s[mid-1 : mid+2]

print(middle_three("programming"))
print(middle_three("abcdefghijk"))
