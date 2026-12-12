"""Order 54 only, after the absence of triple slots at every four-clique."""
from itertools import product
from pathlib import Path
import sys
from jump import PRICE


def viable(row):
    w,z,d,masks,_,lo,hi = row.split()
    if z != '26':
        return True
    w = int(w)
    ms = [int(m,16) for m in masks]
    sizes = [8-int(x) for x in d]
    k = sizes.count(8)
    choices = []
    for i,s in enumerate(sizes):
        p = sum(m >> i & 1 for m in ms)
        floor = s-2
        deg = 8-floor
        required = k-int(s==8)
        forced = sum(1 for m in ms if m >> i & 1 and
                     any(m >> j & 1 and sizes[j]==8 for j in range(4)))
        xmin = floor*s + (6-floor)*forced
        local = []
        for H in range(3,deg*p+1):
            for active in range(s-p+1):
                if active*required > H:
                    continue
                if active and required > deg:
                    continue
                if k == 2 and s==8 and (H==3 or (H==4 and active<2)):
                    continue  # link has an independent transversal
                if k == 2 and s==8 and (active>2 or H<2+active):
                    continue
                edges = (H+active*deg)//2
                local.append((H,active,edges,xmin,PRICE[26+s]))
        choices.append(local)
    for groups in product(*choices):
        if k==2 and sum(g[1] for g,s in zip(groups,sizes) if s==8)>3:
            continue
        # Each pair has an isolated blocking slot. Only leftover duplicates can overlap.
        repeat = sum((ms.count(m)-1)*(ms.count(m)-2) for m in set(ms))
        cap = 11*26+9*w-sum(g[0] for g in groups)+repeat
        for e in range(int(lo),int(hi)+1):
            if 2*e + sum(max(xmin,price-e-edges)
                         for _,_,edges,xmin,price in groups) <= cap:
                return True
    return False


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    rows = Path(__file__).with_name('compatible54.txt').read_text().splitlines()[1:]
    assert all(all(int(x,16).bit_count()==2 for x in r.split()[3]) for r in rows)
    if '--pilot' in sys.argv:
        rows = [r for r in rows if r.startswith('8 ')]
    live = [r for r in rows if viable(r)]
    print(len(rows), 'input,', len(live), 'orbits,', sum(int(r.split()[4]) for r in live), 'labels')
    print(*live,sep='\n')
