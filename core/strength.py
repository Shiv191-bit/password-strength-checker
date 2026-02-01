def check_strength(password: str) -> dict:
    score = 0
    reasons = []

    length = len(password)

    # length check
    if length < 8:
        reasons.append("Password is too short")
        return {
            "score": 10,
            "label": "weak",
            "reasons": reasons
        }

    if length >= 12:
        score += 30
    else:
        score += 20

    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    for ch in password:
        if ch.islower():
            has_lower = True
        elif ch.isupper():
            has_upper = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_symbol = True

    variety = sum([has_lower, has_upper, has_digit, has_symbol])
    score += variety * 10

    if variety < 2:
        reasons.append("Very low character variety")

    if score >= 70:
        label = "strong"
    elif score >= 40:
        label = "medium"
    else:
        label = "weak"

    return {
        "score": score,
        "label": label,
        "reasons": reasons
    }
