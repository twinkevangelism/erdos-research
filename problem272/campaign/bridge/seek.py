"""Find dual multipliers. Only model.check is needed to verify them."""
import os,sys,time,json
for s in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[s]='1'
import highspy as hi
import numpy as np
from model import *
def solve(box):
    ids=list(keys(box))
    matrix=np.asarray([plain(*shape(box),key) for key in ids],float)
    b=np.asarray([limit(box,key) for key in ids],float)
    factors=matrix.max(axis=1)
    factors[factors==0]=1
    matrix/=factors[:,None]
    b/=factors
    j,i=matrix.shape
    h=hi.Highs()
    h.setOptionValue("output_flag",False)
    h.setOptionValue('threads',1)
    h.addCols(i,-np.ones(i),np.zeros(i),np.full(i,hi.kHighsInf),0,[0],[],[])
    r,c=np.nonzero(matrix)
    h.addRows(j,np.full(j,-hi.kHighsInf),b,len(c),np.searchsorted(r,np.arange(j)).astype(np.int32),c.astype(np.int32),matrix[r,c])
    h.run()
    if h.getModelStatus()!=hi.HighsModelStatus.kOptimal:raise RuntimeError('optimizer error')
    x=-np.array(h.getSolution().row_dual)/factors
    proof=[(key,int(np.ceil(y*10**13))) for key,y in zip(ids,x) if y>1e-14]
    return check(box,proof),proof
if __name__=="__main__":
    start=time.perf_counter()
    for w1,w2,h1,h2 in [(0,804,0,162409),(620,700,0,10000),(700,700,5000,5000),(690,710,0,5000),(730,730,18000,18000),(780,780,25000,25000),(700,710,5000,10000)]:
        box=[805,805,21,21,16,16,w1,w2,h1,h2]
        gap,pf=solve(box)
        print(box,gap,len(pf),round(time.perf_counter()-start,3))
