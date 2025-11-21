#write a pgm to check the validity of password input by users 
#validation:
#atleast 1 letter between[a-z] and 1 letter between[A-Z], atleast 1 number between [0-9],atleast 1 character from[$#@], minimum length 6 characters, maximum length 16 characters

def is_valid_password(pwd):
    if not 6 <= len(pwd) <= 16:
        return False

    has_lower = any(ch.islower() for ch in pwd)
    has_upper = any(ch.isupper() for ch in pwd)
    has_digit = any(ch.isdigit() for ch in pwd)
    has_special = any(ch in "$#@" for ch in pwd)

    return has_lower and has_upper and has_digit and has_special


password = input("Enter password: ")

if is_valid_password(password):
    print("Valid password")
else:
    print("Invalid password")
