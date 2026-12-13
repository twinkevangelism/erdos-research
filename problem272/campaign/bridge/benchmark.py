"""One-factor ablations. The archive and verifier do not import this script."""
from seek import solve
from model import B
import dyadic
def measure():
    original = dyadic._slots
    n = 805
    cases = [(805,n,21,21,16,16,w,w,H,H)
             for w,H in [(710,5000),(760,15000),(800,20000),(804,20000),(804,30000)]]
    print('span holes  with_zone  no_zone')
    for b in cases:
        dyadic.mark.cache_clear()
        with_zone=solve(b)[0]
        try:
            dyadic._slots=lambda n,o,t,m: n if t<n else 0
            dyadic.mark.cache_clear()
            without_zone=solve(b)[0]
        finally:
            dyadic._slots=original
            dyadic.mark.cache_clear()
        print(b[6],b[8],with_zone,without_zone)
    print("B",[(n,B(n)) for n in range(800,806)])
if __name__=='__main__':measure()
