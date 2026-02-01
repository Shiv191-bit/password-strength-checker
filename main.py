from core.strength import check_strength
from breach.checker import check_password_breach


def determine_risk(strength_label: str, breach_count: int) -> str:
    if breach_count > 0 or strength_label == "weak":
        return "HIGH"
    if strength_label == "medium":
        return "MEDIUM"
    return "LOW"


if __name__ == "__main__":
    password = input("Enter password: ").strip()

    result = check_strength(password)
    breach_count = check_password_breach(password)
    risk = determine_risk(result["label"], breach_count)

    print("\n=== Password Security Report ===")
    print(f"Risk Level: {risk}")
    print(f"Strength: {result['label']} (score: {result['score']})")

    if breach_count > 0:
        print(f"Breach Exposure: Found in {breach_count:,} known breaches")
    else:
        print("Breach Exposure: No known breaches")

    if result["reasons"]:
        print("\nFindings:")
        for reason in result["reasons"]:
            print(f"- {reason}")

    if risk == "HIGH":
        print("\nSummary: This password should NOT be used.")
    elif risk == "MEDIUM":
        print("\nSummary: This password could be improved.")
    else:
        print("\nSummary: This password is acceptable.")
