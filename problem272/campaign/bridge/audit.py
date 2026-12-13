"""Second check of assembly, without column grouping or the search program.

Shares the mathematical component routines for floors, RHS limits and feedback
savings with model.py. It is not an independent proof of those lemmas.
"""
import time
from math import comb
from model import limit, floors, row, saved
from replay import read

def cells(w,v):
    # Count by the admissible length of the right-hand part at each left extent.
    if w==0:return 0
    return sum(max(0,(w+1)//2-max(0,v-i-1)+1) for i in range(w//2+1))

def verify(b,proof):
    low,n,m,M,v,V,l,r,x,y=b
    ap=triple=rhs=0
    adds=[[0]*(n+2) for _ in range(8)]
    def inc(e,left,right,z):
        adds[e][left]+=z
        adds[e][right+1]-=z
    for key,c in proof:
        if type(c)!=int or c<=0 or any(type(i)!=int for i in key[1:]):
            raise ValueError('invalid coefficient')
        kind,k,*args=key
        if kind=='a' and k>0 and not args:
            ap+=c*k
            triple+=c
        elif kind=='m' and 1<=k<7 and len(args)==2:
            L,U=args
            if L-k-1<max(2*k+1,k+3) or U>n:raise ValueError(key)
            for e in range(1,k+1):
                if L<=U:inc(e,L,U,c*e)
        elif kind in ('p','f','r') and 1<=k<=7:
            if kind=='f':
                if len(args)!=1 or not v<=args[0]<m:raise ValueError(key)
                d=row(n,M,1)-n+2
                for s in range(v,m):
                    change=c*saved(n,M,V,k,max(s,args[0]))
                    for e in range(1,8):inc(e,s,s,change)
            else:
                if args:raise ValueError(key)
                d=1
            for e in range(1,8):inc(e,1,m-1 if kind=='r' else n,c*d*min(e,k))
        else:raise ValueError(key)
        rhs+=c*limit(b,tuple(key))
    target=comb(low,2)+2+(low-1)//4
    if ap<=0 or ap*target<=rhs:raise ValueError(('AP',b))
    C=floors()
    for e in range(1,8):
        needed=rhs//target+1
        z=0
        delta=adds[e]
        first=max(3,v,2+e)
        for s in range(1,n+1):
            z+=delta[s]
            if s>=first and z+triple*C[s][e]<needed:
                raise ValueError(('coverage',b,s,e))
    return sum(max(0,n+1-max(v,e+2)) for e in range(1,8))+1

def main():
    start=time.perf_counter()
    pending={(n,m,v) for n in range(800,806) for m in range(3,n//12+1) for v in range(2,m+1)}
    total=len(pending)
    checks=leaves=0
    for args,tree in read('bridge.gz'):
        n,l,r,p,q=args[:5]
        low=args[-1] if len(args)==6 else n
        if any(type(x)!=int for x in args) or not (800<=low<=n<=805 and 3<=l<=r<=n//3 and 2<=p<=q<=r):
            raise ValueError(args)
        todo=[([low,n,l,r,p,q,0,n-1,0,cells(n-1,p)],tree)]
        while todo:
            b,t=todo.pop()
            if t=='empty':
                if b[8]<=cells(b[7],p) and (b[6]==0 or b[7]>=p-1):raise ValueError(b)
            elif type(t[0]) is int:
                i,s,sub=t
                if i not in (6,8) or type(s)!=int or not b[i]<=s<b[i+1]:raise ValueError(b)
                left,right=b[:],b[:]
                left[i+1]=s
                right[i]=s+1
                todo.extend([(left,sub[0]),(right,sub[1])])
            else:
                checks+=verify(tuple(b),t)
                leaves+=1
        pending.difference_update((a,m,v) for a in range(low,n+1) for m in range(l,r+1) for v in range(p,q+1))
    if pending:raise ValueError(sorted(pending)[:10])
    print('PASS',total,'cases',leaves,'leaves',checks,'individual size/defect checks',round(time.perf_counter()-start,2),'seconds')
if __name__=='__main__':main()
