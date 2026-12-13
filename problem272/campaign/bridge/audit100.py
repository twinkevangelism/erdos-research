"""Second arithmetic check. Reads only weight data from the proof programs."""
from itertools import combinations
from functools import cache
from math import comb
from step100 import ARCHIVE
from triple100 import blocks
from time import perf_counter


def need(ok,reason):
    if not ok: raise ValueError(reason)


@cache
def divisors(g):
    return [h for h in range(1,g+1) if g%h==0]


def prime(p):
    return len(divisors(p))==2


@cache
def off_chain(h):
    return sum(sum(prime(q) for q in divisors(d))>=2 for d in divisors(h))


@cache
def excess(a,b,H):
    # Direct maximization over lost endpoint rows and columns.
    if a*b<=H:return 100
    return max(i+min(b,(H-i*b)//(a-i)) for i in range(H//b+1))


@cache
def cost(x,y,H):
    c=next(i for i in range(1,101) if i*(101-i)>=2550-H)
    e=excess(min(x,c),min(101-y,c),H)
    if e>=98:return 98
    for h in divisors(y-x):
        count=off_chain(h)
        if count:
            eleft=range(x-h,0,-h)
            eright=range(y+h,101,h)
            if eleft and eleft[-1]<=excess(min(x,c),min(101-y,c),H):e+=count
            if eright and 101-eright[-1]<=excess(min(x,c),min(101-y,c),H):e+=count
    return min(98,e)


def charge(x,y,H):
    base=cost(x,y,H)
    g=y-x
    patterns=[]
    if x-g>=1:patterns.append((x-g,x,y))
    if y+g<=100:patterns.append((x,y,y+g))
    for p in divisors(g):
        if prime(p):patterns.append(range(x,y+1,g//p))
    T=sum(min(cost(i,j,H) for i,j in zip(seq,seq[1:]))
          if len(seq)>3 else min(cost(i,j,H) for i,j in combinations(seq,2))
          for seq in patterns)
    # A three-site central grid also permits its endpoint cost, which
    # cannot improve the final minimum when it is below the union bound.
    return base,min(base,(98+T)//2)


@cache
def cell_count(d,k):
    total=0
    size=99//d+1
    for length in range(k,size+1):total+=min(length,size-length+1)
    return total


@cache
def anchors(x,y,k):
    return [(d,sum(1 for l in range(x,0,-d) for r in range(y,101,d)
                   if r-l>=(k-1)*d)) for d in divisors(y-x) if d>=2]


def priced(lo,hi,prices,k):
    need(0<=lo<=hi<=440,'interval')
    need(all(2<=d<=99//(k-1) and 0<=z<=1000 for d,z in prices.items()),'weights')
    q=(2550-lo)*1000+sum((1000-prices.get(d,1000))*cell_count(d,k) for d in range(2,100))
    caps=[[0]*11 for _ in range(2)]
    for x,y in combinations(range(1,101),2):
        price=sum(count*prices.get(d,1000) for d,count in anchors(x,y,k))
        for h,z in enumerate(charge(x,y,hi)):
            for skip in range(11):
                caps[h][skip]=max(caps[h][skip],price+1000*min(98-skip,z))
    return q,*caps


def split(B,m,v):
    return max(sum(B[i+j] for i in range(v) for j in range(m-(a if i>=a else 0)))
               for a in range(1,v))


def triple(N,B):
    values=[split(B,5,3)+1000]
    for m in (5,6,7):
        values.append(sum(N[:m])+B[1]+2*B[2]+B[3]+3000*m)
        if m<=6:
            values.append(sum(B[i+j] for i in (0,1) for j in range(m))+B[2]+m*1000)
            values.append(N[0]+2*sum(B[1:m])+B[2]+3000)
    return max(values)


def weights():
    seen={}
    for line in ARCHIVE.strip().splitlines():
        p=line.split()
        m,v,lo,hi=map(int,p[:4])
        w={int(t.split('=')[0]):int(t.split('=')[1]) for t in p[4:]}
        q,N,B=priced(lo,hi,w,max(3,v))
        if v==2:limit=m*1000+max((m+2)*N[0],m*N[0]+(m-1)*B[0])
        else:limit=split(B if v==4 else N,m,v)
        need(q+limit<4976000,(m,v,lo,hi))
        seen.setdefault((m,v),set()).update(range(lo,hi+1))
    plain=[1000*(98-i) for i in range(11)]
    for m,v in [(4,3),(4,4),(6,2)]:
        rest=sum(cell_count(d,max(3,v)) for d in range(2,100))+(m if v==2 else 0)
        for loss in set(range(2551))-seen[m,v]:
            need((2550-loss+rest)*1000+split(plain,m,v)<4976000,('tail',m,v,loss))
    covered=set()
    for lo,hi,w in blocks():
        q,N,B=priced(lo,hi,w,4)
        need(q+triple(N,B)<4976000,('three',lo,hi))
        covered.update(range(lo,hi+1))
    for loss in set(range(2551))-covered:
        need((2550-loss+sum(cell_count(d,4) for d in range(2,100)))*1000+
             triple(plain,plain)<4976000,('tail three',loss))
    need(675+sum(cell_count(d,3) for d in range(1,100))<=4975,'three-site cut')


def two():
    # Recompute the rank implications by enumerating the possible offsets.
    # This version splits on the actual deficit from 2550 for the long intervals.
    lengths=[sum(max(0,min(i,99//d+2-i)) for d in range(1,100)) for i in range(101)]
    tests=0
    for t in range(2,9):
        other=sum(cell_count(d,t) for d in range(2,100))
        for s in range(2,t+1):
            short=sum(min(lengths[i],comb(i,2)*(1 if i<s else t)) for i in range(2,t))
            pairs=98+sum(97-i for q in (s,t) for i in range(q-1))
            for loss in range(comb(t,2),2551):
                raw=2550-loss+other+short+pairs
                if raw<4976:break
                tests+=1
                for c in range(1,51):
                    M=c*(101-c)-2550+loss
                    if M<0:continue
                    R=next(r for r in range(51) if (r+1)**2>M)
                    need(c-R>=s-1 and (c-R)**2>M,'central size')
                    E=2*(M//(c-R))
                    ends=[E]
                    for j in range(1,s):
                        allowed=max([E]+[e for e in range(E+1,101) if
                            any(8*(r*r+j*min(e,c-r))-3*j*j<=8*M for r in range(R+1))])
                        ends.append(allowed)
                    bound=raw
                    for i,e in enumerate(sorted(ends)):
                        bound-=max(0,98-i-(e+e//6+e//10+e//15+6))
                    need(bound<4976,(s,t,loss,c,bound))
    return tests


if __name__=='__main__':
    start=perf_counter()
    weights()
    losses=two()
    print('PASS 23 weighted blocks and tails, 28 exclusive sizes,',losses,
          'separate deficit cases, seconds',round(perf_counter()-start,2))
