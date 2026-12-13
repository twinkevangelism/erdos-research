"""Two-point transversal test at order 100. Only integer arithmetic."""
from math import comb,isqrt


def C(k):
    return sum(max(0,min(k,99//d+2-k)) for d in range(1,100))


def width(e):
    return min(98,e+e//6+e//10+e//15+6)


def discount(loss,s):
    R=isqrt(loss)
    span=max(d for d in range(51) if d*(d+1)<=loss)
    cuts=[(50-d-R,loss-d*(d+1)) for d in range(span+1)]
    if any(h<s-1 or h*h<=M for h,M in cuts):return 0
    E=2*max(M//h for h,M in cuts)
    # Keep one central partner. Rank the other s-1 partners by decreasing
    # virtual exterior. Use 100 when no nontrivial rank bound is known.
    bounds=[E]
    for k in range(1,s):
        if 400*k-7*k*k<=8*loss:
            bounds.append(100)
        else:
            bounds.append(max(E,(8*loss+3*k*k)//(8*k)))
    return sum(max(0,98-i-width(e)) for i,e in enumerate(sorted(bounds)))


def bound(s,t,verbose=False):
    short=sum(min(C(k),comb(k,2)*(1 if k<s else t)) for k in range(2,t))
    long=sum(C(k) for k in range(t,101))
    f=lambda j:97*j-comb(j,2)
    raw=short+long+98+f(s-1)+f(t-1)
    cost=raw
    seq=[]
    while cost>=4976:
        loss=cost-4976+comb(t,2)
        saving=discount(loss,s)
        seq.append((loss,saving))
        if raw-saving>=cost:break
        cost=raw-saving
    if verbose:print((s,t),raw,seq,cost)
    return cost


if __name__=='__main__':
    high=max(bound(s,t,True) for t in range(2,9) for s in range(2,t+1))
    if high>4975:raise ValueError(high)
    print('PASS 28 ordered size combinations, largest terminal estimate under contradiction',high)
