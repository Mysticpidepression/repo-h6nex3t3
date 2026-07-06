"""Comprehensive tests for string_utils module."""

import pytest
from mylib.string_utils import (
    reverse_string,
    is_palindrome,
    count_vowels,
    capitalize_words,
    truncate,
    word_frequency,
    caesar_cipher,
    slugify,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("abcba") == "abcba"

    def test_type_error(self):
        with pytest.raises(TypeError, match="must be a string"):
            reverse_string(123)


class TestIsPalindrome:
    def test_palindromes(self):
        assert is_palindrome("racecar") is True
        assert is_palindrome("A man a plan a canal Panama") is True
        assert is_palindrome("Was it a car or a cat I saw?") is True

    def test_non_palindromes(self):
        assert is_palindrome("hello") is False
        assert is_palindrome("python") is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_type_error(self):
        with pytest.raises(TypeError, match="must be a string"):
            is_palindrome(12321)


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0

    def test_case_insensitive(self):
        assert count_vowels("AEIOU") == 5

    def test_empty(self):
        assert count_vowels("") == 0

    def test_type_error(self):
        with pytest.raises(TypeError, match="must be a string"):
            count_vowels(123)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("python") == "Python"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError, match="must be a string"):
            capitalize_words(42)


class TestTruncate:
    def test_short_string_unchanged(self):
        assert truncate("hi", 10) == "hi"

    def test_exact_length_unchanged(self):
        assert truncate("hello", 5) == "hello"

    def test_long_string_truncated(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="--") == "hello --"

    def test_max_length_less_than_suffix_raises(self):
        with pytest.raises(ValueError, match="at least as long as the suffix"):
            truncate("hello", 2)

    def test_type_error(self):
        with pytest.raises(TypeError, match="must be a string"):
            truncate(123, 5)


class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("the cat sat on the mat")
        assert result["the"] == 2
        assert result["cat"] == 1
        assert result["sat"] == 1

    def test_case_insensitive(self):
        result = word_frequency("Hello hello HELLO")
        assert result["hello"] == 3

    def test_empty(self):
        assert word_frequency("") == {}

    def test_punctuation_ignored(self):
        result = word_frequency("hello, world! hello.")
        assert result["hello"] == 2
        assert result["world"] == 1

    def test_type_error(self):
        with pytest.raises(TypeError, match="must be a string"):
            word_frequency(None)


class TestCaesarCipher:
    def test_basic_shift(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_uppercase(self):
        assert caesar_cipher("ABC", 1) == "BCD"

    def test_mixed_case(self):
        assert caesar_cipher("Hello", 13) == "Uryyb"

    def test_non_alpha_unchanged(self):
        assert caesar_cipher("Hello, World!", 5) == "Mjqqt, Btwqi!"

    def test_zero_shift(self):
        assert caesar_cipher("test", 0) == "test"

    def test_negative_shift(self):
        assert caesar_cipher("bcd", -1) == "abc"

    def test_text_type_error(self):
        with pytest.raises(TypeError, match="Text must be a string"):
            caesar_cipher(123, 1)

    def test_shift_type_error(self):
        with pytest.raises(TypeError, match="Shift must be an integer"):
            caesar_cipher("abc", "1")


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_characters(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"

    def test_leading_trailing_whitespace(self):
        assert slugify("  hello world  ") == "hello-world"

    def test_already_slug(self):
        assert slugify("hello-world") == "hello-world"

    def test_empty(self):
        assert slugify("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError, match="must be a string"):
            slugify(123)
