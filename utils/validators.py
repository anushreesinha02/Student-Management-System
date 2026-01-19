import re

def validate_student(roll, name, year, email):
    if not roll or not name:
        return False, "Roll number and Name are mandatory"

    if not year.isdigit() or int(year) not in range(1, 6):
        return False, "Year must be between 1 and 5"

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return False, "Invalid email format"

    return True, ""
