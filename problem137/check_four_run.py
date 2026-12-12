"""Independently count generated terms, then factor each surviving pair window.

This checks accounting and the recorded rejections. Completeness of the
intersection relies on four.cpp and the role tests in check_roles.py.
"""
from collections import Counter
from math import isqrt, prod
from pathlib import Path
import subprocess
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def factors(values):
    output = subprocess.check_output(['factor', *map(str, values)], text=True)
    rows = output.splitlines()
    require(len(rows) == len(values), 'incomplete factor output')
    for n, row in zip(values, rows):
        number, terms = row.split(':')
        primes = [int(p) for p in terms.split()]
        require(int(number) == n and all(p > 1 for p in primes) and prod(primes) == n,
                f'inconsistent factor output for {n}')
        yield Counter(primes)


def odd_ok(f):
    return all(p == 2 or v != 1 for p, v in f.items())


def count(end, step):
    # Count odd a, arbitrary e in 2^e a^2 b^3. Exclude x=1.
    top = end - 1
    limit = 1
    while limit**3 <= top:
        limit *= 2
    good = bytearray([1]) * limit
    for i in range(2, isqrt(limit) + 1):
        square = i*i
        good[square::square] = bytes((limit-1)//square)
    total = -1
    for b in range(1, limit, 2):
        if not good[b]:
            continue
        value = top // (b**3)
        while value:
            total += (isqrt(value) + 1) // 2
            value //= 2
    roots = range(step, isqrt(end - 4) + 1, step)
    duplicates = 0
    for i in range(0, len(roots), 256):
        duplicates += sum(map(odd_ok, factors([r*r+2 for r in roots[i:i+256]])))
    return total, duplicates, len(roots)+1


def main(log):
    *lines, summary = log.read_text().splitlines()
    fields = summary.split()
    data = dict(item.split('=') for item in fields)
    required = {'end', 'step', 'threads', 'blocks', 'starts', 'generated',
                'left', 'right', 'pairs', 'hits'}
    require(len(fields) == len(required) and data.keys() == required, 'unexpected summary')
    stats = {k: int(v) for k, v in data.items()}
    end = 2**64 - 1
    require(stats['end'] == end and stats['starts'] == end-3 and stats['step'] == 12_000_000,
            'unexpected domain')
    require(stats['threads'] == 3 and stats['hits'] == 0, 'unexpected run')
    require(len(lines) == stats['pairs'] == 15, 'incomplete pairs')
    require((stats['left'], stats['right']) == (1_121_820_369, 1_059_673_875),
            'different role totals from the recorded run')
    seen = set()
    for line in lines:
        tag, number = line.split()
        a = int(number)
        require(tag == 'pair' and 1 <= a <= end-3 and a not in seen, line)
        seen.add(a)
        left, x, y, right = factors(range(a, a+4))
        require(odd_ok(x) and odd_ok(y), f'invalid interior at {a}')
        bad = sorted(p for p, n in (left+x+y+right).items() if n == 1)
        require(bad and min(bad)>29, f'wrong candidate or hit at {a}')
        # A single exact divisibility test suffices to disqualify this start.
        p = bad[0]
        whole = prod(range(a, a+4))
        require(whole % p == 0 and whole % (p*p) != 0, f'bad rejection at {a}')
        print(a, 'singleton prime', p)
    total, duplicates, blocks = count(end, stats['step'])
    require(stats['blocks'] == blocks and stats['generated'] == total + duplicates,
            'generation count mismatch')
    print(f'{total} distinct interior values, {duplicates} duplicates, {blocks} blocks')


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name('four-u64.log'))
