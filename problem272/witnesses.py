"""Generate and validate the claimed lower bounds with the independent checker."""
import argparse
from itertools import combinations
from math import comb
from pathlib import Path
import json
from checker import read_witness, verify_witness


def mask(points):
    return sum(1 << (x-1) for x in points)


def construct(n, starred):
    m = (n+1)//2
    others = [x for x in range(1, n+1) if x != m]
    family = {mask([m, *s]) for j in (1, 2) for s in combinations(others, j)}
    if not starred:
        family.add(mask(others))
    else:
        family.add(mask([m]))
        for d in range(1, (n-1)//4 + 1):
            row = [m+i*d for i in range(-2, 3)]
            family.remove(mask([m-2*d, m, m+d]))
            family.remove(mask([m-d, m, m+2*d]))
            family.update(mask(w) for w in (row, row[1:], row[:-1]))
    return dict(n=n, size=len(family), masks=sorted(family))


def run(write):
    for starred, orders in ((True, range(9, 15)), (False, (13, 14))):
        for n in orders:
            name = ('star' if starred else 'nonstar') + str(n) + '.json'
            path = Path(__file__).with_name('evidence') / name
            expected = 1 + comb(n, 2) + ((n-1)//4 if starred else 0)
            built = construct(n, starred)
            if write:
                path.write_text(json.dumps(built) + '\n', encoding='utf-8')
            obj = read_witness(path)
            check = verify_witness(obj, n, expected)
            if obj != built:
                raise ValueError(f'{name} does not match the construction')
            common = (1 << n) - 1
            for m in obj['masks']:
                common &= m
            if common != (1 << ((n-1)//2) if starred else 0):
                raise ValueError(f'{name} has wrong total intersection')
            print(name, check, 'common mask', common)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true', help='regenerate the JSON files first')
    run(parser.parse_args().write)
