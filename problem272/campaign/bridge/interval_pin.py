"""Direct small-set control for INTERVAL_PIN.md, Python >= 3.10."""
from functools import cache
from math import isqrt
from time import perf_counter


def remaining(n, a, b, count):
    """Return left strip, right strip, group bound, per-group cost."""
    x, y = a + 1, b + 1
    m = x * y - count
    h, r = m // y, m // x
    groups = m + h * r - (1 + isqrt(4 * m * h * r - 1) if m * h * r else 0)
    if (h + 1) * (r + 1) > m:
        groups = 0
    return h, r, groups, n - a - b - 1 + h + r


def by_residue(n, a, b, count, k):
    """Capped variant of (1). One entry per possible heavy step, then light."""
    h, r, groups, cost = remaining(n, a, b, count)
    if not groups or not cost:
        return 0
    missing = (a + 1) * (b + 1) - count
    heavy = 0
    light = []
    for d in range(h + r + 2, a + b + 1):
        lo = max(h + 1, d - b)
        hi = min(a, d - r - 1)
        size = max(0, hi - lo + 1)
        disc = d * d - 4 * missing
        if disc > 0:
            end = (d - 1 - isqrt(disc - 1)) // 2
            size -= max(0, min(hi, d - end - 1) - max(lo, end + 1) + 1)
        if size:
            heavy += 1
            if size > 1:
                sites = (cost + 2 * d - 2) // d
                light.append((size - 1, min(cost, k * (sites + isqrt(cost)))))
    rest = max(0, groups - heavy)
    total = min(groups, heavy) * cost
    for multiplicity, price in light:
        take = min(rest, multiplicity)
        total += take * price
        rest -= take
        if not rest:
            break
    return total


