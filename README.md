# Erdős #387 — census of Schinzel-window failures, n <= 250000, k <= 20

Planned repository: https://github.com/davidbp87-droid/erdos-387-schinzel-divisor-census

## Problem and finite result (partial advance only)

Erdős #387 asks whether some absolute c > 0 makes every binomial
coefficient C(n,k), 1 <= k < n, have a divisor in (cn, n]. That headline
question was answered negatively for every c > 0 by Bui, Naprienko,
Pratt and Zaharescu [BNPZ26]. Schinzel's sharper window (n-k, n] was
disproved in general by Schinzel–Erdős [Sc58], e.g. n = 99215, k = 15.

This package is only a finite census of that Schinzel window: for
2 <= k <= 20 and k < n <= 250000, we determine exactly which pairs
(n,k) have **no** divisor of C(n,k) in (n-k, n], and for those pairs
the exact largest divisor d(n,k) <= n. Result: exactly two failures,

    (n,k) = (99215, 15),  d = 97019,  d/n = 0.97786...
    (n,k) = (249695, 15), d = 224141, d/n = 0.89766...

The first is the classical Schinzel–Erdős example, reproduced; the
second is reported as a finite datum within the stated bounds, with
no novelty claim beyond our dated searches below. No other k <= 20
has a failure with n <= 250000. This does not solve Schinzel's
conjecture (existence for all large non-prime-power k) or #387.

## Method

If n > 2k and (n-k, n] contains a prime p, then p > k, so p divides
the numerator of C(n,k) but not k!; hence p | C(n,k) and (n,k) is not
a failure. So failures with n > 2k can only occur where (n-k, n] is
prime-free, i.e. inside a prime gap. code/compute.py sieves primes to
250000, enumerates those candidate (n,k), and tests each candidate
exactly with integer arithmetic (math.comb and divisibility). Pairs
with n <= 2k <= 40 are checked by brute force. d(n,k) for failures is
found by exact downward divisibility search.

## Prior work declared (checked 2026-12-26)

- [BNPZ26] Bui–Naprienko–Pratt–Zaharescu, arXiv:2605.21221 (2026):
  negative answer for every c > 0; positive answer for large k.
  erdosproblemaday board (2026-12-26) lists #387 as SOLVED citing
  BNPZ26. A May-2026 note (ulam.ai) gives a fixed-window unconditional
  reduction. December-2026 searches also surfaced a reported
  28 Nov 2026 Lean proof of the Schinzel variant (Claude Opus 5.5 /
  Claude Code with Cameron-Lyons, via Left to Solve, per qed.bot
  search results); we declare it and claim nothing about it.
- Easy bound: C(n,k) always has a divisor in [n/k, n]. Faulkner
  [Fa66] on prime divisors >= least prime > 2k. Guy, Unsolved
  Problems, B33/B34.
- OEIS searches on 2026-12-26 for a sequence of largest divisors
  <= n of binomial coefficients / Schinzel failures found no matching
  sequence, so there was no OEIS b-file or LINKS section to check;
  a search miss is not proof of absence.
- Zenodo/DataCite searches on 2026-12-26 found no specific #387
  deposit (nearby December 2026 records concerned #386/#388). A
  search miss is not proof of absence or of novelty.

## Verification

./run.sh regenerates data, runs code/verify.py (independent second
implementation: prime-exponent-cap brute force for all n <= 10000,
2 <= k <= 20, with no prime-gap filter; direct comb divisibility and
maximality re-check of both failures; negative controls that must be
rejected), and checks SHA256SUMS. Expected final line: PASS.

## Disclosure

Prepared with Muse (Meta) Spark 1.3. David Balsa authorized submission
but did not personally verify the mathematics. No peer review.
