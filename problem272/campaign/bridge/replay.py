"""Verify integer certificates, tree partitions and complete order coverage."""
from model import Q, check
import sys, json, time, gzip, collections


def start(n,mlo,mhi,vlo,vhi,lower=None):
    lower=n if lower is None else lower
    if not all(type(a) is int for a in (lower,n,mlo,mhi,vlo,vhi)):
        raise ValueError('integers only')
    if not (100<=lower<=n<=805 and 3<=mlo<=mhi<=n//3 and 2<=vlo<=vhi<=mhi):
        raise ValueError('bad domain')
    return (lower,n,mlo,mhi,vlo,vhi,0,n-1,0,Q(n-1,vlo))


def children(b,t):
    dim,x=t
    # Keep the hole convention, hence vlo, fixed inside each tree.
    if type(x) is not int or type(dim) is not int or dim not in (6,8) or not b[dim]<=x<b[dim+1]:
        raise ValueError('illegal split')
    u,v=list(b),list(b)
    u[dim+1]=x
    v[dim]=x+1
    return tuple(u),tuple(v)


def audit(b,t,out):
    if t=='empty':
        if not (b[8]>Q(b[7],b[4]) or (b[6] and b[7]<b[4]-1)):
            raise ValueError('bad empty')
    elif type(t) is not list or not t:
        raise ValueError('bad node')
    elif type(t[0]) is int:
        if len(t)!=3 or type(t[2]) is not list or len(t[2])!=2:
            raise ValueError('expected two children')
        x,y=children(b,t[:2])
        audit(x,t[2][0],out)
        audit(y,t[2][1],out)
    else:
        z=check(b,t)
        if z>0:raise ValueError((b,z))
        out.append(z)


def read(name):
    with (gzip.open if name.endswith('.gz') else open)(name,'rt',encoding='utf-8') as f:
        return json.load(f)


def require(coverage,low,high):
    if not 100<=low<=high<=805:raise ValueError('invalid requested interval')
    total=0
    for n in range(low,high+1):
        domain={(m,v) for m in range(3,n//12+1) for v in range(2,m+1)}
        missing=domain-coverage.get(n,set())
        print('n',n,'covered',len(domain)-len(missing),'of',len(domain),'missing',len(missing))
        if missing:raise ValueError(('incomplete coverage',n,sorted(missing)[:4]))
        total+=len(domain)
    return total


def main(name='bridge.gz',low=800,high=805):
    obj=read(name)
    coverage=collections.defaultdict(set)
    out=[]
    started=time.perf_counter()
    for args,tree in obj:
        if type(args) is not list or len(args) not in (5,6) or any(type(x) is not int for x in args):
            raise ValueError('bad root arguments')
        box=start(*args)
        lower,n,ml,mh,vl,vh=box[:6]
        audit(box,tree,out)
        for order in range(lower,n+1):
            for m in range(ml,mh+1):
                coverage[order].update((m,v) for v in range(vl,min(m,vh)+1))
    total=require(coverage,low,high)
    print('PASS',total,'cases',len(obj),'trees',len(out),'certificates',
          'worst integer gap',max(out),'seconds',round(time.perf_counter()-started,2))


if __name__=='__main__':
    if len(sys.argv)==1:main()
    elif len(sys.argv)==4:main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
    else:raise SystemExit('usage: python replay.py [archive.gz lower upper]')
