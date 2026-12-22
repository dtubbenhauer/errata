"""Check the two examples for Section 9 of arXiv:1111.0609v3.

Run with Python 3.9 or later. Only resolution circle counts are needed.
The r-th crossing occurs twice in the words, under first and over second.
Use 0 for the oriented smoothing of a positive crossing, 1 for a negative one.
"""

from collections import Counter, defaultdict
from itertools import combinations
from math import comb


def resolutions(words, negative):
    """Return the number of circles for every set of 1-smoothings."""
    visits = defaultdict(list)
    for component, word in enumerate(words):
        for i, label in enumerate(word):
            incoming = (component, i)
            outgoing = (component, (i + 1) % len(word))
            visits[label].append((incoming, outgoing))

    n = len(visits)
    assert all(len(pair) == 2 for pair in visits.values())
    assert set(negative) <= set(visits)
    for r in range(n + 1):
        for state in combinations(sorted(visits), r):
            # Each arc between consecutive visits starts in its own component.
            blocks = [{arc} for pair in visits.values() for arc, _ in pair]
            for label, ((a, b), (c, d)) in visits.items():
                oriented = (label in state) == (label in negative)
                for x, y in (((a, d), (b, c)) if oriented else ((a, c), (b, d))):
                    left = next(block for block in blocks if x in block)
                    right = next(block for block in blocks if y in block)
                    if left is not right:
                        blocks.remove(right)
                        left.update(right)
            yield ''.join(state), len(blocks)


def count(words, negative, quantum_degree):
    """Compute the Euler polynomial and chain generators in one quantum degree."""
    n = sum(map(len, words)) // 2
    euler = Counter()
    generators = defaultdict(list)
    circles = dict(resolutions(words, negative))
    assert len(circles) == 2**n
    for state, k in circles.items():
        i = len(state) - len(negative)
        for x in range(k + 1):  # x circles labelled X, the rest labelled 1
            j = i + n - 2 * len(negative) + k - 2 * x
            multiplicity = comb(k, x)
            euler[j] += (-1 if i % 2 else 1) * multiplicity
            if j == quantum_degree:
                generators[i].extend([(state, k, x)] * multiplicity)
    polynomial = {j: euler[j] for j in sorted(euler) if euler[j]}
    return polynomial, generators, circles


def check_knots():
    p, a, _ = count(["1234152345"], "", 5)
    q, b, _ = count(["121345265436"], "", 5)
    assert p == q == {3: 1, 4: -1, 5: 1, 6: 1, 9: 1, 10: -1, 12: 1, 13: -1}
    assert a[2] == [("15", 2, 2)] and b[2] == [("26", 3, 3)]
    assert not a[3] and not b[3]
    # For A, splitting the X on state 1 hits the sole target with coefficient ±1.
    assert a[1] == [("1", 1, 1), ("5", 1, 1)]
    # For B, neither state 2 nor 6 has a generator here. No edge can hit state 26.
    assert b[1] == [("3", 2, 2), ("4", 2, 2), ("5", 2, 2)]
    print("Knots: Euler coefficients", p, "and H^(2,5) ranks 0, 1.")


def check_links():
    words = ["1234", "135245"]
    p, a, circles = count(words, "", 6)
    q, b, _ = count(words, "5", 6)
    assert p == q == {4: 1, 6: 2, 8: 1}
    assert not a[-1] and a[0] == [("", 1, 0)]
    # Every outgoing saddle is one-to-one, hence zero for ordinary Khovanov theory.
    assert all(circles[c] == 1 for c in "12345")
    assert not b[0]
    print("Links: Euler coefficients", p, "and H^(0,6) ranks 1, 0.")


if __name__ == "__main__":
    check_knots()
    check_links()
