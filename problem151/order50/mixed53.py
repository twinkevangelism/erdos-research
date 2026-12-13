"""Apply the mixed-cost bound to the archived order-53 projection."""
from collections import Counter
from itertools import permutations
from pathlib import Path
from compatible import factory as compatible
from jump import PRICE, Q
from swaps import reduce_rows

HERE = Path(__file__).resolve().parent


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def labels(ds, traces):
    # Relabel the original supports by permuting columns of the incidence table.
    return {(''.join(ds[i] for i in perm), tuple(sorted(
        tuple(k for k, i in enumerate(perm) if int(s, 16) >> i & 1)
        for s in traces))) for perm in permutations(Q)}


def load():
    header, *lines = (HERE / 'compatible53.txt').read_text().splitlines()
    rows, seen = [], set()
    for line in lines:
        w, z, ds, traces, orbit, lo, hi = line.split()
        w, z, orbit = map(int, [w, z, orbit])
        images = labels(ds, traces)
        check(len(images) == orbit and not seen.intersection(images), line)
        check(sum(int(c, 16).bit_count()-1 for c in traces) == w, line)
        check(17+w+sum(map(int, ds)) == z, line)
        check(all(31 <= z+8-int(c) <= 34 for c in ds), line)
        seen.update(images)
        rows.append((w, z, ds, traces, orbit, int(lo), int(hi)))
    check((len(rows), len(seen)) == (260, 4666), len(seen))
    return header, rows


def factory(rows):
    old = compatible(rows)

    def refine(d, ms, adj, bound, table):
        if not old(d, ms, adj, bound, table):
            return False
        excess = [m.bit_count()-1 for m in ms]
        z = 17 + sum(d) + sum(excess)
        check(z <= 25 and sum(d) <= 2, (d, ms))
        single = [8-d[i]-sum(m >> i & 1 for m in ms) for i in Q]
        check(min(single) >= 0, (d, ms))
        lower = sum(PRICE[z+8-u] for u in d)
        repeat = sum(w*c for w, c in zip(excess, bound))
        upper = 14*z + 2*repeat + sum((1+u)*b for u, b in zip(d, single)) + excess.count(2)
        return lower <= upper
    return refine


def report(rows):
    grouped = Counter((r[0], r[1]) for r in rows)
    print(' '.join(f'{w}/{z}={n}' for (w, z), n in sorted(grouped.items())))
    print(len(rows), 'orbits', sum(r[4] for r in rows), 'labels')


def main():
    if not __debug__:
        raise SystemExit('Enable assertions for the archived projection')
    header, rows = load()
    small = [r for r in rows if r[1] <= 25]
    report(small)
    final = reduce_rows(small, factory)
    report(final)
    data = header + '\n' + ''.join(' '.join(map(str, r))+'\n' for r in final)
    path = HERE / 'mixed53.txt'
    if path.exists():
        check(path.read_text() == data, 'output differs from ledger')
    else:
        path.write_text(data)


if __name__ == '__main__':
    main()
