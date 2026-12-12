"""Cross-check coverage and byte boundaries, then verify every tree with replay.cpp."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
from hashlib import sha256
from pathlib import Path
import struct
import subprocess
import tempfile
import time

EVIDENCE = Path(__file__).with_name('evidence')
BOUNDS = {13: (0, 300), 14: (0, 584, 682, 690, 700, 742, 743, 744, 752)}
DIGEST = {13: '2a3841a82fe8993b9504686e63383fb9ef37669f2ffbd34cd974334227733160',
          14: '05e744ee14ff21fe1c9a2e7a41c9cbdee155185b29b639addc7629c1cf4f7af1'}
MODES = {13: [(300, 'plain')],
         14: [(584, 'plain'), (585, 'reverse'), (601, 'avoid'), (679, 'reverse'),
              (682, 'avoid'), (743, 'reverse'), (752, 'plain')]}


def audit(n, folder):
    # Enumerate APs by start and step, including every initial segment.
    aps = set()
    for start in range(n):
        for step in range(1, n+1):
            m = 0
            for i in range(start, n, step):
                m |= 1 << i
                aps.add(m)
    seven = [a for a in aps if a.bit_count() == 7]
    masks = [m for m in range(1, 1 << n) if m.bit_count() >= 2]
    first = sorted((m for m in masks if any(m & a == a for a in seven)),
                   key=lambda m: (-m.bit_count(), m))
    rank = {m: i for i, m in enumerate(first)}
    mirror = {m: int(f'{m:0{n}b}'[::-1], 2) if n == 14 else m for m in masks}
    with (EVIDENCE / f'{n}.tsv').open() as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    bounds = BOUNDS[n]
    if len(first) != bounds[-1] or len(rows) != len(first):
        raise ValueError(f'order {n}: wrong number of roots')
    raw = gzip.decompress((EVIDENCE / f'{n}.bin.gz').read_bytes())
    totals = Counter()
    offsets = []
    pos = 0
    for i, (a, row) in enumerate(zip(first, rows)):
        offsets.append(pos)
        skip = rank[mirror[a]] < i
        mode = next(mode for end, mode in MODES[n] if i < end)
        if (row['rank'], row['mask'], row['status'], row['mode']) != (
                str(i), str(a), 'reflected' if skip else 'excluded', mode):
            raise ValueError(f'order {n} root {i}: incorrect metadata')
        count = int(row['nodes'])
        if count < 0 or (count == 0) != skip:
            raise ValueError(f'order {n} root {i}: incorrect node count')
        if skip:
            continue
        candidates = {m for m in masks if m & a in aps and rank.get(m, len(first)) > i
                      and rank.get(mirror[m], len(first)) >= i}
        header = struct.unpack_from(f'<{len(candidates)}H', raw, pos)
        if set(header) != candidates:
            raise ValueError(f'order {n} root {i}: wrong permutation')
        pos += 2*len(header)
        tags = Counter(raw[pos:pos+count])
        if sum(tags.values()) != count or max(tags) >= (4 if mode == 'plain' else 4+n):
            raise ValueError(f'order {n} root {i}: invalid tags')
        totals.update(tags)
        pos += count
    offsets.append(pos)
    if pos != len(raw) or sha256(raw).hexdigest() != DIGEST[n]:
        raise ValueError(f'order {n}: length or digest mismatch')
    print(f'n={n} roots={len(rows)} nodes={sum(totals.values())} '
          f'count={totals[0]} color={totals[1]} split={totals[2]} common={totals[3]} '
          f'point={sum(v for k,v in totals.items() if k>=4)}', flush=True)
    jobs = []
    for lo, end in zip(bounds, bounds[1:]):
        piece = raw[offsets[lo]:offsets[end]]
        path = folder / f'{n}-{lo}.bin'
        path.write_bytes(piece)
        jobs.append((n, path, lo, end-1))
    return jobs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('replay', type=Path)
    parser.add_argument('--jobs', type=int, default=1)
    args = parser.parse_args()
    if args.jobs < 1:
        raise ValueError('need at least one worker')
    binary = args.replay.resolve(strict=True)

    def verify(job):
        n, path, lo, hi = job
        flags = ['--nonstar'] + (['--order14'] if n == 14 else [])
        start = time.monotonic()
        result = subprocess.run([binary, *flags, path, str(lo), str(hi)],
                                check=True, text=True, stdout=subprocess.PIPE)
        kind = 'all' if n == 13 else 'partial'
        expected = f'verified n={n}, target={80 if n==13 else 93} nonstar {kind} roots {lo}..{hi} ('
        if not result.stdout.startswith(expected):
            raise ValueError('missing or inconsistent verifier report')
        print(result.stdout.strip(), f'{time.monotonic()-start:.3f}s', flush=True)

    scratch = EVIDENCE.resolve().parents[1] / '.scratch'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as d:
        tasks = [job for n in (13, 14) for job in audit(n, Path(d))]
        # Start the largest proofs first. Propagate every nonzero exit.
        with ThreadPoolExecutor(max_workers=args.jobs) as workers:
            list(workers.map(verify, sorted(tasks, key=lambda x: -x[1].stat().st_size)))
        print('Complete coverage of both nonstarred exclusions.')


if __name__ == '__main__':
    main()
