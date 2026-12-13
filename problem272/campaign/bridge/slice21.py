"""One fixed first cut and shortest size across many orders."""
from replay import read, audit, start
import sys, time


def verify(name='slice21.gz'):
    begin=time.perf_counter()
    proofs=read(name)
    out=[]
    orders=set()
    for args,tree in proofs:
        box=start(*args)
        if box[2:6]!=(21,21,16,16):raise ValueError('wrong slice')
        audit(box,tree,out)
        orders.update(range(box[0],box[1]+1))
    if orders!=set(range(300,806)):raise ValueError('unverified orders')
    print('PASS m=21 v=16',len(orders),'orders',len(proofs),'trees',len(out),'certificates',
          'worst gap',max(out),'seconds',round(time.perf_counter()-begin,2))


def build(name):
    import generate as gen
    from bundle import write
    begin=time.perf_counter()
    proofs=[]
    n=805
    while n>=300:
        width=10 if n>=675 else 12 if n>=550 else 16 if n>=470 else 20
        while True:
            args=(n,21,21,16,16,max(300,n-width))
            gen.tests=0
            try:
                tree=gen.make(start(*args))
                break
            except RuntimeError:
                if not width:raise
                width//=2
        proofs.append([args,tree])
        write(name,proofs)
        print(args[-1],n,gen.tests,round(time.perf_counter()-begin,2),flush=True)
        n=args[-1]-1


if __name__=='__main__':
    if len(sys.argv)==2 and sys.argv[1]=='--build':build('slice21.gz')
    else:verify()
