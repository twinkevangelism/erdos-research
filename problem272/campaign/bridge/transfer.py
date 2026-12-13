"""Reuse certified multipliers after changing the ambient interval."""
import generate as gen
from generate import *
from replay import read
from bundle import write

def recert(b,t,d):
    global hits,checks
    if b[8]>Q(b[7],b[4]) or (b[6] and b[7]<b[4]-1):return 'empty'
    if t=='empty':return make(b,d)
    if type(t[0]) is int:
        i,x,sub=t
        if x>=b[i+1]:return recert(b,sub[0],d)
        if x<b[i]:return recert(b,sub[1],d)
        return [i,x,[recert(b1,c,d+1) for b1,c in zip(children(b,(i,x)),sub)]]
    checks+=1
    t=[([*key[:-1],min(key[-1],b[1])] if key[0]=='m' else key,mult) for key,mult in t]
    if check(b,t)<=0:
        hits+=1
        return t
    return make(b,d)

def transfer(name,file,a,z):
    global hits,checks
    initial=time.perf_counter()
    out=[]
    for args,tree in read(file):
        if len(args)==6 and args[5]<=a:continue
        n,ml,mh,vl,vh=args[:5]
        if ml>z//12:continue
        task=(z,ml,mh,vl,vh,a)
        hits=checks=gen.tests=0
        try:proof=recert(start(*task),tree,0)
        except RuntimeError as err:
            print('not closed',task,hits,checks,gen.tests,err,round(time.perf_counter()-initial,1),flush=True)
            continue
        out.append([task,proof])
        write(name+'.tmp',out)
        os.replace(name+'.tmp',name)
        print('closed',task,hits,checks,gen.tests,round(time.perf_counter()-initial,1),flush=True)
if __name__=='__main__':transfer(*sys.argv[1:3],*map(int,sys.argv[3:]))
