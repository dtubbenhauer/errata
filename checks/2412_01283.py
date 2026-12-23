"""Recompute the first-row KL statistics in arXiv:2412.01283v3 for S5 to S7.

Run with Python 3.9 or later. No external packages or data are needed.
A polynomial is the tuple of its coefficients in ascending degree, without
trailing zeros. The empty tuple represents zero.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import factorial


def first_row(n, last_descent=False):
    # Integers index one-line permutations in lexicographic order, starting at 0.
    words = list(permutations(range(1, n + 1)))
    index = {w: j for j, w in enumerate(words)}
    length = [sum(a > b for i, a in enumerate(w) for b in w[i+1:]) for w in words]
    step = [[index[w[:i] + (w[i+1], w[i]) + w[i+2:]] for i in range(n-1)]
            for w in words]
    descent = [0] + [next(i for i in (reversed(range(n-1)) if last_descent
                                       else range(n-1)) if v[i] > v[i+1])
                     for v in words[1:]]

    @cache
    def below(w):
        # The subword criterion applied to a reduced word ending in s_i.
        if w == 0:
            return {0}
        i = descent[w]
        smaller = below(step[w][i])
        return smaller | {step[x][i] for x in smaller}

    @cache
    def corrections(v, i):
        # Only z < v with z*s_i < z and nonzero mu(z,v) contribute.
        terms = []
        for z in below(v):
            gap = length[v] - length[z]
            if gap % 2 and step[z][i] < z:
                poly = kl(z, v)
                shift = (gap + 1) // 2
                if len(poly) == shift:
                    terms.append((z, shift, poly[-1]))
        return terms

    @cache
    def kl(x, w):
        if x == w:
            return (1,)
        if x not in below(w):
            return ()
        i = descent[w]
        v, xs = step[w][i], step[x][i]
        c = int(xs < x)
        coeff = [0] * (length[w] + 1)

        def add(poly, shift, factor):
            for j, a in enumerate(poly):
                coeff[j + shift] += factor * a

        # Ordinary KL recursion at a right descent of w, with v = w*s_i.
        add(kl(xs, v), 1 - c, 1)
        add(kl(x, v), c, 1)
        for z, shift, mu in corrections(v, i):
            add(kl(x, z), shift, -mu)
        while coeff and coeff[-1] == 0:
            coeff.pop()
        assert coeff and coeff[0] == 1 and min(coeff) >= 0
        assert 2 * (len(coeff) - 1) < length[w] - length[x]
        return tuple(coeff)

    row = tuple(kl(0, w) for w in range(len(words)))
    if n == 7:
        column = index[6, 7, 3, 4, 5, 1, 2]
        assert column + 1 == 4265
        rows = {0, step[0][1], step[0][4], step[step[0][1]][4]}
        assert {kl(x, column) for x in rows} == {(1, 6, 14, 15, 7, 1)}
        assert {x for x in below(column) if sum(kl(x, column)) == 44} == rows
    for cached in (below, corrections, kl):
        cached.cache_clear()
    return row


def main():
    for n, count, total, maximum in [(5, 5, 12, 4), (6, 13, 58, 10), (7, 54, 536, 44)]:
        row = first_row(n)
        assert row == first_row(n, last_descent=True)
        counts = Counter(row)
        assert sum(counts.values()) == factorial(n)
        assert len(counts) == count
        assert sum(map(sum, counts)) == total
        assert max(map(sum, counts)) == maximum
        print(f"S{n}: {len(counts)} distinct, mean evaluation {Fraction(total, count)}, "
              f"max evaluation {maximum}")
        if n == 5:
            assert counts == {(1,): 88, (1, 1): 26, (1, 2): 4,
                              (1, 0, 1): 1, (1, 2, 1): 1}
            assert sum(Fraction(sum(p), len(p)) for p in counts) / count == Fraction(11, 10)
            print("S5 multiplicities:", dict(sorted(counts.items())))
    print("First and last right descents agree for every permutation.")


if __name__ == "__main__":
    main()
