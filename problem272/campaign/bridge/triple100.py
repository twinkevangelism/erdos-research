"""One triple or several at order 100. See TRIPLE100.md."""
from pathlib import Path
from step100 import check,cap


def charges(m,n,b):
    # All AP buckets charge steps >=2 and length >=4.
    one=max(sum(b[:m])+sum(b[1:m])+sum(b[2:m+1]),
            sum(b[:m])+sum(b[1:m+1])+sum(b[2:m]))+1000
    star=sum(n[:m])+sum(b[1:3])+sum(b[2:4])+3000*m
    few=sum(b[:m])+sum(b[1:m+1])+b[2]+1000*m
    many=n[0]+2*sum(b[1:m])+b[2]+3000
    return one,star,few,many


def selected(n,b):
    return charges(5,n,b)+charges(6,n,b)[1:]+charges(7,n,b)[1:2]


def blocks():
    for line in Path(__file__).with_name('extra100.txt').read_text().splitlines():
        p=line.split()
        lo,hi=map(int,p[:2])
        if not 0<=lo<=hi<=440:raise ValueError('bad interval')
        prices=dict(tuple(map(int,x.split('='))) for x in p[2:])
        yield lo,hi,prices


def verify():
    seen=set()
    peaks=[0]*8
    for L,H,w in blocks():
        by_box=[]
        def add(m,k,n,b):
            if k!=4:raise ValueError('wrong AP length')
            by_box[:]=selected(n,b)
            return max(by_box)
        # 7 supplies enough forbidden-site columns for every mode.
        value=check(7,4,L,H,w,add)
        upper=[value-(max(by_box)-val)//1000 for val in by_box]
        print('M',L,H,'upper estimates',upper)
        peaks=[max(x,y) for x,y in zip(peaks,upper)]
        seen.update(range(L,H+1))
    first=next(i for i in range(2551) if i not in seen)
    plain=[1000*(98-i) for i in range(11)]
    base=2550-first+sum(cap(d,4) for d in range(2,34))
    tail=[base+z//1000 for z in selected(plain,plain)]
    peaks=[max(x,y) for x,y in zip(peaks,tail)]
    print('tail',first,tail,'maxima',peaks)
    if 675+sum(cap(d,3) for d in range(1,50))>4975:
        raise ValueError('no common point for triples')
    if max(peaks)>4975:raise ValueError('unresolved')
    print('PASS (5,3), (6,3) with multiple triples, (7,3) star mode')


if __name__=='__main__':verify()
