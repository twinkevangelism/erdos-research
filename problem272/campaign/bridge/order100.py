"""Aggregate arithmetic for the order-100 first-cut result. Standard library only."""
import time
from math import comb
from step100 import main as prices,cap
from triple100 import verify
from two8 import bound


def main():
    start=time.perf_counter()
    domain={(m,v) for m in range(3,9) for v in range(2,m+1)}
    passed=set()
    # At (3,3), the overlap can have one or two points.
    def row(q):return 98*q-comb(q,2)
    d=max(j*row(3)-3*comb(j,2)+(3-j)*row(3-j)-
          (3-j)*(j*(3-j)+comb(3-j,2)) for j in (1,2))
    if d!=675 or d+sum(cap(i,3) for i in range(1,100))>4975:
        raise ValueError('baseline')
    passed.add((3,3))
    for t in range(2,9):
        for s in range(2,t+1):
            if bound(s,t)>4975:raise ValueError(('two anchors',s,t))
    passed.update((m,2) for m in range(3,9))
    prices()
    passed.update({(4,3),(4,4),(6,2)})
    verify()
    passed.add((5,3))
    if not passed<=domain:raise ValueError('invalid cases')
    print('full groups',len(passed),'of',len(domain),sorted(passed))
    print('unresolved',len(domain-passed),sorted(domain-passed))
    print('seconds',round(time.perf_counter()-start,2))


if __name__=='__main__':main()
