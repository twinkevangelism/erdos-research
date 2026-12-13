"""Integer proof for selected first-size cases at n=100. See STEP100.md."""
from functools import cache
from math import isqrt

# Each line fixes (m,v) and an inclusive interval for 2550 - I.
# Undisplayed step weights are 1000. No optimizer needed.
ARCHIVE = """
4 4 352 440 2=0 3=0 4=0 5=0 6=7 7=304 8=290 9=417 10=493 11=692 12=180 20=0 21=0
4 4 311 351 2=0 3=0 4=63 5=20 6=0 7=333 8=197 9=450 14=583 15=464 16=115 21=0 22=190 24=0
4 4 284 310 2=0 3=0 4=208 5=425 6=23 7=630 8=83 15=0 21=0
4 4 228 283 2=0 3=1 4=368 5=502 6=499 7=720 8=847 12=242 15=116 16=28 24=0 30=0
4 4 198 227 2=12 3=0 4=323 5=472 6=781 8=534 12=0 15=35 16=0 24=0
4 4 147 197 2=0 3=173 4=246 5=622 6=73 8=118 12=0 16=0 24=0
4 4 109 146 2=0 3=199 4=309 5=556 6=68 8=0 12=0 16=0 24=0
4 4 43 108 2=0 3=166 4=245 5=586 6=64 7=143 12=0 16=387 24=0
4 4 0 42 2=12 3=107 4=113 5=479 6=6 8=958 10=570 12=0 15=289 18=0 20=0 21=671 24=0 30=0
4 3 20 242 2=0 3=111 4=95 5=297 6=121 10=254 12=242 24=29 30=0 36=0 40=0 42=279
4 3 0 19 2=0 3=146 4=228 5=800 6=288 21=0 28=0 42=0 45=892
6 2 200 340 2=0 3=0 4=0 5=188 6=0 7=579 8=605 9=706 20=95 21=992 36=0 40=0 42=0 45=0 48=0
6 2 80 199 2=0 3=85 4=280 6=519 8=972 10=0 12=0 16=0 20=829 24=0 30=0 40=0 48=0
6 2 0 79 2=29 3=89 4=122 5=648 6=0 8=988 10=261 12=352 14=952 15=780 16=191 20=0 24=0 28=0 40=0 42=573 48=0
"""
P = tuple(i for i in range(2, 100) if all(i % a for a in range(2, i)))
D = {g: [h for h in range(2, g+1) if g % h == 0] for g in range(1,100)}
MIXED = {g: sum(sum(e % p == 0 for p in P) >= 2 for e in D[g])
         for g in D}


@cache
def ap_count(x, y, d, k):
    """APs of step d and size at least k through both x and y."""
    if (y-x) % d:
        return 0
    return sum(max(0, (100-y)//d + 1 - max(0, k-1-(y-x)//d-i))
               for i in range((x-1)//d+1))


@cache
def cap(d, k):
    """Maximum count through one pivot of a step-d line."""
    r = 99//d
    return max(sum(max(0, r-c+1-max(0,k-1-i)) for i in range(c+1))
               for c in range(r+1))


@cache
def interior(x, y, M):
    """Bound on non-AP rows through a pair, including ordered discounts later."""
    if not 1 <= x < y <= 100:
        raise ValueError('bad pair')
    lo = (102-isqrt(1+4*M))//2
    a, b = sorted((min(x,lo), min(101-y,lo)))
    if a*b <= M:
        return 98
    if M <= a*(b-a):
        t = M//a
    else:
        t = a+b-1-isqrt(4*(a*b-M)-1)
    # A repeated mark in the first t or last t sites must be congruent
    # to the anchors modulo h and strictly exterior to the pair.
    surcharge = sum(MIXED[h]*((h < x and (x-1)%h < t) +
                              (h <= 100-y and (100-y)%h < t))
                    for h in D[y-x])
    return min(98, t+surcharge)


@cache
def large(x, y, M):
    """Bound for a bucket with no non-AP of size three."""
    z = interior(x,y,M)
    g = y-x
    shared = 0
    if x > g:
        shared += min(z, interior(x-g,x,M), interior(x-g,y,M))
    if y+g <= 100:
        shared += min(z, interior(y,y+g,M), interior(x,y+g,M))
    for p in P:
        if g%p == 0:
            step = g//p
            shared += min(interior(x+i*step,x+(i+1)*step,M)
                          for i in range(p))
    return min(z, (98+shared)//2)


def combinations_budget(m,v,normal,big):
    if v == 2:
        # Either some non-AP triple misses x, or they all contain x.
        return max((m+2)*normal[0], m*normal[0]+(m-1)*big[0])
    t = big if v >= 4 else normal
    return max(sum(t[i+k] for i in range(v)
                   for k in range(m if i < j else m-j))
               for j in range(1,v))


def check(m,v,L,H,weights,combine=combinations_budget):
    k = max(v,3)
    steps = range(2, 99//(k-1)+1)
    if any(d not in steps or not 0 <= w <= 1000 for d,w in weights.items()):
        raise ValueError(weights)
    extras = m if v == 2 else 0
    q = (2550-L+extras)*1000
    q += sum((1000-weights.get(d,1000))*cap(d,k) for d in steps)
    normal = [0]*(v+m)
    big = [0]*(v+m)
    for x in range(1,101):
        for y in range(x+1,101):
            charge = sum(weights.get(d,1000)*ap_count(x,y,d,k) for d in D[y-x]
                         if d in steps)
            a = interior(x,y,H)
            b = large(x,y,H)
            for i in range(v+m):
                normal[i] = max(normal[i], 1000*min(a,98-i)+charge)
                big[i] = max(big[i], 1000*min(b,98-i)+charge)
    return (q+combine(m,v,normal,big))//1000


def main():
    seen = {}
    for line in ARCHIVE.splitlines():
        if not line:
            continue
        fields = line.split()
        m,v,L,H = map(int, fields[:4])
        weights = dict(tuple(map(int, it.split('='))) for it in fields[4:])
        if not 0 <= L <= H < 2550:
            raise ValueError('bad interval')
        value = check(m,v,L,H,weights)
        print((m,v),L,H,value)
        if value > 4975:
            raise ValueError(('failed box',m,v,L,H,value))
        seen.setdefault((m,v),set()).update(range(L,H+1))
    for m,v in [(4,3),(4,4),(6,2)]:
        k = max(v,3)
        ordinary = sum(cap(d,k) for d in range(2,99//(k-1)+1))
        plain = [98-i for i in range(v+m)]
        # For v=2 use the general two-star partition with partner discounts.
        pairs = (sum(plain[:m])+sum(plain[1:m]) if v==2 else
                 combinations_budget(m,v,plain,plain))
        cutoff = 2550 + (m if v == 2 else 0) + ordinary + pairs - 4975
        print((m,v),'tail from',cutoff)
        if not set(range(cutoff)).issubset(seen[m,v]):
            raise ValueError(('gap',m,v))
        print('PASS',m,v)


if __name__ == '__main__':
    main()
