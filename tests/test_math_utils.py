"""Comprehensive tests for math_utils module."""

import pytest
from mylib.math_utils import (
    factorial,
    fibonacci,
    is_prime,
    gcd,
    lcm,
    mean,
    median,
    standard_deviation,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_positive(self):
        assert factorial(5) == 120
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            factorial(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be an integer"):
            factorial(3.5)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_multiple(self):
        assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            fibonacci(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be an integer"):
            fibonacci(2.5)


class TestIsPrime:
    def test_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True
        assert is_prime(11) is True
        assert is_prime(97) is True

    def test_non_primes(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(4) is False
        assert is_prime(9) is False
        assert is_prime(100) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be an integer"):
            is_prime(3.14)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4
        assert gcd(100, 75) == 25

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_with_zero(self):
        assert gcd(5, 0) == 5
        assert gcd(0, 5) == 5

    def test_negative_values(self):
        assert gcd(-12, 8) == 4
        assert gcd(12, -8) == 4

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be integers"):
            gcd(3.5, 2)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12
        assert lcm(3, 5) == 15

    def test_with_zero(self):
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0

    def test_same_numbers(self):
        assert lcm(7, 7) == 7

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be integers"):
            lcm(2.5, 3)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert mean([42]) == 42.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="not be empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([7]) == 7

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="not be empty"):
            median([])


class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.1381) < 0.001

    def test_identical_values(self):
        assert standard_deviation([5, 5, 5, 5]) == 0.0

    def test_too_few_elements(self):
        with pytest.raises(ValueError, match="at least two"):
            standard_deviation([1])

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="at least two"):
            standard_deviation([])
