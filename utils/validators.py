from dateutil import parser


def validate_date(date_str: str) -> str:
    """Parse and standardize a date string into YYYY-MM-DD format."""
    try:
        parsed_date = parser.parse(date_str)
        return parsed_date.strftime("%Y-%m-%d")
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Invalid date format '{date_str}'. Use YYYY-MM-DD.") from exc
