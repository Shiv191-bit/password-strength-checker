from breach.checker import check_password_breach
from core.strength import check_strength

if __name__ == "__main__":
    password = input("Enter password: ").strip()
    result = check_strength(password)

    print("\nPassword analysis:")
    print(f"Score: {result['score']}")
    print(f"Strength: {result['label']}")

    if result["reasons"]:
        print("Issues:")
        for reason in result["reasons"]:
            print(f"- {reason}")
