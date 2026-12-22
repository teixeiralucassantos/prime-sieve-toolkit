"""Sieve of Eratosthenes and primality testing built from scratch."""

from .sieve import PrimeSieveError, is_prime, prime_factors, sieve_of_eratosthenes

__version__ = "0.1.0"

__all__ = ["PrimeSieveError", "sieve_of_eratosthenes", "is_prime", "prime_factors"]
