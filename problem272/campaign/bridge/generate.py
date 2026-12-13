from seek import *
from replay import start,children,gzip

def cut(b,depth):
    n,_,ml,mh,vl,vh,l,r,x,y=b
    if l==0 and r==n-1:return (6,3*n//4)
    if x==0 and y>n*n//12:return (8,n*n//14)
    if l==3*n//4+1 and r==n-1:return (6,7*n//8)
    if (r-l)*330>=min(y,Q(r,vl))-x and l<r:return (6,(l+r)//2)
    if x<y:return (8,(x+min(Q(r,vl),y))//2)
    if l<r:return (6,(l+r)//2)
    raise RuntimeError(('survivor',b))

def make(b,depth=0):
    global tests
    if b[8]>Q(b[7],b[4]) or (b[6] and b[7]<b[4]-1):return 'empty'
    tests+=1
    gap,proof=solve(b)
    if gap<=0:return proof
    if depth>=19:raise RuntimeError(('narrow',b,gap))
    i,u=cut(b,depth)
    return [i,u,[make(bb,depth+1) for bb in children(b,(i,u))]]

def generate(name,tasks):
    out=[]
    initial=time.perf_counter()
    global tests
    for args in tasks:
        tests=0
        try:tree=make(start(*args))
        except RuntimeError as err:
            print('not closed',args,tests,err,round(time.perf_counter()-initial,1),flush=True)
            continue
        out.append([args,tree])
        with gzip.open(name+'.tmp','wt',encoding='utf-8') as f:json.dump(out,f,separators=(',',':'))
        os.replace(name+'.tmp',name)
        print('closed',args,tests,round(time.perf_counter()-initial,1),flush=True)
if __name__=='__main__':generate(sys.argv[1],[tuple(map(int,t.split(','))) for t in sys.argv[2:]])
