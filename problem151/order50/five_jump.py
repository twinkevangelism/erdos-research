"""Labelled shared traces for q=5, ignoring deficits and singleton counts."""
from itertools import combinations_with_replacement
from collections import Counter
import sys

pairs = [x for x in range(31) if x.bit_count()==2]
large = [x for x in range(31) if x.bit_count()>=3]


def valid(ms):
    sig = [sum(1<<i for i,m in enumerate(ms) if m&p==p) for p in pairs]
    return all(a & ~b or (b & ~a).bit_count() >= (p & ~q).bit_count()
               for p,a in zip(pairs,sig) for q,b in zip(pairs,sig))


def census(limit):
    counts = Counter()
    for r in range(limit//2+1):
        for tr in combinations_with_replacement(large,r):
            cost = sum(m.bit_count()-1 for m in tr)
            required = tuple(p for p in pairs if not any(p&m==p for m in tr)
                             and any((31^x) not in tr for x in (1,2,4,8,16) if x&p))
            minimum = cost+len(required)
            for k in range(limit-minimum+1):
                for extra in combinations_with_replacement(pairs,k):
                    if valid(tr+required+extra):
                        counts[minimum+k,tuple(sorted(m.bit_count() for m in tr))]+=1
    return counts


if __name__=='__main__':
    print(census(int(sys.argv[1])))
