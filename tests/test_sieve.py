import random
from math import prod

import pytest

from prime_sieve_toolkit import PrimeSieveError, is_prime, prime_factors, sieve_of_eratosthenes


def _brute_force_is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, n))


class TestSieveOfEratosthenes:
    def test_a_known_example(self):
        assert sieve_of_eratosthenes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    def test_a_limit_below_two_returns_an_empty_list(self):
        assert sieve_of_eratosthenes(0) == []
        assert sieve_of_eratosthenes(1) == []

    def test_a_negative_limit_raises(self):
        with pytest.raises(PrimeSieveError):
            sieve_of_eratosthenes(-5)

    def test_the_limit_itself_is_included_when_prime(self):
        assert sieve_of_eratosthenes(13) == [2, 3, 5, 7, 11, 13]


class TestIsPrime:
    def test_small_known_primes_and_non_primes(self):
        assert is_prime(2)
        assert is_prime(3)
        assert not is_prime(0)
        assert not is_prime(1)
        assert not is_prime(4)

    def test_negative_numbers_are_never_prime(self):
        assert not is_prime(-7)

    def test_a_larger_known_prime(self):
        assert is_prime(97)

    def test_a_larger_known_composite(self):
        assert not is_prime(100)


class TestPrimeFactors:
    def test_a_known_example(self):
        assert prime_factors(12) == [2, 2, 3]

    def test_a_prime_number_factors_to_itself(self):
        assert prime_factors(97) == [97]

    def test_a_number_requiring_multiple_distinct_primes(self):
        assert prime_factors(360) == [2, 2, 2, 3, 3, 5]

    def test_n_below_two_raises(self):
        with pytest.raises(PrimeSieveError):
            prime_factors(1)
        with pytest.raises(PrimeSieveError):
            prime_factors(0)


class TestRandomStressConsistency:
    def test_is_prime_matches_brute_force_trial_division_across_many_numbers(self):
        """The core correctness check for is_prime: it must match
        the simplest possible reference - checking every candidate
        divisor from 2 up to n-1 - across a wide range of numbers,
        confirming the 6k+/-1 optimization never changes the
        actual answer."""
        for n in range(0, 2000):
            assert is_prime(n) == _brute_force_is_prime(n)

    def test_the_sieve_and_is_prime_agree_on_every_number_in_its_range(self):
        limit = 2000
        sieve_result = set(sieve_of_eratosthenes(limit))
        is_prime_result = {n for n in range(2, limit + 1) if is_prime(n)}
        assert sieve_result == is_prime_result

    def test_prime_factors_always_multiply_back_to_the_original_number(self):
        """The defining correctness property of a factorization:
        multiplying the reported prime factors back together must
        reproduce the original number exactly, every one of those
        factors must genuinely be prime, and they must be returned
        in sorted order - checked across many random numbers."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(2, 100000)
            factors = prime_factors(n)
            assert prod(factors) == n
            assert all(is_prime(f) for f in factors)
            assert factors == sorted(factors)
