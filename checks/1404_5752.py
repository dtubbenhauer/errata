"""Check the pairing in arXiv:1404.5752v3, Definition 5.40.

Take n=4, a cup, one positive (2,2) crossing, then a cap. Read the
operators in order of application, numbering strands from the right.
This checks one matrix entry using all 36 intermediate fillings.
Only integer polynomials are needed. Run with Python 3.9 or later.
"""
from collections import defaultdict
from itertools import combinations

# Each of the four components has a single row of length two.
X = ((1, 2), (3, 4), (1, 2), (3, 4))
T = ((1, 4), (3, 5), (1, 2), (3, 5))
S = ((1, 2), (3, 5), (1, 4), (3, 5))
Z = ((1, 3), (2, 4), (1, 3), (2, 4))
C = ((1, 2),) * 4  # F_2^(4) F_1^(4)
ZERO = (0,) * 8


def middle_fillings():
    # At each step move the indicated number of colours one place.
    # A colour can move exactly when its row has the required length.
    def grow(rows, step):
        if step == 5:
            yield rows
            return
        length, count = ((0, 2), (1, 1), (0, 2), (1, 1), (1, 2))[step]
        available = [i for i, row in enumerate(rows) if len(row) == length]
        for group in combinations(available, count):
            yield from grow(tuple(row + (step + 1,) if i in group else row
                                  for i, row in enumerate(rows)), step + 1)
    return list(grow(((),) * 4, 0))


def sorting_word(rows, dual=False):
    # Standardise repeats. In the dual construction reverse the order
    # of the components for both standardisation and the initial tableau.
    if dual:
        rows = rows[::-1]
    labels = sum(rows, ())
    order = sorted(range(8), key=labels.__getitem__)
    word = []
    for box in range(8):
        pos = order.index(box)
        while pos > box:
            word.append(pos)
            order[pos - 1], order[pos] = order[pos], order[pos - 1]
            pos -= 1
    return tuple(word)


def crossing(p, colours, position):
    """Apply one KLR crossing to the sparse polynomial p."""
    i = position - 1
    a, b = colours[i:i + 2]
    result = defaultdict(int)
    for powers, coefficient in p.items():
        x, y = powers[i:i + 2]
        left, right = powers[:i], powers[i + 2:]
        if a == b:  # divided difference (1 - s_i)/(x_i - x_{i+1})
            for j in range(min(x, y), max(x, y)):
                term = left + (j, x + y - 1 - j) + right
                result[term] += coefficient if x > y else -coefficient
        elif a < b:  # (x_{i+1} - x_i) s_i
            result[left + (y + 1, x) + right] -= coefficient
            result[left + (y, x + 1) + right] += coefficient
        else:  # s_i
            result[left + (y, x) + right] += coefficient
    colours[i:i + 2] = [b, a]
    return {key: value for key, value in result.items() if value}


def pairing(source, target, local):
    # The two canonical fillings have identical dot exponents after
    # reversing the order for the dual. Zero denotes a dotted identity.
    bottom = sorting_word(C)
    top = sorting_word(C, dual=True)
    word = (bottom + (0,) + sorting_word(source)[::-1] + local
            + sorting_word(target, dual=True) + (0,) + top[::-1])
    # The two final four-strand merges act by longest divided differences.
    word += (1, 2, 1, 3, 2, 1, 5, 6, 5, 7, 6, 5)
    colours = [1] * 4 + [2] * 4
    p = {ZERO: 1}
    for k in word:
        if k:
            p = crossing(p, colours, k)
        else:
            assert colours == [1, 2] * 4
            dots = (3, 0, 2, 0, 1, 0, 0, 0)
            p = {tuple(i + j for i, j in zip(term, dots)): v
                 for term, v in p.items()}
    assert colours == [1] * 4 + [2] * 4
    # The closed endomorphism is a scalar. Positive-degree symmetric
    # terms vanish in the cyclotomic quotient at the extremal weight.
    return p.get(ZERO, 0)


def solve(matrix, column):
    """The elimination pivots in this example are all 1."""
    augmented = [row + [b] for row, b in zip(matrix, column)]
    for i, pivot in enumerate(augmented):
        assert pivot[i] == 1
        for j, current in enumerate(augmented):
            if i != j and current[i]:
                augmented[j] = [a - current[i] * b for a, b in zip(current, pivot)]
    return [row[-1] for row in augmented]


def main():
    # Merge each thickness-two pair in the source. Then move one
    # 2 across both 1s and, for d1, merge the two resulting 2s.
    identity = (1, 4, 7)
    d0 = (1, 3, 5, 7, 4, 5)
    d1 = (1, 4, 7, 3, 4, 5)
    fillings = middle_fillings()
    assert len(set(fillings)) == len(fillings) == 36
    gram = [[pairing(u, v, identity) for u in fillings] for v in fillings]
    indices = [fillings.index(u) for u in (T, S)]
    block = [[gram[i][j] for j in indices] for i in indices]
    assert block == [[1, 0], [1, 1]]
    assert all(g[i] == 1 for i, g in enumerate(gram))
    column = [pairing(X, v, d0) for v in fillings]
    row = [pairing(u, Z, d1) for u in fillings]
    assert {v: c for v, c in zip(fillings, column) if c} == {T: 1, S: 1}
    assert [row[i] for i in indices] == [0, 1]
    raw = sum(a * b for a, b in zip(row, column))
    coordinates = solve(gram, column)
    assert coordinates == [int(u == T) for u in fillings]
    corrected = sum(a * b for a, b in zip(row, coordinates))
    assert raw == 1 and corrected == 0
    print("Gram submatrix (dual rows, ordinary columns)", block)
    print("Entry (Z, X) of the raw product", raw)
    print("Entry after changing coordinates", corrected)


if __name__ == "__main__":
    main()
