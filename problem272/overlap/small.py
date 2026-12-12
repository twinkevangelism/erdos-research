"""Cross-check the centre maxima by searching the full compatibility graph."""
from subprocess import check_output
import sys


def solve(n):
    ap = {0}
    for a in range(n):
        for d in range(1, n+1):
            t = 0
            for b in range(a, n, d):
                t += 1 << b
                ap.add(t)
    ap.remove(0)
    best = [0]*n
    tested = 0
    for i in range(n):
        c = 1 << i
        rows = [s for s in range(1 << n) if s & c and s != c]
        adj = [sum(1 << j for j, t in enumerate(rows)
                   if t != s and s & t in ap) for s in rows]

        def search(active, count):
            best[k] = max(best[k], count)
            if count + active.bit_count() <= best[k]:
                return
            vertices = []
            remaining = active
            color = 0
            while remaining:
                color += 1
                choices = remaining
                while choices:
                    bit = choices & -choices
                    v = bit.bit_length() - 1
                    vertices.append((v, color))
                    remaining ^= bit
                    choices &= remaining & ~adj[v]
            for v, color in reversed(vertices):
                if count + color <= best[k]:
                    return
                active ^= 1 << v
                search(active & adj[v], count + 1)

        for avoider in range(1 << n):
            k = avoider.bit_count()
            if k < 2 or avoider & c:
                continue
            tested += 1
            A = sum(1 << j for j, s in enumerate(rows) if avoider & s in ap)
            search(A, 0)
    results = check_output([sys.argv[1],str(n),'witness'],text=True)
    records = [list(map(int, row.split())) for row in results.splitlines()]
    if [r[2] for r in records] != best[2:]:
        raise ValueError((n, records, best))
    for m, k, size, point, B, *through in records:
        root = 1 << (point-1)
        if not (n == m and B.bit_count() == k and not B & root
                and size == len(through) == len(set(through))
                and all(s & root and s & B in ap for s in through)
                and all(s & t in ap for s in through for t in through if s != t)):
            raise ValueError("invalid witness")
    print(n, tested, best[2:],flush=True)


if __name__ == '__main__':
    for n in range(3, 11):
        solve(n)
