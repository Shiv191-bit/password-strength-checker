# Password Strength Checker with Breach Alert

A command-line tool that evaluates password strength and checks whether a password
has appeared in known data breaches.

The tool performs all analysis locally and does not transmit plaintext passwords.

---

## What it does

- Analyzes password strength based on length, character variety, and common human patterns
- Detects weak patterns such as repetitions, sequences, and year-based passwords
- Checks password exposure using hash prefix matching (k-anonymity)
- Provides a clear risk summary (LOW / MEDIUM / HIGH)

---

## How it works

1. The password is analyzed locally to estimate strength and detect predictable patterns.
2. A SHA-1 hash of the password is generated locally.
3. Only the first 5 characters of the hash are queried against a breach database.
4. The remaining hash is compared locally to determine breach exposure.
5. Results are summarized in a concise CLI report.

---

## How to run

### Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
