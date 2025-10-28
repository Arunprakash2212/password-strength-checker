import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Check length
    if len(password) >= 8:
        strength += 1
    else:
        remarks += "Password too short. "

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks += "Add uppercase letters. "

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks += "Add lowercase letters. "

    # Check numbers
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        remarks += "Add numbers. "

    # Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks += "Add special characters. "

    # Give result
    if strength <= 2:
        return "Weak — " + remarks
    elif strength == 3:
        return "Moderate — " + remarks
    else:
        return "Strong Password!"

# ---- MAIN PROGRAM ----
password = input("Enter your password: ")
print(check_password_strength(password))