def slope(n, w, p0, root):
    """Integer coefficient in (6), with independent whole and single-site caps."""
    if not 0 <= w < n or min(p0, root) < 0:
        raise ValueError('invalid span or cap')
    if p0 <= root:
        return 0
    delta = p0 - root
    outer = n - w - 1
    low, high = 0, delta
    while low + 1 < high:
        price = (low + high) // 2
        area = (delta + price - 1) // price
        side = (w + 2) // 2 - 1 - isqrt(area - 1)
        if (side >= 2 and area <= side * (side - 1)
                and price * (side - area // side) >= root
                and price >= outer and (
                    (price - outer) * (side - 1) >= 2 * area or (
                        4 * area < side * side
                        and outer * (side * side - 4 * area) * (side - 1)
                        >= 2 * area * side * side))):
            high = price
        else:
            low = price
    return high


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def ap(points):
    values = tuple(bits(points))
    return bool(values) and len({b - a for a, b in zip(values, values[1:])}) <= 1


def exterior(n, a, b, actual, kinds, ok, best):
    """Check (3) and (4) with exact missing cell sets, no cap on defect."""
    left = min(x for x, _ in actual)
    right = min(y for _, y in actual)
    xspan, yspan = a - left, b - right
    X, Y = xspan + 1, yspan + 1
    D, M = n - a - b - 1, X * Y - len(actual)
    active = [(i, j, best(ok & field)) for (i, j), field in kinds.items()
              if ok & field and i > left and j > right]
    if not active:
        return 0
    if not xspan or not yspan:
        raise ValueError(('zero span', actual, active))
    south = {(x, y) for i, j, _ in active
             for x in range(left, i) for y in range(right, j)}
    north = {(x, y) for x in range(left, a + 1) for y in range(right, b + 1)
             if not any(i >= x and j >= y for i, j in actual)}
    u, E = len(south), len(north)
    amount = sum(w for _, _, w in active)
    prod, add = xspan * yspan, xspan + yspan
    if (max(u, E) > M or u + E > M + (M // X) * (M // Y)
            or amount * prod > u * (D * prod + add * E)):
        raise ValueError(('area', actual, active))
    if 4 * M < X * Y:
        if len(north & south) * X * Y > 4 * M * E:
            raise ValueError(('overlap', actual, active))
        if D * (X * Y - 4 * M) * prod >= add * M * X * Y and amount > M * D:
            raise ValueError(('corollary', actual, active))
    return 1


def list_control():
    """Compare the arithmetic grouping with direct candidate enumeration."""
    for n, a, b, missing in ((805, 300, 300, 1000), (805, 338, 350, 425),
                             (400, 111, 178, 1253), (207, 9, 80, 31)):
        count = (a + 1) * (b + 1) - missing
        h, r, groups, cost = remaining(n, a, b, count)
        sizes = {}
        for i in range(h + 1, a + 1):
            for j in range(r + 1, b + 1):
                if i * j <= missing:
                    sizes[i + j] = sizes.get(i + j, 0) + 1
        for k in range(1, 9):
            bills = []
            for d, length in sizes.items():
                sites = (cost + 2 * d - 2) // d
                bills.append(cost)
                bills.extend([min(cost, k * (sites + isqrt(cost)))] * (length - 1))
            if sum(sorted(bills, reverse=True)[:groups]) != by_residue(n, a, b, count, k):
                raise ValueError(('list', n, a, b, missing, k))


def check(n):
    legal = [ap(i) for i in range(1 << n)]
    rows = [i for i in range(1, 1 << n) if not legal[i]]
    weight = [s.bit_count() - max(t.bit_count() for t in range(1, 1 << n)
                                  if legal[t] and t & s == t) for s in rows]
    graph = [sum(1 << i for i, t in enumerate(rows) if legal[s & t]) for s in rows]

    @cache
    def best(mask):
        if not mask:
            return 0
        bit = mask & -mask
        pos = bit.bit_length() - 1
        rest = mask ^ bit
        return max(best(rest), weight[pos] + best(rest & graph[pos]))

    @cache
    def size_only(mask):
        if not mask:
            return 0
        bit = mask & -mask
        rest = mask ^ bit
        return max(size_only(rest), 1 + size_only(rest & graph[bit.bit_length() - 1]))

    families = groups = positive = actual_positive = 0
    for c in range(n):
        cells = [(x, y) for x in range(c + 1) for y in range(n - c) if x + y]
        compatible = []
        for x, y in cells:
            interval = ((1 << (x + y + 1)) - 1) << (c - x)
            compatible.append(sum(1 << i for i, s in enumerate(rows)
                                  if legal[s & interval]))
        kinds = {}
        for idx, s in enumerate(rows):
            if s & (1 << c):
                continue
            left = [z for z in bits(s) if z < c]
            right = [z for z in bits(s) if z > c]
            pair = (c - max(left) if left else n, min(right) - c if right else n)
            kinds[pair] = kinds.get(pair, 0) | (1 << idx)

        valid = [(1 << len(rows)) - 1]
        for mask in range(1, 1 << len(cells)):
            families += 1
            first = mask & -mask
            ok = valid[mask ^ first] & compatible[first.bit_length() - 1]
            valid.append(ok)
            if not ok:
                continue
            actual = [cells[z] for z in bits(mask)]
            a = max(x for x, y in actual)
            b = max(y for x, y in actual)
            actual_positive += exterior(n, a, b, actual, kinds, ok, best)
            h, r, limit, cost = remaining(n, a, b, len(actual))
            total = seen = units = 0
            for (i, j), field in kinds.items():
                if i <= h or j <= r or not ok & field:
                    continue
                groups += 1
                seen += 1
                if i > a or j > b:
                    raise ValueError(('outside', n, c, actual, i, j))
                xx = max(x for x, y in actual if y >= j)
                yy = max(y for x, y in actual if x >= i)
                amount = best(ok & field)
                if not amount <= n - 1 - max(i, xx) - max(j, yy) <= cost:
                    raise ValueError(('group', n, c, actual, i, j, amount))
                total += amount
                units += size_only(ok & field)
            if seen > limit or total > limit * cost:
                raise ValueError(('total', n, c, actual, seen, total, limit, cost))
            if units and units > by_residue(n, a, b, len(actual), 1):
                raise ValueError(('residue', n, c, actual, units))
            positive += total > 0
    return families, groups, positive, actual_positive


if __name__ == '__main__':
    start = perf_counter()
    list_control()
    print('n interval collections | eligible groups | positive with strip | positive with core')
    for size in range(1, 8):
        print(size, *check(size))
    print('seconds', round(perf_counter() - start, 3))
