import re

def check_password_strength(password):
    score = 0
    feedback = []

    # 1. Check Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("At least 8 characters long")

    # 2. Check Uppercase Letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("At least one uppercase letter (A-Z)")

    # 3. Check Lowercase Letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("At least one lowercase letter (a-z)")

    # 4. Check Number
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("At least one number (0-9)")

    # 5. Check Special Character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("At least one special character (!@#$%^&*)")

    # Final Result
    print("\n--- Password Strength Report ---")
    if score == 5:
        print("Strength: STRONG ✅")
        print("Great job! Your password meets all security criteria.")
    elif score >= 3:
        print("Strength: MEDIUM ⚠️")
        print("To make it stronger, add:")
        for item in feedback:
            print(f" - {item}")
    else:
        print("Strength: WEAK ❌")
        print("Your password is vulnerable. You should add:")
        for item in feedback:
            print(f" - {item}")
    print("--------------------------------\n")

if __name__ == "__main__":
    print("=== CodSoft Task 3: Password Complexity Checker ===")
    while True:
        user_password = input("Enter a password to check (or type 'exit' to quit): ")
        if user_password.lower() == 'exit':
            print("Exiting Password Checker. Stay safe!")
            break
        check_password_strength(user_password)
