"""Bounded cross-checks, with a separate switch for full regeneration."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LOG = HERE / "four-u64.log"


def require(valid, context):
    if not valid:
        raise ValueError(context)


def output(*cmd):
    return subprocess.check_output(cmd, text=True).splitlines()


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--full', action='store_true')
    full = args.parse_args().full
    python = (sys.executable, '-BOO')
    with TemporaryDirectory() as directory:
        work = Path(directory)
        four, sweep = work/'four', work/'sweep'
        cc = ('g++', '-std=c++20', '-Wall', '-Wextra', '-Wpedantic', '-O3', '-pthread')
        subprocess.run([*cc, ROOT/'erdos137.cpp', '-o', sweep], check=True)
        subprocess.run([*cc, HERE/'four.cpp', '-o', four], check=True)
        subprocess.run([*cc, HERE/'four_boundary.cpp', '-o', work/'boundary'], check=True)
        subprocess.run([work/'boundary'], check=True, stdout=subprocess.DEVNULL)
        subprocess.run([*python, HERE/'check_four.py', '--output-dir', work], check=True)
        rows = output(sweep, '500', '4', '--rows')
        with (work/'all.csv').open() as f:
            baseline = list(csv.DictReader(f))
        require(len(rows)-1 == len(baseline) == 497, 'incomplete small sweep')
        for end, (line, row) in enumerate(zip(rows[:-1], baseline, strict=True), 4):
            require(list(map(int, line.split())) + [end-3] == list(map(int, row.values())), end)
        require('longest_at_minimum=[8,9]' in output(sweep, '9', '2')[0], 'positive control')
        summary, = output(sweep, '100000', '4')
        require(summary == 'end=100000 min_length=4 intervals=4999750003 powerful=0 '
                'min_singleton_primes=1 at_minimum=12 longest_at_minimum=[1,10]', summary)
        print(summary, flush=True)
        subprocess.run([*python, HERE/'check_roles.py', four], check=True)
        with (work/'four.csv').open() as f:
            windows = list(csv.DictReader(f))
        require(len(windows) == 99997 and all(
            int(row['end']) == end and int(row['first_start']) == end-3 and
            row['intervals'] == row['count'] == '1' and int(row['minimum']) > 0
            for end, row in enumerate(windows, 4)), 'unexpected trial-division result')
        require(output(four, '100000', '7', '1')[-1].endswith(' hits=0'),
                'unexpected four-term candidate')
        subprocess.run([*python, HERE/'check_four_run.py', LOG], check=True)
        if full:
            rows = output(four, str(2**64 - 1), '12000000', '3')
            # Worker order is immaterial. Multiplicities are not.
            require(Counter(rows) == Counter(LOG.read_text().splitlines()),
                    '64-bit replay differs from the archive')
            print('All pair starts and the complete summary reproduced.')
    print('Passed', 'full regeneration' if full else 'bounded checks and log audit')


if __name__ == '__main__':
    main()
