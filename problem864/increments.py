"""Finite integer checks of increment and window identities in SECONDARY.md.

Exhaust all sets of diameter 1..8 with both endpoints marked. These checks
do not estimate any limit or prove the asymptotic diameter bound.
"""

from collections import Counter
from itertools import combinations

MAX_B = 8


def require(condition, label, *case):
    if not condition:
        raise ArithmeticError(f"{label} failed at {case}")


def count(marks, x, width):
    return sum(x < a <= x + width for a in marks)


def check_windows(marks, rho, gamma, width):
    """C_x counts marks in (x, x+width]. All nonzero terms have -width <= x < B."""
    B, n = marks[-1], len(marks)
    C = {x: count(marks, x, width) for x in range(-width, B)}
    deficit = sum((width - d) * (gamma - rho[d]) for d in range(1, width))
    expected = width * n + gamma * width * (width - 1) - 2 * deficit
    require(sum(c * c for c in C.values()) == expected, "window squares", marks, width)

    edge = sum(c for x, c in C.items() if x < 0 or B - width <= x < B)
    expected = sum(max(0, width - a) + max(0, width - B + a) for a in marks)
    require(edge == expected, "endpoint counts", marks, width)


def renewal_table(T, m):
    """Compute G = D Z with D=m^T. U[t] here is D times the renewal sequence."""
    D = m**T
    U = [D]
    for t in range(1, T + 1):
        mean, rem = divmod(sum(U[max(0, t - m):t]), m)
        require(rem == 0, "integer scale", T, m, t)
        U.append(D + mean)
    G = [(m + 1) * (U[t + 1] - U[t]) - D for t in reversed(range(T))]
    return D, G


def check_increments(marks, m):
    B, n = marks[-1], len(marks)
    T = B + m
    # F = m J S with J=(m+1)sqrt(gamma)/2. Both F and G vanish off [0,T).
    F = [sum(m - (x - a) for a in marks if 0 <= x - a < m) for x in range(T)]
    padded = [0] + F + [0]
    for x in range(-1, T):
        slope = padded[x + 2] - padded[x + 1]
        rhs = m * int(x + 1 in marks) - count(marks, x - m, m)
        require(slope == rhs, "triangle increment", marks, m, x)

    D, G = renewal_table(T, m)
    norm = sum(g * g for g in G)
    dot = sum(f * g for f, g in zip(F, G))
    require(norm > 0 and 2 * dot == n * m * (m + 1) * D, "projection", marks, m)
    # E = m J ||G||^2 (S - lambda Z), so the averaged bound scales by a square.
    E = [norm * f - dot * g for f, g in zip(F, G)]
    energy = sum(e * e for e in E)
    pair_sum = 0
    shifts = []
    # A common x range [-T-1,T) includes every support even for L=T+1.
    for L in range(T + 2):
        new = [E[x + L] if 0 <= x + L < T else 0 for x in range(-T - 1, T)]
        # Half of the ordered double sum equals the sum over i < j.
        for old in shifts:
            pair_sum += sum((a - b) ** 2 for a, b in zip(new, old))
        shifts.append(new)
        slack = (L + 1) ** 2 * energy - pair_sum
        require(slack >= 0, "averaged bound", marks, m, L)
        require(slack == sum(sum(col) ** 2 for col in zip(*shifts)),
                "averaged identity", marks, m, L)


def main():
    by_gamma = Counter()
    windows = projections = increments = averages = 0
    for B in range(1, MAX_B + 1):
        for size in range(B):
            for interior in combinations(range(1, B), size):
                marks = (0, *interior, B)
                rho = Counter(y - x for x, y in combinations(marks, 2))
                gamma = max(rho.values())
                by_gamma[gamma] += 1
                for width in range(1, B + 1):
                    check_windows(marks, rho, gamma, width)
                    windows += 1
                for m in range(1, B + 2):
                    check_increments(marks, m)
                    projections += 1
                    increments += B + m + 1
                    averages += B + m + 2
    require(sum(by_gamma.values()) == 2**MAX_B - 1, "set coverage")
    print(f"B=1..{MAX_B}, endpoints included, sets by exact gamma: {dict(sorted(by_gamma.items()))}")
    print(f"Passed {windows} window pairs (width=1..B), {projections} projections (m=1..B+1),")
    print(f"{increments} increments (x=-1..T-1), {averages} averaged checks (L=0..T+1).")


if __name__ == "__main__":
    main()
