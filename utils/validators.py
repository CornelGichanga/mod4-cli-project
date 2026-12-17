import re

from dateutil import parser


def check_text(val, label="Input"):
    if not val or not str(val).strip():
        raise ValueError(f"{label} can't be blank.")
    return str(val).strip()

def check_email(email):
    cleaned = check_text(email, "Email").lower()
    # basic sanity check for email structure
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", cleaned):
        raise ValueError(f"'{email}' doesn't look like a valid email.")
    return cleaned

def parse_due_date(date_text):
    cleaned = check_text(date_text, "Due date")
    try:
        dt = parser.parse(cleaned)
        return dt.strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError(f"Couldn't understand date '{date_text}'. Try YYYY-MM-DD.")

