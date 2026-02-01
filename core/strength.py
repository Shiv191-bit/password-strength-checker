def has_repeated_chars(password: str) -> bool:
    count = 1
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            count += 1
            if count >= 3:
                return True
        else:
            count = 1
    return False


def has_sequence(password: str) -> bool:
    lower = password.lower()
    for i in range(len(lower) - 2):
        a = ord(lower[i])
        b = ord(lower[i + 1])
        c = ord(lower[i + 2])
        if b == a + 1 and c == b + 1:
            return True
    return False


def has_year(password: str) -> bool:
    for i in range(len(password) - 3):
        chunk = password[i:i + 4]
        if chunk.isdigit():
            year = int(chunk)
            if 1900 <= year <= 2099:
                return True
    return False


def check_strength(password: str) -> dict:
    score = 0
    reasons = []

    length = len(password)

    if length < 8:
        return {
            "score": 10,
            "label": "weak",
            "reasons": ["Password is too short"]
        }

    if length >= 12:
        score += 30
    else:
        score += 20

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

    if has_repeated_chars(password):
        score -= 15
        reasons.append("Contains repeated characters")

    if has_sequence(password):
        score -= 15
        reasons.append("Contains sequential characters")

    if has_year(password):
        score -= 10
        reasons.append("Contains a year pattern")

    score = max(0, min(score, 100))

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
