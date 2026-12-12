"""Check the size-ten exclusion on [15]. Python 3.10+ and a C++20 compiler."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from itertools import combinations
import argparse
import gzip
import os
import subprocess
import sys
import star15

HERE = Path(__file__).resolve().parent
SLICES = [
    (0, 1339, 3526256, 'ed5ec49710c4e831bcd76083ab8b4124f6cf8263c121cc185e078de66b2764e4'),
    (1340, 3199, 1109109, 'df7668a7e2d3eb859c99756db120e3c6bc70e776860e08addb557b67cb9b4242'),
    (3200, 4943, 696976, 'd65258ce569041f15f1a692e3a0da7f807b3725146682fc2552eaa40fefbb966'),
]

def controls():
    star15.check()
    universe = set(range(1,16))
    family = [{8,*pair} for size in (1,2) for pair in combinations(sorted(universe-{8}),size)]
    family.append(universe-{8})
    if len(set(map(frozenset,family))) != 106 or set.intersection(*family):
        raise ValueError('bad witness')
    for s,t in combinations(family,2):
        if not s&t or not star15.is_ap(sorted(s&t)):
            raise ValueError('bad witness intersection')
    print('106-member lower bound verified across 5,565 intersections')
    sevens = [sum(1<<(i+d*j) for j in range(7)) for d in (1,2) for i in range(15-6*d)]
    roots = sorted((m for m in range(1,32768) if m.bit_count()>=10),
                   key=lambda m:(not any(q&m==q for q in sevens),-m.bit_count(),m))
    rows = (HERE/'roots.tsv').read_text(encoding='ascii').splitlines()[1:]
    if len(rows) != len(roots) or len(roots)!=4944:
        raise ValueError('bad ledger length')
    nodes = []
    for i,(m,row) in enumerate(zip(roots,rows)):
        rank,mask,count,status=row.split()
        skip=int(f'{m:015b}'[::-1],2)<m
        if int(rank)!=i or int(mask)!=m or status!=('reflected' if skip else 'excluded') or (
            int(count)!=0 if skip else int(count)<1):
            raise ValueError(('bad ledger line',i))
        nodes.append(int(count))
    if sum(c>0 for c in nodes)!=2501:
        raise ValueError('unexpected root count')
    for first,last,count,digest in SLICES:
        raw = gzip.decompress((HERE/f'{first}-{last}.bin.gz').read_bytes())
        if sha256(raw).hexdigest()!=digest or sum(nodes[first:last+1])!=count:
            raise ValueError(('bad archive or ledger',first))
    print('Validated all root labels, slice totals and decompressed SHA-256 digests',flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true',help='controls and integrity only')
    parser.add_argument('--regenerate', action='store_true',help='also regenerate each complete stream')
    args=parser.parse_args()
    if args.quick and args.regenerate: parser.error('choose one mode')
    controls()
    if args.quick:
        print('No exclusion trees replayed in quick mode.')
        return
    with TemporaryDirectory() as d:
        path=Path(d)
        def compile_cpp(name):
            exe=path/(name+('.exe' if os.name=='nt' else ''))
            subprocess.run([os.environ.get('CXX','g++'),'-O3','-march=native','-std=c++20',
                            str(HERE/(name+'.cpp')),'-o',str(exe)],check=True)
            return str(exe)
        replay=compile_cpp('large-replay')
        if args.regenerate: generate=compile_cpp('large')
        for first,last,count,digest in SLICES:
            raw=path/'raw.bin'
            raw.write_bytes(gzip.decompress((HERE/f'{first}-{last}.bin.gz').read_bytes()))
            subprocess.run([replay,'--nonstar','--order15',str(raw),str(first),str(last)],check=True)
            if args.regenerate:
                rebuilt=path/'regenerated.bin'
                with (path/'generation.log').open('w') as log:
                    subprocess.run([generate,str(first),str(last),'0',str(rebuilt),'reverse'],
                                   check=True,stdout=log)
                if rebuilt.read_bytes()!=raw.read_bytes():
                    raise ValueError(('regeneration mismatch',first))
    print('Verified all roots for size 107 with a member of size at least 10.')
if __name__=='__main__':
    main()
