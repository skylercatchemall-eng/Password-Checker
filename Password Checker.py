
import string

COMMON_PASSWORDS = [
    "password",
    "password123",
    "123456",
    "123456789",
    "qwerty",
    "admin",
    "letmein",
    "welcome"
]


def check_password(password):
    score = 0
    feedback = []

    # Check password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12 or more is better).")

    # Check lowercase letters
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    # Check uppercase letters
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Check numbers
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Consider including numbers.")

    # Check special characters
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Consider including special characters.")

    # Check common passwords
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("This is a commonly used password. Choose something unique.")

    # Check repeated characters
    if len(password) >= 3 and len(set(password)) == 1:
        score = 0
        feedback.append("Avoid repeating the same character.")

    # Determine password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, score, feedback


def main():
    print("================================")
    print("      PASSWORD STRENGTH CHECKER")
    print("================================")

    password = input("\nEnter a password to evaluate: ")

    strength, score, feedback = check_password(password)

    print("\nPassword Strength:", strength)
    print("Security Score:", score, "/ 6")

    if feedback:
        print("\nSuggestions:")
        for suggestion in feedback:
            print("-", suggestion)
    else:
        print("\nNo basic improvements suggested!")

    print("\nRemember: A strong score does not guarantee a secure password.")


if __name__ == "__main__":
    main()
