# password strength checker with common-password check
import re
import getpass

weak_passwords = [
    "123456", "admin", "12345678", "123456789", "1234", "12345",
    "password", "aa123456", "pass@123", "1234567890",
    "password1", "password123", "p@ssw0rd", "admin123", "admin@123",
    "user@123", "welcome", "welcome1", "letmein", "secret", "guest",
    "root", "qwerty", "qwerty123", "qwerty1", "qwertyuiop",
    "1q2w3e4r", "asdfghjkl", "zxcvbnm", "111111", "000000",
    "123123", "112233", "abc123", "iloveyou"
]


def pass_strength(pass_word):
    lowered = pass_word.lower()


    if lowered in weak_passwords:
        print("Change your password now because it is too common and weak.")
        return

    for word in weak_passwords:
        if len(word) >= 6 and word in lowered:
            print(f"Your password contains a very common word ({word}). Change it.")
            return

    
    if len(pass_word) < 5:
        print("Your password is too short. First increase the length, then check again.")
        return

    digit = re.findall(r'[0-9]', pass_word)
    lowercase = re.findall(r'[a-z]', pass_word)
    uppercase = re.findall(r'[A-Z]', pass_word)
    symbol = re.findall(r'[^a-zA-Z0-9\s]', pass_word)
    strength = 1  

    if len(pass_word) >= 10:
        strength += 1
    else:
        print("You should increase the size to 10 or more.")

    if uppercase != []:
        strength += 1
    else:
        print("You should add an uppercase letter.")

    if len(digit) >= 1 and len(lowercase) >= 1 and len(uppercase) >= 1 and len(symbol) >= 1:
        strength += 3
    else:
        print("You should combine letters, digits and special symbols.")

    if digit != []:
        strength += 1
    else:
        print("You should add a digit.")

    if re.findall(r"[a-zA-Z]", pass_word) != []:
        strength += 1
    else:
        print("You should add letters.")

    if symbol != []:
        strength += 2
    else:
        print("You should add a special symbol.")

    print(f"total strength score = {strength}")
    if strength >= 8:
        print("Strong password. Well done!")
    elif strength >= 4:
        print("Medium password. Follow the steps above to make it stronger.")
    else:
        print("Weak password. Follow the steps above to make it stronger.")


password = getpass.getpass("Enter your password for checking its strength: ")

print("The summary of your password strength: ")
pass_strength(password)