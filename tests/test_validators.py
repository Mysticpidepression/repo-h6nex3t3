"""Comprehensive tests for validators module."""

import pytest
from mylib.validators import (
    is_valid_email,
    is_valid_url,
    is_valid_phone,
    is_valid_date,
    is_valid_ipv4,
    is_strong_password,
    is_valid_credit_card,
    is_valid_hex_color,
    is_in_range,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("test.name@domain.org") is True
        assert is_valid_email("user+tag@sub.domain.co") is True
        assert is_valid_email("name123@test.io") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("noatsign") is False
        assert is_valid_email("@nodomain.com") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("user@.com") is False
        assert is_valid_email("user@domain") is False

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://www.example.com") is True
        assert is_valid_url("https://example.com/path?q=1") is True
        assert is_valid_url("http://sub.domain.org/page") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("ftp://example.com") is False
        assert is_valid_url("example.com") is False
        assert is_valid_url("://missing-scheme.com") is False

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_valid_url(None)


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("1234567890") is True
        assert is_valid_phone("123-456-7890") is True
        assert is_valid_phone("(123) 456-7890") is True
        assert is_valid_phone("+1 123 456 7890") is True
        assert is_valid_phone("1 123 456 7890") is True

    def test_invalid_phones(self):
        assert is_valid_phone("") is False
        assert is_valid_phone("12345") is False
        assert is_valid_phone("abcdefghij") is False
        assert is_valid_phone("123456789012345") is False

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_valid_phone(1234567890)


class TestIsValidDate:
    def test_valid_dates_default_format(self):
        assert is_valid_date("2024-01-15") is True
        assert is_valid_date("2000-12-31") is True
        assert is_valid_date("1999-06-01") is True

    def test_invalid_dates_default_format(self):
        assert is_valid_date("") is False
        assert is_valid_date("2024-13-01") is False
        assert is_valid_date("2024-02-30") is False
        assert is_valid_date("not-a-date") is False
        assert is_valid_date("01-15-2024") is False

    def test_custom_format(self):
        assert is_valid_date("15/01/2024", "%d/%m/%Y") is True
        assert is_valid_date("Jan 15, 2024", "%b %d, %Y") is True

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_valid_date(20240115)


class TestIsValidIpv4:
    def test_valid_ips(self):
        assert is_valid_ipv4("192.168.1.1") is True
        assert is_valid_ipv4("0.0.0.0") is True
        assert is_valid_ipv4("255.255.255.255") is True
        assert is_valid_ipv4("10.0.0.1") is True

    def test_invalid_ips(self):
        assert is_valid_ipv4("") is False
        assert is_valid_ipv4("256.1.1.1") is False
        assert is_valid_ipv4("1.2.3") is False
        assert is_valid_ipv4("1.2.3.4.5") is False
        assert is_valid_ipv4("1.2.3.abc") is False
        assert is_valid_ipv4("01.02.03.04") is False

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_valid_ipv4(192168)


class TestIsStrongPassword:
    def test_strong_passwords(self):
        assert is_strong_password("Str0ng!Pass") is True
        assert is_strong_password("C0mpl3x@Pw") is True
        assert is_strong_password("Aa1!xxxx") is True

    def test_weak_passwords(self):
        assert is_strong_password("short") is False
        assert is_strong_password("nouppercase1!") is False
        assert is_strong_password("NOLOWERCASE1!") is False
        assert is_strong_password("NoDigits!!") is False
        assert is_strong_password("NoSpecial1a") is False

    def test_custom_min_length(self):
        assert is_strong_password("Aa1!xxxx", min_length=8) is True
        assert is_strong_password("Aa1!xx", min_length=10) is False

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_strong_password(12345678)


class TestIsValidCreditCard:
    def test_valid_card_numbers(self):
        assert is_valid_credit_card("4111111111111111") is True
        assert is_valid_credit_card("4111 1111 1111 1111") is True
        assert is_valid_credit_card("5500-0000-0000-0004") is True

    def test_invalid_card_numbers(self):
        assert is_valid_credit_card("") is False
        assert is_valid_credit_card("1234567890123456") is False
        assert is_valid_credit_card("411111111111") is False
        assert is_valid_credit_card("abcdefghijklmnop") is False
        assert is_valid_credit_card("41111111111111111111") is False

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_valid_credit_card(4111111111111111)


class TestIsValidHexColor:
    def test_valid_colors(self):
        assert is_valid_hex_color("#FF0000") is True
        assert is_valid_hex_color("#00ff00") is True
        assert is_valid_hex_color("#ABC") is True
        assert is_valid_hex_color("#abc") is True
        assert is_valid_hex_color("#123456") is True

    def test_invalid_colors(self):
        assert is_valid_hex_color("") is False
        assert is_valid_hex_color("FF0000") is False
        assert is_valid_hex_color("#GG0000") is False
        assert is_valid_hex_color("#12") is False
        assert is_valid_hex_color("#1234") is False
        assert is_valid_hex_color("#1234567") is False

    def test_type_error(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_valid_hex_color(123)


class TestIsInRange:
    def test_inclusive_in_range(self):
        assert is_in_range(5, 1, 10) is True
        assert is_in_range(1, 1, 10) is True
        assert is_in_range(10, 1, 10) is True

    def test_inclusive_out_of_range(self):
        assert is_in_range(0, 1, 10) is False
        assert is_in_range(11, 1, 10) is False

    def test_exclusive_in_range(self):
        assert is_in_range(5, 1, 10, inclusive=False) is True

    def test_exclusive_boundaries(self):
        assert is_in_range(1, 1, 10, inclusive=False) is False
        assert is_in_range(10, 1, 10, inclusive=False) is False

    def test_float_values(self):
        assert is_in_range(3.14, 0.0, 4.0) is True
        assert is_in_range(-0.5, -1.0, 0.0) is True
