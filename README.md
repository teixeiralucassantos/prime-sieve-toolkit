# prime-sieve-toolkit

Prime sieving and primality testing, built entirely from scratch:
the Sieve of Eratosthenes finds every prime up to a limit in one
pass, trial-division primality testing answers single queries
without building a sieve, and prime factorization decomposes any
number into its prime building blocks.

## Decisions worth knowing

- **The sieve starts marking each prime's multiples at
  `prime * prime`, not at `2 * prime`.** Every smaller multiple of
  `prime` already has a smaller prime factor and was marked
  composite earlier in the scan - starting at the square avoids
  redundant work that would otherwise be repeated for every prime.
- **`is_prime` only checks divisors of the form `6k +/- 1`** beyond
  the initial checks for 2 and 3. Every prime greater than 3 must
  be of this form (any other residue mod 6 is divisible by 2 or 3),
  so checking only these candidates skips two out of every three
  odd numbers that naive trial division would otherwise waste time
  checking.
- **Choosing between the sieve and `is_prime` is a real, measured
  trade-off, not just a style choice**: the demo measures finding
  every prime up to 200,000 by sieving once (~0.015s) against
  calling `is_prime` on every number individually (~0.15s) - sieve
  once for a whole range of primes, but reach for `is_prime` for an
  occasional single-number check where building and discarding a
  whole sieve would be wasted work.

## Usage

```python
from prime_sieve_toolkit import sieve_of_eratosthenes, is_prime, prime_factors

sieve_of_eratosthenes(30)   # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
is_prime(97)                # True
prime_factors(360)          # [2, 2, 2, 3, 3, 5]
```

## Tests

`pytest` (15 tests) plus an end-to-end demo: generating all primes
below 100, checking a large known prime and factorizing a highly
composite number, a direct performance comparison between sieving
and individual primality checks across 200,000 numbers, rejecting
invalid input, and 500 random numbers all factorizing correctly.

- `test_is_prime_matches_brute_force_trial_division_across_many_numbers`
  and `test_prime_factors_always_multiply_back_to_the_original_number`
  are the strongest available correctness checks - confirming the
  optimizations (6k+/-1 skipping, square-root bound) never change
  the actual answer compared to the simplest possible reference.

## Known limitations

- The sieve's memory usage is O(limit), so it is practical for
  limits up to a few tens of millions on typical hardware but not
  for arbitrarily large ranges.
- `prime_factors` uses trial division (O(sqrt(n)) in the worst
  case for a prime or near-prime n), which is efficient for numbers
  up to several million but would be slow for factoring very large
  numbers (hundreds of digits), where specialized algorithms would
  be needed instead.
