"""Integer outer bounds. See MARKS.md, FRINGE.md and BRIDGE.md."""
from math import comb
from functools import cache
from bonus import table
N=805
phi=list(range(N+1))
for p in range(2,N+1):
    if phi[p]==p:
        for i in range(p,N+1,p):phi[i]-=phi[i]//p
primes=[i for i in range(2,N+1) if phi[i]==i-1]
@cache
def budget(n,m,v,k):
    bonus=table(n)[k]
    b=sorted(bonus[1:]*2,reverse=True)
    pref=[0]
    for x in b[:m]:pref.append(pref[-1]+x)
    def row(j):return n*j+pref[j]-comb(j,2)
    return max(j*row(m)-m*comb(j,2)+(v-j)*row(m-j)-(m-j)*(j*(v-j)+comb(v-j,2)) for j in range(1,v)),row(m)
@cache
def Q(s,v):
    if s<v-1:return 0
    a=s//2;b=s-a
    return (a+1)*(b+1)-comb(v,2)+comb(max(0,v-a-1),2)+comb(max(0,v-b-1),2)
