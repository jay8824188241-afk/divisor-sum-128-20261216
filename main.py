"""Sum of positive divisors for up to 128 integers below 2^62.

Pipeline per number: strip prime factors below 100, decide primality of
what remains with the seven Miller-Rabin bases that are deterministic
below 2^64, take perfect squares apart through their root, and split
any other composite with Pollard's rho in Brent's form (batched gcd,
retrying with a fresh polynomial constant whenever a cycle closes
without yielding a factor).  Sigma is then the product over prime
powers of (p**(e+1) - 1) // (p - 1), in exact Python integers.
"""

import os
import sys
from math import gcd, isqrt


def _small_primes(limit=100):
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i, keep in enumerate(sieve) if keep]


PRIMES = _small_primes()
# Deterministic for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    for p in PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = c + 1
        r = 1
        q = 1
        g = 1
        x = y
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            # Replay the last block one step at a time to isolate
            # the factor the batched product swallowed whole.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # this polynomial cycled shut; try the next one


def sigma(x):
    result = 1
    n = x
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            term = 1
            power = 1
            while n % p == 0:
                n //= p
                power *= p
                term += power
            result *= term
            if n == 1:
                return result
    if n == 1:
        return result
    # Factor the rough remainder; the multiplier tracks how many
    # times a squared root's exponents must be counted.
    exponents = {}
    stack = [(n, 1)]
    while stack:
        m, mult = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            exponents[m] = exponents.get(m, 0) + mult
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append((root, mult * 2))
            continue
        d = pollard_brent(m)
        stack.append((d, mult))
        stack.append((m // d, mult))
    for p, e in exponents.items():
        result *= (pow(p, e + 1) - 1) // (p - 1)
    return result


def solve(data):
    numbers = data.split()
    if not numbers:
        return b""
    count = int(numbers[0])
    cache = {}
    lines = []
    for token in numbers[1 : 1 + count]:
        x = int(token)
        value = cache.get(x)
        if value is None:
            value = sigma(x)
            cache[x] = value
        lines.append(str(value))
    return ("\n".join(lines) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    if names:
        with open(os.path.join(in_dir, names[0]), "rb") as handle:
            answer = solve(handle.read())
        os.makedirs(out_dir, exist_ok=True)
        out_name = names[0][:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as handle:
            handle.write(answer)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
