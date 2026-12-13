"""Replay the completed order-14 cases and the explicitly partial k=4 benchmark."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess as sp
import sys
from burnside import count_profiles

root = Path(__file__).resolve().parent
runs = root / 'runs'
runs.mkdir(exist_ok=True)

# Each entry states its exact scope. A prefix must not be treated as an entire case.
cases = {
    'k1': ('n14-k1.log', 1, (), (0, 2087)),
    'k2-first': ('n14-k2-first.log', 2, ('--prefix-connectivity',), (0, 69000)),
    'k2-tail': ('n14-k2-tail.log', 2, ('--prefix-connectivity',), (69000, 73551)),
    'k5': ('n14-k5.log', 5, ('--exact-root-path',), (0, 873)),
    'k4-prefix2000': ('n14-k4-prefix2000.log', 4, ('--guided-paths',), (0, 2000)),
}
parser = ArgumentParser(description=__doc__)
parser.add_argument('--case', choices=cases, help='replay just this record, skipping old controls')
parser.add_argument('--controls-only', action='store_true')
args = parser.parse_args()
if args.case and args.controls_only:
    parser.error('choose one scope')


def run(*command, expected=0):
    result = sp.run(command, cwd=root, stdout=sp.PIPE, stderr=sp.PIPE, text=True, timeout=300)
    if result.returncode != expected:
        raise ValueError((command, result.returncode, result.stdout, result.stderr))
    return result.stdout


def compile_source(name):
    run('g++', '-std=c++20', '-O3', '-Wall', '-Wextra', '-Wpedantic', '-Werror',
        name + '.cpp', '-o', runs / name)


def counts(output):
    fields = output.split()
    if len(fields) % 2 or len(set(fields[::2])) != len(fields)//2:
        raise ValueError(output)
    return dict(zip(fields[::2], map(int, fields[1::2]), strict=True))


if not args.case:
    print(run(sys.executable, '-BOO', 'verify.py'), end='', flush=True)
compile_source('independent')
if not args.case:
    for test in ('test_guided_paths', 'test_prefix_connectivity', 'test_possible_connectivity'):
        compile_source(test)
        print(run(runs / test), end='', flush=True)
    for n in range(6, 13):
        for k in range(1, (n-2)//2+1):
            output = run(runs / 'independent', str(n), str(k),
                         '--row-symmetry', '--all-path-starts', '--guided-paths', '--prefix-connectivity',
                         '--possible-connectivity')
            actual = counts(output)
            if (actual['profiles'], actual['candidates']) != (count_profiles(n, k), 0):
                raise ValueError(output)
    run(runs / 'independent', '14', '5', '--guided-paths', '--guided-paths', expected=2)
    run(runs / 'independent', '14', '5', '--prefix-connectivity',
        '--prefix-connectivity', expected=2)
    run(runs / 'independent', '14', '5', '--possible-connectivity',
        '--possible-connectivity', expected=2)
    hard = counts(run(runs / 'independent', '14', '3', '--possible-connectivity',
                      '--profile-range', '1180', '1181'))
    if (hard['profiles'], hard['possible_cuts'], hard['branches']) != (1, 1, 0):
        raise ValueError(hard)
    print('All optional modes passed on orders 6–12. Duplicate flags and hard profile checked.',
          flush=True)
if not args.controls_only:
    intervals = {}
    for name in ([args.case] if args.case else cases):
        file, k, extra, (begin, end) = cases[name]
        output = run(runs / 'independent', '14', str(k),
                     '--row-symmetry', '--all-path-starts', *extra,
                     '--profile-range', str(begin), str(end))
        (runs / ('replay-' + file)).write_text(output)
        if output != (root / 'evidence' / file).read_text():
            raise ValueError(name)
        actual = counts(output)
        total = count_profiles(14, k)
        if (actual['n'], actual['k'], actual['candidates']) != (14, k, 0):
            raise ValueError(output)
        if (actual['range_begin'], actual['range_end'], actual['profiles']) != (
                begin, end, end-begin) or not 0 <= begin < end <= total:
            raise ValueError(output)
        intervals.setdefault(k, []).append((begin, end))
        print(name, output.strip(), flush=True)
    for k, ranges in sorted(intervals.items()):
        cursor = 0
        for begin, end in sorted(ranges):
            if cursor != begin:
                print('connectivity', k, 'verified listed ranges only', flush=True)
                break
            cursor = end
        else:
            label = 'full case' if cursor == count_profiles(14,k) else 'prefix only'
            print('connectivity', k, label, '[0,', cursor, ')', flush=True)
