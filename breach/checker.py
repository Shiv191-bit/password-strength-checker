import hashlib
import requests

API_URL = "https://api.pwnedpasswords.com/range/"


def check_password_breach(password: str) -> int:
    sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    try:
        response = requests.get(API_URL + prefix, timeout=5)
    except requests.RequestException:
        return 0

    if response.status_code != 200:
        return 0

    for line in response.text.splitlines():
        hash_suffix, count = line.split(":")
        if hash_suffix == suffix:
            return int(count)

    return 0
