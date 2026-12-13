"""Exact coefficient construction for non-AP first cuts. Standard library only."""
from functools import cache, lru_cache
from math import comb
from limits import phi,primes,budget,Q
from bonus import table
import apfast
from dyadic import mark

K=7

def B(n):return comb(n,2)+1+(n-1)//4

@cache
def floors():
    # Table keyed by size and min(defect,7). Costs need not be monotone.
    C=[[10**12]*(K+1) for i in range(806)]
    unit=[max(0,comb(a,2)-sum(comb((a+p-1)//p,2) for p in primes if p<a)) for a in range(806)]
    from pool_extra import extra as better
    for s in range(3,806):
        f=0
        for a in range(s-1,1,-1):
            t=(s-1)//a
            f+=phi[a]*(s*t-a*comb(t+1,2))
            e=s-a
            p=max(f,e*unit[a])
            if a<=100 and e<=15:p=max(p,better(a,e))
            k=min(K,e)
            if p<C[s][k]:C[s][k]=p
    return C

@cache
def row(n,q,k):
    prem=sorted(table(n)[k][1:]*2,reverse=True)
    return n*q+sum(prem[:q])-comb(q,2)

def saved(n,m,v,k,s):
    if s>=m:return 0
    def A(j):return j*(row(n,s-1,k)-(s-1))-(s-1)*comb(j,2)
    return max(0,budget(n,m,v,k)[0]-max(row(n,m,k)+A(v-1),row(n,v,k)+A(min(v,s-1))))

def ranges(n,ml,mh,vl,vh):
    tops=sorted({min(n,ml+i) for i in (0,2,5,9,15,23,36,55)}|{n})
    starts=sorted({vl,ml,max(vl,ml-2)})
    return starts,tops

@lru_cache(maxsize=256)
def cells(n,ml,mh,vl,vh):
    starts,tops=ranges(n,ml,mh,vl,vh)
    columns=[(0,0,0)]
    lo=max(3,vl)
    for end in list(range(lo,ml))+tops:
        if end<lo:continue
        for e in range(1,K+1):
            if end<e+2:continue
            columns.append((end,e,min(floors()[i][e] for i in range(lo,end+1))))
        lo=end+1
    return columns

def shape(box):
    n0,n,ml,mh,vl,vh,wl,wh,hl,hh=box
    return n,ml,mh,vl,vh

@lru_cache(maxsize=512)
def plain(n,ml,mh,vl,vh,key):
    kind,k,*extra=key
    C=cells(n,ml,mh,vl,vh)
    if kind=='a':
        return [k if not e else p for s,e,p in C]
    if kind=='m':
        L,top=extra
        return [e if e<=k and L<=s<=top else 0 for s,e,p in C]
    if kind=='r':
        return [min(k,e) if s<ml else 0 for s,e,p in C]
    if kind=='p':return [min(k,e) for s,e,p in C]
    if kind=='f':
        # Apply the feedback inequality to sizes below ml.
        z=row(n,mh,1)-(n-2)
        return [z*min(k,e)+(saved(n,mh,vh,k,max(extra[0],s)) if e and s<ml else 0) for s,e,p in C]
    raise ValueError(key)

@lru_cache(maxsize=120000)
def apmax(n,vl,k,wl,wh,hl,hh):
    return max(apfast.conditioned(n,vl,k,w,hl,hh) for w in range(wl,wh+1))

def limit(box,key):
    n0,n,ml,mh,vl,vh,wl,wh,hl,hh=box
    kind,k,*extra=key
    if kind=='a':
        if k==0:raise ValueError(key)
        return apmax(n,vl,k,wl,wh,hl,hh)
    u,r=budget(n,mh,vh,k)
    if kind=='m':
        L,top=extra
        return mark(n,L-k-1,k,top,wl,hh+comb(vl,2))
    if kind=='r':return r
    if kind=='p':return u
    if kind=='f':
        D=n-2
        return (row(n,mh,1)-D)*u+D*saved(n,mh,vh,k,extra[0])
    raise ValueError(key)

def keys(box):
    n,ml,mh,vl,vh=shape(box)
    starts,tops=ranges(n,ml,mh,vl,vh)
    for b in (150,250,350,450,525,600,675,750,850,1000,1200,1500,2000,3000,6000,1000000000):
        yield ('a',b)
    for k in range(1,K+1):
        yield ('p',k)
        if vl<ml:
            yield ('r',k)
            for z in sorted({vl,max(vl,ml-1)}):
                yield ('f',k,z)
        if k>=K:continue
        for l in starts:
            if l-k-1<max(2*k+1,k+3):continue
            for top in tops:yield ('m',k,l,top)

def check(box,proof):
    legal=set(keys(box))
    c=cells(*shape(box))
    pay=[0]*len(c)
    cost=0
    for key,mult in proof:
        key=tuple(key)
        if not all(type(a) is int for a in key[1:]) or key not in legal or type(mult)!=int or mult<=0:raise ValueError('bad multiplier')
        row0=plain(*shape(box),key)
        pay=[x+y*mult for x,y in zip(pay,row0)]
        cost+=limit(box,key)*mult
    if min(pay)<=0:raise ValueError('missing coverage')
    return cost//min(pay)-B(box[0])
