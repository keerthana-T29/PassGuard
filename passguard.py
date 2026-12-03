def check_length(pw):
    if len(pw) >= 12:
        return 1
    else:
        return 0


def check_lowercase(pw):
    return 1 if any(c.islower() for c in pw) else 0


def check_uppercase(pw):
    return 1 if any(c.isupper() for c in pw) else 0


def check_digits(pw):
    return 1 if any(c.isdigit() for c in pw) else 0


def check_symbols(pw):
    return 1 if any(not c.isalnum() for c in pw) else 0


def calculate_score(pw):
    score = 0

    score += check_length(pw)
    score += check_lowercase(pw)
    score += check_uppercase(pw)
    score += check_digits(pw)
    score += check_symbols(pw)

    return score


def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def get_tips(pw):
    tips = []

    if not check_length(pw):
        tips.append("Use at least 12 characters")

    if not check_lowercase(pw):
        tips.append("Add at least one lowercase letter")

    if not check_uppercase(pw):
        tips.append("Add at least one uppercase letter")

    if not check_digits(pw):
        tips.append("Add at least one number")

    if not check_symbols(pw):
        tips.append("Add at least one special symbol")

    return tips


import getpass


def main():
    password = getpass.getpass("Enter your password: ")

    score = calculate_score(password)
    strength = get_strength(score)
    tips = get_tips(password)

    print("\n--- PassGuard Results ---")
    print("Score:", score, "/ 5")
    print("Strength:", strength)

    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print("-", tip)
    else:
        print("\nGreat! Your password meets all rules.")


if __name__ == "__main__":
    main()
