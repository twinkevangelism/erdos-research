"""Two-out-of-three transversal theorem. Uses Python 3.10+ and no packages."""
from functools import cache
from itertools import combinations
from math import comb, gcd


def require(ok, case):
    if not ok:
        raise ValueError(case)


def H(n):
    return 1+comb(n, 2)


def small(n):
    # Enumerate sets by bit masks. Bound compatible subfamilies by
    # partitioning candidates into pairwise incompatible colour classes.
    ap = set()
    for i in range(n):
        for d in range(1, n+1):
            t = 0
            for j in range(i, n, d):
                t |= 1 << j
                ap.add(t)
    sets = range(1 << n)
    adj = [sum(1 << t for t in sets if s != t and s & t in ap) for s in sets]

    def upper(live, cap):
        if live.bit_count() <= cap:
            return True
        if cap <= 0:
            return False
        rest = live
        for _ in range(cap):
            allowed = rest
            while allowed:
                bit = allowed & -allowed
                rest ^= bit
                allowed &= rest & ~adj[bit.bit_length()-1]
            if not rest:
                return True
        while rest:
            bit = rest & -rest
            live ^= bit
            rest ^= bit
            if not upper(live & adj[bit.bit_length()-1], cap-1):
                return False
        return True

    for t in combinations(range(n), 3):
        triple = sum(1 << i for i in t)
        rows = sum(1 << s for s in sets if (s & triple).bit_count() >= 2)
        require(upper(rows, H(n)), (n, t))
    print(n, "all triples checked by graph colouring")


@cache
def divisors(k):
    return tuple(i for i in range(1, k+1) if k % i == 0)


@cache
def width(g):
    # This function is called only with g <= 24. A non-prime-power
    # in this range is p^a q with distinct primes, after reordering.
    require(1 <= g <= 24, g)
    return 1 if all(a % b == 0 or b % a == 0
                    for a, b in combinations(divisors(g), 2)) else 2


def medium(n):
    @cache
    def exterior(x, y, l, r):
        return sum(width(gcd(y-x, abs(z-x))) for z in range(1, n+1)
                   if z < l or z > r)

    @cache
    def contain(a, b, step_bound):
        return sum((1+(a-1)//d)*(1+(n-b)//d) for d in divisors(step_bound))

    worst = 0
    for a, b, c in combinations(range(1, n+1), 3):
        pairs = ((a, b), (a, c), (b, c))
        count = (sum(contain(x, y, y-x) for x, y in pairs)
                 - 2*contain(a, c, gcd(b-a, c-b)))
        if count + 3*(n-2) <= H(n):
            continue
        require(n <= 25, (n, a, b, c))
        both = a*(n-c+1)
        scores = [count-i for i in range(both+1)]
        for x, y in pairs:
            # Cost of j non-AP rows through x,y, in missing intervals
            # covering all three points and covering just x,y.
            total = [0]*(n-1)
            only = [0]*(n-1)
            for l in range(1, x+1):
                for r in range(y, n+1):
                    bound = exterior(x, y, l, r)
                    if bound <= n-3:
                        (total if l <= a and c <= r else only)[bound+1] += 1
            extra = [0]*(both+1)
            for j in range(1, n-1):
                total[j] += total[j-1]
                only[j] += only[j-1]
                extra[total[j]] = max(extra[total[j]], j-only[j])
            for i in range(both+1):
                if i:
                    extra[i] = max(extra[i], extra[i-1])
                scores[i] += extra[i]
        worst = max(worst, max(scores))
        require(max(scores) <= H(n), (n, a, b, c, max(scores)))
    print(n, "all triples passed, refined bound when needed", worst or "-")


if __name__ == "__main__":
    for n in range(3, 10):
        small(n)
    for n in range(10, 50):
        medium(n)
    for n in range(50, 128):
        bound = 3 + 3*(n-2) + sum(((n-1)//d+2)**2//4-3
                                  for d in range(1, (n-1)//2+1))
        require(bound <= H(n), (n, bound))
    print("All checks passed through 127.")
