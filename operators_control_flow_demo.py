def main():
    print("=== Variable Declarations ===")
    username = "Kenyi"
    age = 19
    score = 84
    correct_password = "python123"
    entered_password = "python123"
    print(f"Username: {username}")
    print(f"Age: {age}")
    print(f"Score: {score}")

    print("\n=== Operators ===")
    # Arithmetic operators
    a = 10
    b = 3
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * b = {a * b}")
    print(f"a / b = {a / b}")
    print(f"a % b = {a % b}")
    print(f"a ** b = {a ** b}")
    print(f"a // b = {a // b}")

    # Comparison operators
    print(f"score == 84 -> {score == 84}")
    print(f"score != 50 -> {score != 50}")
    print(f"score > 70  -> {score > 70}")
    print(f"score <= 100 -> {score <= 100}")

    # Assignment operators
    points = 5
    points += 2
    points *= 3
    print(f"points after += and *= -> {points}")

    # Logical operators
    print(f"(score >= 50) and (age >= 18) -> {(score >= 50) and (age >= 18)}")
    print(f"(score < 50) or (age >= 18)   -> {(score < 50) or (age >= 18)}")
    print(f"not(score < 50) -> {not(score < 50)}")

    # Membership and identity operators
    roles = ["student", "admin", "mentor"]
    print(f"'admin' in roles -> {'admin' in roles}")
    print(f"'guest' not in roles -> {'guest' not in roles}")

    same_score = score
    print(f"same_score is score -> {same_score is score}")
    print(f"same_score is not age -> {same_score is not age}")

    print("\n=== Control Flow (if/elif/else) ===")
    if entered_password == correct_password and score >= 90:
        print("Access granted. Grade: A")
    elif entered_password == correct_password and score >= 50:
        print("Access granted. Grade: Pass")
    elif entered_password == correct_password:
        print("Access granted. Grade: Fail")
    else:
        print("Access denied. Incorrect password.")


if __name__ == "__main__":
    main()