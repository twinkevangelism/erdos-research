"""Lightweight negative controls plus direct tests of shared components."""
from replay import require, children, start, audit
from audit import cells
from limits import Q
import poolplus, pool_extra


def main():
    box=start(805,21,21,16,16)
    tests=[lambda:require({},800,800),
           lambda:require({800:{(3,2)}},800,800),
           lambda:children(box,(8,3.5)),
           lambda:audit(box,'empty',[]),
           lambda:audit(box,[[['a',1.0],1]],[])]
    for f in tests:
        try:f()
        except ValueError:continue
        raise RuntimeError('invalid test case passed')
    print('rejected',len(tests),'deliberately invalid inputs')
    ntests=0
    for v in range(2,68):
        for w in range(805):
            if cells(w,v)!=Q(w,v):raise ValueError((w,v))
            ntests+=1
    print('direct endpoint counts',ntests,'passed')
    poolplus.better=pool_extra.extra
    poolplus._check(14)


if __name__=='__main__':main()
