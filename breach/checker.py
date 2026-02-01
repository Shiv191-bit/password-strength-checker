import hashlib
import requests
_CACHE = {}

API_URL = "https://api.pwnedpasswords.com/range/"


def check_password_breach(password: str) -> int:
    sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    if prefix in _CACHE:
        lines = _CACHE[prefix]
    else:
        try:
            response = requests.get(API_URL + prefix, timeout=5)
        except requests.RequestException:
            return 0

        if response.status_code != 200:
            return 0

        lines = response.text.splitlines()
        _CACHE[prefix] = lines

    for line in lines:
        hash_suffix, count = line.split(":")
        if hash_suffix == suffix:
            return int(count)

    return 0

