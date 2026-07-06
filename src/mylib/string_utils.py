"""String utility functions."""

import re
from typing import List, Dict


def reverse_string(s: str) -> str:
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
    return cleaned == cleaned[::-1]


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return sum(1 for c in s.lower() if c in 'aeiou')


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return ' '.join(word.capitalize() for word in s.split())


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to a maximum length with a suffix."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as the suffix")
    if len(s) <= max_length:
        return s
    return s[:max_length - len(suffix)] + suffix


def word_frequency(text: str) -> Dict[str, int]:
    """Count the frequency of each word in a text."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    words = re.findall(r'\b\w+\b', text.lower())
    freq: Dict[str, int] = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def caesar_cipher(text: str, shift: int) -> str:
    """Encrypt text using a Caesar cipher with the given shift."""
    if not isinstance(text, str):
        raise TypeError("Text must be a string")
    if not isinstance(shift, int):
        raise TypeError("Shift must be an integer")
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return ''.join(result)


def slugify(text: str) -> str:
    """Convert a string to a URL-friendly slug."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-+', '-', text)
    return text.strip('-')
