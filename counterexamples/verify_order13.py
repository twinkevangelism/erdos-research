"""Replay the order-13 WOWII 199 check and its independent orbit totals."""
from pathlib import Path
import subprocess as sp
import sys
from burnside import count_profiles

root = Path(__file__).resolve().parent
runs = root / 'runs'
runs.mkdir(exist_ok=True)


def run(*args, expected=0):
    result = sp.run(args, cwd=root, text=True, stdout=sp.PIPE, stderr=sp.PIPE, timeout=300)
    if result.returncode != expected:
        raise ValueError((args, result.returncode, result.stdout, result.stderr))
    return result.stdout


def counts(output):
    fields = output.split()
    if len(fields) % 2:
        raise ValueError(output)
    keys = fields[::2]
    if len(set(keys)) != len(keys):
        raise ValueError(output)
    return dict(zip(keys, map(int, fields[1::2]), strict=True))


print(run(sys.executable, '-BOO', 'verify.py'), end='', flush=True)
for source in ('independent', 'test_row_symmetry'):
    run('g++', '-std=c++20', '-O3', '-Wall', '-Wextra', '-Wpedantic', '-Werror',
        source + '.cpp', '-o', runs / source)
print(run(runs / 'test_row_symmetry'), end='', flush=True)

for n in range(6, 13):
    for k in range(1, (n - 2) // 2 + 1):
        output = run(runs / 'independent', str(n), str(k),
                     '--row-symmetry', '--all-path-starts')
        result = counts(output)
        if (result['profiles'], result['candidates']) != (count_profiles(n, k), 0):
            raise ValueError(output)
print('Optional pruning controls passed on orders 6–12.', flush=True)

for args in [('bad', '3'), ('13', '3', '--row-symmetry', '--row-symmetry'),
             ('13', '3', '--all-path-starts', '--all-path-starts'),
             ('6', '2', '--profile-range', '0', '1'),
             ('12', '4', '--profile-range', '10', '10')]:
    run(runs / 'independent', *args, expected=2)
print('Five invalid configurations rejected.', flush=True)

# Adjacent ranges must reproduce the entire run's additive counters.
mode = ('--row-symmetry', '--all-path-starts')
whole = counts(run(runs / 'independent', '10', '3', *mode))
left = counts(run(runs / 'independent', '10', '3', *mode, '--profile-range', '0', '40'))
right = counts(run(runs / 'independent', '10', '3', *mode, '--profile-range', '40', '91'))
for key in ('profiles', 'pair_ok', 'branches', 'shortcuts', 'leaves',
            'connected_at_least_k', 'candidates', 'symmetry_pruned'):
    if whole[key] != left[key] + right[key]:
        raise ValueError((key, whole, left, right))
print('Adjacent ranges reproduced all eight additive counters.', flush=True)

for k in range(1, 6):
    args = ['13', str(k)]
    if k <= 3:
        args.extend(mode)
    if k == 3:
        args.extend(('--profile-range', '0', '156809'))
    if k == 4:
        args.extend(('--exact-root-path', '--profile-range', '0', '20517'))
    output = run(runs / 'independent', *args)
    (runs / f'replay-n13-k{k}.log').write_text(output)
    result = counts(output)
    if (result['profiles'], result['candidates']) != (count_profiles(13, k), 0):
        raise ValueError(output)
    if output != (root / 'evidence' / f'n13-k{k}.log').read_text():
        raise ValueError(f'changed order-13 counts at connectivity {k}')
    print(output, end='', flush=True)
print('All five order-13 cases reproduced, with independent orbit counts.', flush=True)
