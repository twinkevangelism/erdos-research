"""Verify the correction through order nine by a separate finite search."""
from itertools import combinations


def ap(s):
    a = sorted(s)
    return bool(a) and all(z - y == y - x for x, y, z in zip(a, a[1:], a[2:]))


def subsets(v, start):
    for k in range(start, len(v) + 1):
        for t in combinations(v, k):
            yield frozenset(t)


def best(rows):
    # All rooted triples meeting B are mutually compatible. For a chosen
    # subfamily of larger non-APs, a triple is lost exactly when it is a
    # non-AP subset of a chosen row. A row causing any unique loss may
    # be removed without decreasing the excess over the triple count.
    # Test uniqueness only against rows that could coexist with this one.
    # A bad pair can be shared only inside an AP subset of the row.

    def visit(candidates, lost, size):
        ans = size - len(lost)
        while candidates:
            row = candidates.pop()
            rest = [r for r in candidates if ap(r & row)]
            ans = max(ans, visit(rest, lost | rows[row], size + 1))
        return ans

    return visit(list(rows), set(), 0)


def check(n, supports):
    cases = positive = maximum = 0
    for v in supports:
        bad = [frozenset(p) for p in combinations(v, 2) if not ap(set(p) | {0})]
        larger = {s | {0}: [p for p in bad if p <= s]
                  for s in subsets(v, 3) if not ap(s | {0})}
        unshared = {}
        for r, pairs in larger.items():
            good_subsets = [z | {0} for z in subsets(r - {0}, 3) if ap(z | {0})]
            unshared[r] = [p for p in pairs if not any(p <= z for z in good_subsets)]
        for b in subsets(v, 1):
            s = v - b
            cap = sum((2*h in b) * ((-2*h in s) + (4*h in s))
                      + (3*h in b and 2*h in s and h % 2 == 0
                         and 3*h//2 in s and -3*h in s and 6*h in s)
                      for h in s)
            rows = {r: {p for p in bad_here if p & b}
                    for r, bad_here in larger.items()
                    if ap(r & b) and not any(p & b for p in unshared[r])}
            score = best(rows)
            if not score == cap <= max(0, 2 * len(s) - 3):
                raise ValueError((n, a, b, score, cap))
            cases += 1
            positive += score > 0
            maximum = max(maximum, score)
    return n, cases, positive, maximum


if __name__ == "__main__":
    print("order  root/avoider choices  positive excess  largest excess")
    for n in range(3, 10):
        print(*check(n, (set(range(-a, n-a)) - {0} for a in range(n))), flush=True)
    print(*check("sparse", [{-6, 2, 3, 4, 6, 12}]))
