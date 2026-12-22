"""Prime sieving and primality testing, built from scratch: the
Sieve of Eratosthenes computes every prime up to a limit in one
pass by progressively crossing out multiples, and trial-division
primality testing answers single queries without building a whole
sieve."""

from __future__ import annotations

__all__ = ["PrimeSieveError", "sieve_of_eratosthenes", "is_prime", "prime_factors"]


class PrimeSieveError(ValueError):
    pass


def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Every prime number less than or equal to `limit`, found by
    marking every multiple of each prime found as composite - once
    a number's smallest prime factor has been found (at the point
    it's reached while scanning upward), every one of its multiples
    is guaranteed composite and gets marked, so only the numbers
    that survive unmarked all the way through are prime."""
    if limit < 0:
        raise PrimeSieveError("limit must be non-negative")
    if limit < 2:
        return []

    is_candidate_prime = [True] * (limit + 1)
    is_candidate_prime[0] = is_candidate_prime[1] = False

    for number in range(2, int(limit**0.5) + 1):
        if is_candidate_prime[number]:
            # Multiples of `number` smaller than number*number were
            # already marked composite by some smaller prime factor
            # when that prime was processed, so starting the marking
            # at number*number avoids redundant work.
            for multiple in range(number * number, limit + 1, number):
                is_candidate_prime[multiple] = False

    return [n for n in range(2, limit + 1) if is_candidate_prime[n]]


def is_prime(n: int) -> bool:
    """Whether `n` is prime, via trial division up to its square
    root - checking every divisor beyond that point would be
    redundant, since any factor larger than the square root must
    be paired with one smaller than it, which would already have
    been found."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Every prime beyond 3 is of the form 6k +/- 1, so only
    # candidates of that form need checking, skipping two out of
    # every three odd numbers that trial division would otherwise
    # waste time on.
    candidate = 5
    while candidate * candidate <= n:
        if n % candidate == 0 or n % (candidate + 2) == 0:
            return False
        candidate += 6
    return True


def prime_factors(n: int) -> list[int]:
    """The prime factorization of `n` (n >= 2) as a list of prime
    factors in non-decreasing order, with repeats for powers (e.g.
    `prime_factors(12) == [2, 2, 3]`)."""
    if n < 2:
        raise PrimeSieveError("prime_factors requires n >= 2")

    factors = []
    remaining = n
    divisor = 2
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor
        divisor += 1 if divisor == 2 else 2

    if remaining > 1:
        factors.append(remaining)
    return factors
