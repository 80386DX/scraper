from datetime import datetime, date
from typing import Optional

def normalize_text(text: Optional[str]) -> str:
    """Removes white space and sets to lowercase."""
    if not text:
        return ""
    return " ".join(text.lower().split())

def parse_date(date_str: Optional[str]) -> Optional[str]:
    """
    Parses date into format YYYY-MM-DD.
    If fails return None.
    """
    if not date_str:
        return None

    formats = [
        "%Y-%m-%d",
        "%d.%m.%Y",
        "%d/%m/%Y",
        "%Y/%m/%d",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str.strip(), fmt).date().isoformat()
        except ValueError:
            continue

    return None

def clean_description(description: Optional[str]) -> str:
    """Excess white space clean up ."""
    if not description:
        return ""
    return " ".join(description.split())