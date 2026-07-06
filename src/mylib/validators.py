"""Input validation utility functions."""

import re
from typing import Any, Optional
from datetime import datetime


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    return bool(re.match(pattern, url))


def is_valid_phone(phone: str) -> bool:
    """Validate a phone number (US format)."""
    if not isinstance(phone, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r'[\s\-\(\)\.]', '', phone)
    if cleaned.startswith('+1'):
        cleaned = cleaned[2:]
    elif cleaned.startswith('1') and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r'^\d{10}$', cleaned))


def is_valid_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    """Validate a date string against a format."""
    if not isinstance(date_str, str):
        raise TypeError("Input must be a string")
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    if not isinstance(ip, str):
        raise TypeError("Input must be a string")
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_strong_password(password: str, min_length: int = 8) -> bool:
    """Check if a password meets strength requirements."""
    if not isinstance(password, str):
        raise TypeError("Input must be a string")
    if len(password) < min_length:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    if not isinstance(number, str):
        raise TypeError("Input must be a string")
    cleaned = number.replace(' ', '').replace('-', '')
    if not cleaned.isdigit():
        return False
    if len(cleaned) < 13 or len(cleaned) > 19:
        return False
    digits = [int(d) for d in cleaned]
    digits.reverse()
    total = 0
    for i, digit in enumerate(digits):
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0


def is_valid_hex_color(color: str) -> bool:
    """Validate a hex color code."""
    if not isinstance(color, str):
        raise TypeError("Input must be a string")
    return bool(re.match(r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$', color))


def is_in_range(value: float, min_val: float, max_val: float, inclusive: bool = True) -> bool:
    """Check if a value is within a specified range."""
    if inclusive:
        return min_val <= value <= max_val
    return min_val < value < max_val
