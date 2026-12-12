"""Small rectangle check for common-step avoider intersections. Standard library only."""
from math import gcd
from collections import Counter


def main():
    exceptions=[]
    trials=rectangles=0
    for t in range(3,64):
        for l in range(0,t//2+1):
            b=t-l
            rectangles+=1
            cells=sum(i+j>=3 for i in range(l+1) for j in range(b+1))
            p=0
            extra=Counter()
            cuts=Counter()
            for x in range(-l,b):
                for y in range(x+1,b+1):
                    if x==0 or y==0:
                        continue
                    k=gcd(x,y)
                    if k>1:
                        extra[k]+=1
                        continue
                    if (x,y) in ((-2,-1),(-1,1),(1,2)):
                        continue
                    p+=1
                    for h in range(2,(y-x)//2+1):
                        if (y-x)%h==0:
                            for boundary in range(x,y):
                                cuts[h,x%h,boundary]+=1
            worst={}
            for (h,r,_),v in cuts.items():
                worst[h,r]=max(worst.get((h,r),0),v)
            for (h,r),q in worst.items():
                trials+=1
                e=cells-p+q-extra[h]
                if e>0:
                    exceptions.append((l,b,h,r,cells,p,q,extra[h],e))
    print('Rectangles',rectangles,'positive-reservation classes',trials)
    print('(left, right, modulus, residue, cells, primitive bad, reserved, extras, excess)')
    for row in exceptions:
        print(row)
    if sorted(exceptions)!=[(3,3,2,1,10,10,2,1,1),(6,6,4,1,43,42,1,1,1),(6,6,4,3,43,42,1,1,1)]:
        raise ArithmeticError('unexpected exception list')


if __name__=='__main__':
    main()
