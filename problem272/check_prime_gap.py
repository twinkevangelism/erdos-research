"""Verify the finite inequalities in PRIME_GAP.md. No third-party packages."""

from math import comb, gcd, isqrt


def exact(limit=100):
    """All cuts h. Q includes every eligible coprime crossing."""
    tested = 0
    tight = []
    for total in range(3, limit + 1):
        for right in range(1, total + 1):
            left = total - right
            crossings = [0] * (right + 1)
            primitive = 0
            for i in range(-left, right):
                for j in range(i + 1, right + 1):
                    if not i or not j or gcd(i, j) != 1:
                        continue
                    primitive += 1
                    if i > 0 and j - i >= 2:
                        crossings[i] += 1
                        crossings[j] -= 1
            reserved = 0
            for h in range(right):
                reserved += crossings[h]
                y = right - h
                cells = (left + 1) * y - (h <= 1 and right >= 2)
                if not h:
                    cells -= 1 + (left >= 1)
                # Unaligned. Only step one can incur an extra U charge.
                u = max(0, y - 4) + (y >= 7)
                good_loss = (right >= 2) + (left >= 1)
                margin = primitive - good_loss - cells - reserved - u
                tested += 1
                if margin < 0:
                    raise ValueError(("unaligned", left, right, h, margin))
                if not margin:
                    tight.append(("U", left, right, h))
                if not h:
                    continue
                # Aligned and p does not divide the step.
                odds = (h + 1) // 2
                extra_two = comb(odds, 2) + comb((right + 1) // 2 - odds, 2)
                extra_odd = comb((h + 2) // 3, 2) + comb((y + 2) // 3, 2)
                extra = max(extra_two, extra_odd)
                margin = primitive - 1 - cells - reserved - extra
                tested += 1
                if margin < 0:
                    raise ValueError(("aligned", left, right, h, margin))
                if not margin:
                    tight.append(("E", left, right, h))
    print("Exact cuts", tested, "tight", tight)


def sieve(start=101, stop=400):
    primes = [p for p in range(2, stop + 1)
              if all(p % d for d in range(2, isqrt(p) + 1))]
    for t in range(start, stop + 1):
        lower = comb(t, 2) - sum(comb(t // p, 2) for p in primes)
        lower += sum(comb(max(0, t // (2 * p) - 1), 2)
                     for p in primes if p != 2)
        if 28 * (lower - 2) < 8 * t * t + 35 * t:
            raise ValueError((t, lower))
    print("Sieve orders", start, "through", stop)


if __name__ == "__main__":
    exact()
    sieve()
