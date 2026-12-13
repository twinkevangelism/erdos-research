"""Run from any directory, with assertions enabled or disabled."""
import subprocess as sp
from pathlib import Path
import sys
from burnside import count_profiles

root = Path(__file__).resolve().parent
runs = root/'runs'
runs.mkdir(exist_ok=True)


def run(*args):
    return sp.run(args, cwd=root, check=True, timeout=300, stdout=sp.PIPE, text=True).stdout


def match(name, output):
    (runs/name).write_text(output)
    if (root/'evidence'/name).read_text() != output:
        raise ValueError(f'unexpected output for {name}')


for src in ('extensions', 'independent'):
    run('g++', '-std=c++20', '-O3', '-Wall', '-Wextra', '-Wpedantic', '-Werror',
        src+'.cpp', '-o', runs/src)
print(run(sys.executable, '-BOO', 'test_screen.py'), end='')
for i in range(5):
    match(f'{i}.log', run(runs/'extensions', str(i)))
print(run(sys.executable, '-BOO', 'check_extensions.py', runs), end='')
for n in [6, 7, 8, 9, 10, 11, 12]:
    for k in range(1, (n-2)//2+1):
        out = run(runs/'independent', str(n), str(k))
        fields = out.split()
        result = dict(zip(fields[::2], map(int, fields[1::2]), strict=True))
        if (result['n'], result['k'], result['profiles'], result['candidates']) != (
                n,k,count_profiles(n,k),0):
            raise ValueError(out)
        if n <= 9:
            slow = run(runs/'independent', str(n), str(k), '--no-shortcut').split()
            base = dict(zip(slow[::2], map(int, slow[1::2]), strict=True))
            if base['shortcuts'] or any(base[f] != result[f] for f in
                    ('profiles', 'pair_ok', 'candidates')):
                raise ValueError(slow)
        if n == 12:
            match(f'k{k}.log',out)
        print(out, end='', flush=True)
