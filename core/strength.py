def check_strength(password: str) -> dict:
    score = 0
    reasons = []

    length = len(password)

    # Length check
    if length < 8:
        return {
            "score": 10,
            "label": "weak",
            "reasons": ["Password is too short"]
        }

    # Length scoring
    if length >= 12:
        score += 30
    else:
        score += 20

    # Character variety
    has_lower = has_upper = has_digit = has_symbol = False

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

    # Pattern penalties
    if has_repeated_chars(password):
        score -= 15
        reasons.append("Contains repeated characters")

    if has_sequence(password):
        score -= 15
        reasons.append("Contains sequential characters")

    if has_year(password):
        score -= 10
        reasons.append("Contains a year pattern")

    # Clamp score
    score = max(0, min(score, 100))

    # Final label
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
