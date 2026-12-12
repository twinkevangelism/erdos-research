"""Compare both generated roles to trial division, independently of the wheels."""

import subprocess
import sys
from pathlib import Path


def odd_ok(x):
    while x % 2 == 0:
        x //= 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            if x % (d*d):
                return False
            while x % d == 0:
                x //= d
        d += 2
    return x == 1


def expected(end, filtered):
    rows = set()
    for x in range(2, end):
        if not odd_ok(x):
            continue
        for role, start in [('L', x-1), ('R', x-2)]:
            if not 1 <= start <= end-3:
                continue
            product = start * (start+1) * (start+2) * (start+3)
            if filtered and any(product % p == 0 and product % (p*p) != 0
                                for p in (3, 5, 7, 11, 13, 17, 19, 23, 29)):
                continue
            rows.add((role, start))
    rows.update([('pair', a) for role, a in rows if role == 'L' and ('R', a) in rows])
    return rows


def main(binary):
    for end in (4, 5, 11, 17, 81, 100_000):
        for mode in ('--roles', '--unfiltered'):
            baseline = expected(end, mode == '--roles')
            if end == 11 and mode == '--unfiltered' and ('pair', 7) not in baseline:
                raise ValueError('8,9 must form a middle pair')
            for step in (1, 7, 1000):
                out = subprocess.check_output([binary, str(end), str(step), '1', mode], text=True)
                *rows, totals = out.splitlines()
                actual = [(r, int(a)) for r, a in map(str.split, rows)]
                if len(actual) != len(baseline) or set(actual) != baseline:
                    raise ValueError((end, step, mode, set(actual) ^ baseline))
                if not totals.endswith(' hits=0'):
                    raise ValueError(totals)
            print(end, mode, len(baseline), 'role and pair records verified')


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve())
