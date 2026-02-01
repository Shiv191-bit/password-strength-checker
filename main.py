from breach.checker import check_password_breach
from breach.checker import check_password_breach
from core.strength import check_strength

if __name__ == "__main__":
    password = input("Enter password: ").strip()

    result = check_strength(password)
    breach_count = check_password_breach(password)

    print("\nPassword analysis:")
    print(f"Score: {result['score']}")
    print(f"Strength: {result['label']}")

    if result["reasons"]:
        print("Issues:")
        for r in result["reasons"]:
            print(f"- {r}")

    if breach_count > 0:
        print(f"\n⚠️  Breach Alert: Found in {breach_count:,} known breaches")
    else:
        print("\n✅ No known breaches found")

