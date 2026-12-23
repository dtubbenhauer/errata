"""Recompute the SL2 tensor counts in arXiv:2405.16786v2, Sections 9A, 9B, 9D.

Python 3.9+, standard library only. A character is a dictionary mapping each
weight to its multiplicity. V is the natural two-dimensional module.
"""

from collections import Counter
from functools import cache
from math import comb


def product(left, right):
    result = Counter()
    for i, a in left.items():
        for j, b in right.items():
            result[i + j] += a * b
    return result


@cache
def simple(m, p):
    """Steinberg's tensor product formula, one base-p digit at a time."""
    char = {0: 1}
    scale = 1
    while m:
        m, digit = divmod(m, p)
        char = product(char, {scale * j: 1 for j in range(-digit, digit + 1, 2)})
        scale *= p
    return char


@cache
def tilting(m, p):
    """SL2 tilting tensor product formula. At r=0 use a single weight 0."""
    if m < p:
        return simple(m, p)
    q, r = divmod(m + 1, p)
    base = product(simple(p - 1, p), {j: 1 for j in {r, -r}})
    return product(base, {p * j: a for j, a in tilting(q - 1, p).items()})


def count(n, p, character):
    """Subtract the character of each highest weight with its multiplicity."""
    remainder = Counter({n - 2 * i: comb(n, i) for i in range(n + 1)})
    total = 0
    for m in range(n, -1, -1):
        amount = remainder[m]
        assert amount >= 0
        total += amount
        for j, a in character(m, p).items():
            remainder[j] -= amount * a
    assert not any(remainder.values())
    return total


def main():
    for p in (2, 3, 5, 7):
        b = [count(n, p, tilting) for n in range(31)]
        length = [count(n, p, simple) for n in range(31)]
        print(f"p={p}, n=0,...,30")
        print("  summands:", b)
        print("  lengths: ", length)
        if p == 2:
            assert b[1::2] == b[2::2]
            assert length[0:30:2] == length[1::2]
        if p == 3:
            assert length[30] == 284884666
            # V tensor V = 1 + Sym^2 V in the split Grothendieck ring.
            answer = sum((-1)**(12-j) * comb(12, j) * b[2*j] for j in range(13))
            assert answer == 42868
            print("  summands in (Sym^2 V)^12:", answer)


if __name__ == "__main__":
    main()
