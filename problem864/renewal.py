"""Finite audit of the discrete triangular smoothing calculation.

Run from the root with python3 -O problem864/renewal.py. All numerical
comparisons are exact. D denotes the width of the containing interval [0,D].
"""

from fractions import Fraction as F
from itertools import combinations_with_replacement

MAX_M = 20
MAX_D = 50


def require(condition, label, *case):
    if not condition:
        raise ArithmeticError(label, *case)


def renewal(m):
    """Build the recurrence directly, padding U by zero at negative indices."""
    data = [F(0)] * m
    for _ in range(MAX_D + m + 1):
        data.append(1 + sum(data[-m:]) / m)
    u = data[m:]
    z = [(m + 1) * (right - left) - 1 for left, right in zip(u, u[1:])]
    residual = [v - F(2 * (3 * t + m + 2), 3 * (m + 1)) for t, v in enumerate(u)]
    for t, err in enumerate(residual):
        require(abs(err) <= F(3, 2 ** (t // m)), "decay", m, t)
        if t >= m:
            previous = sum((m - i) * residual[t - m + i - 1] for i in range(1, m + 1))
            require(err * m * m == previous, "contraction", m, t)
        else:
            require(u[t] == F(m + 1, m) ** t, "initial", m, t)
    return u, z


def audit_table(m, u, z):
    f = [F(2 * (m - j), m * (m + 1)) for j in range(m)]
    require(sum(f) == 1, "mass", m)
    require(sum(x*x for x in f) == F(2 * (2*m + 1), 3*m*(m + 1)), "norm", m)
    norms = []
    for d in range(MAX_D + 1):
        t = d + m
        values = u[d:t]
        mean = sum(values) / m
        variance = sum((v - mean)**2 for v in values) / m
        norm = sum(v*v for v in z[:t])
        require(mean == u[t] - 1, "mean", m, d)
        require(sum(i*v for i, v in enumerate(values, 1)) == m*t, "moment", m, d)
        require(norm == t - (m + 1) * variance, "variance identity", m, d)
        error = F(6 * (m + 1), 2 ** (d // m))
        require(norm <= d + F(2*m + 1, 3) + error, "norm bound", m, d)
        for a in range(d + 1):
            coverage = sum(f[j] * z[t - 1 - a - j] for j in range(m))
            require(coverage == 1, "cover", m, d, a)
        norms.append(norm)
    return norms


def core(points):
    pairs = {}
    for a, b in combinations_with_replacement(points, 2):
        pairs.setdefault(a + b, []).append((a, b))
    repeated = [v for v in pairs.values() if len(v) > 1]
    if len(repeated) > 1:
        return None
    return {x for group in repeated for pair in group for x in pair}


def below(a, b, bound):
    """Exact comparison a + b sqrt(2) <= bound for nonnegative b."""
    return b >= 0 and bound >= a and (bound - a)**2 >= 2*b*b


def audit_set(m, d, points, marked, norm):
    # Store coefficients of 1 and 1/sqrt(2), clearing the kernel denominator.
    # This permits squaring the smoothed counts without floating-point values.
    denom = m*(m + 1)//2
    signals = [[0] * (d + m) for _ in range(2)]
    for a in points:
        row = signals[int(a in marked)]
        for j in range(m):
            row[a+j] += m - j
    r = len(marked)
    b = len(points) - r
    q = b + F(r, 2)
    rational = sum(F(2*x*x + y*y, 2) for x, y in zip(*signals))
    radical = sum(x*y for x, y in zip(*signals))
    cap = denom**2 + (q - 1) * sum(i*i for i in range(1, m + 1))
    require(below(rational, radical, cap), "kernel capacity", m, d, points)
    require(below(b*b + F(r*r, 2), b*r, norm * cap / denom**2), "bound", m, d, points)
    # A step with no incoming mark loses one unit per active triangular kernel.
    for x in range(d + m - 1):
        if x + 1 not in points:
            for j, row in enumerate(signals):
                count = sum(x-m < a <= x and (a in marked) == j for a in points)
                require(row[x] - row[x+1] == count, "step", m, d, points, x)
    # Check increments over all integers, including steps crossing either end.
    # Here unweighted kernels still have the denominator m*(m+1)/2 cleared.
    signal = dict(enumerate(map(sum, zip(*signals))))
    prefix = {0: 0}
    for x in range(d + m):
        prefix[x+1] = prefix[x] + sum(x-m < a <= x for a in points)
    for h in range(1, d + 2):
        for x in range(-h, d + m):
            arrivals = sum(x < a <= x+h for a in points)
            exits = prefix[min(d+m, x+h)] - prefix[max(x, 0)]
            change = signal.get(x+h, 0) - signal.get(x, 0)
            require(change == m*arrivals - exits, "increment", m, d, points, h, x)


def audit_boxes(d, points):
    """Directly count sliding boxes, endpoint crossings and missing differences."""
    for h in range(1, d + 2):
        counts = {x: sum(x < a <= x+h for a in points) for x in range(-h, d+1)}
        crosses = sum(counts[x] * (int(x < 0) + int(d-h <= x < d)) for x in counts)
        expected = sum(max(0, h-a) + max(0, h-d+a) for a in points)
        require(crosses == expected, "endpoint overlap", d, points, h)
        missing = 0
        for j in range(1, h):
            multiplicity = sum(a+j in points for a in points)
            require(multiplicity <= 2, "multiplicity", d, points, j)
            missing += (h-j)*(2-multiplicity)
        expected = h*len(points) + 2*h*(h-1) - 2*missing
        require(sum(c*c for c in counts.values()) == expected, "box identity", d, points, h)


def samples():
    # Exhaust all masks in [0,6], then include examples with slack on both ends.
    for mask in range(128):
        points = tuple(i for i in range(7) if mask & (1 << i))
        if (marked := core(points)) is not None:
            yield 6, points, marked
    for d, points in ((0, (0,)), (50, (7, 8, 9, 12)), (50, (8, 9, 11, 13, 14))):
        marked = core(points)
        require(marked is not None, "sample", points)
        yield d, points, marked


def main():
    require(core((0, 1, 2, 3)) is None, "two repeated sums")
    require(core((0, 1, 2, 5)) == {0, 1, 2}, "midpoint and outsider")
    require(core((0, 1, 3, 4)) == {0, 1, 3, 4}, "no midpoint")
    require(not below(1, 0, 0) and not below(0, 1, 1) and below(0, 2, 3), "comparison")
    sets = list(samples())
    for d, points, _ in sets:
        audit_boxes(d, points)
    for m in range(1, MAX_M + 1):
        u, z = renewal(m)
        norms = audit_table(m, u, z)
        for d, points, marked in sets:
            audit_set(m, d, points, marked, norms[d])
    print(f"m=1..{MAX_M} D=0..{MAX_D} tables={MAX_M*(MAX_D+1)} "
          f"covers={MAX_M*(MAX_D+1)*(MAX_D+2)//2}")
    print(f"eligible_masks_0_to_6={len(sets)-3}/128 extra_sets=3 "
          f"kernel_capacity_tests={MAX_M*len(sets)}")
    boxes = sum(d + 1 for d, _, _ in sets)
    print(f"box_and_endpoint_tests={boxes} increment_tests={MAX_M*boxes}")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
