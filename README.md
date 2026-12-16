# Divisor Sum for 128 Big Numbers

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/jay8824188241-afk/divisor-sum-128-20261216/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/jay8824188241-afk/divisor-sum-128-20261216/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Exact sum of all positive divisors, sigma(X), for up to 128 integers
below 2^62, one answer per line in input order.

## How it works

Each number is stripped of prime factors below 100 first. The rough
remainder is tested with the seven Miller-Rabin bases that decide
primality deterministically below 2^64, so strong pseudoprimes and
Carmichael numbers are never taken for primes. Perfect squares are
split through their integer square root (exponents doubled), and any
other composite is factored with Pollard's rho in Brent's form:
batched gcd every 128 steps, a one-step replay when a batch swallows
the whole number, and a fresh polynomial constant whenever a cycle
closes without a factor. Sigma is the product of
(p^(e+1) - 1) / (p - 1) over the prime powers, computed in exact
Python integers, and repeated inputs are answered from a cache.

## Run

The grader mounts one case at `/input/<id>.in` and expects
`/output/<id>.out` (or the `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
directories when set):

```sh
python3 -P -s main.py
```

For local testing without those directories, the same format can be
piped through standard input:

```sh
printf '3\n12\n999999937\n1000000016000000063\n' | python3 -P -s main.py
# 28
# 999999938
# 1000000018000000080
```

<sub>Entered on [make.fun](https://make.fun/?ref=d1n6bjq8&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
