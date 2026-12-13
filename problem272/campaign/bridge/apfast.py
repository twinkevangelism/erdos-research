"""Integer support functions for AP cells, triple pools and interval zones.

See APFAST.md for hypotheses and proof. Standard library only, n <= 805.
"""
from functools import lru_cache
from math import comb, gcd

LIMIT = 805


def _tables(tight):
    phi = list(range(LIMIT + 1))
    for p in range(2, LIMIT + 1):
        if phi[p] == p:
            for t in range(p, LIMIT + 1, p):
                phi[t] -= phi[t] // p
    phi[1] = 0  # No middle point on a pair of span one.
    if tight:
        phi[2] = 0  # Three-term APs reserved globally.
    pre = [0]
    prim = [0]
    for s in range(1, LIMIT + 1):
        pre.append(pre[-1] + phi[s])
        prim.append(prim[-1] + pre[s])
    low, high = prim.copy(), prim.copy()
    for s in range(4, LIMIT + 1):
        for q in range(2, s // 2 + 1):
            b, r = divmod(s + 1, q)
            a = 1 if q == 2 else phi[q]  # Number of reduced residue classes.
            low[s] += a * prim[b - 1] + max(0, r + a - q) * pre[b]
            high[s] += a * prim[b - 1] + min(a, r) * pre[b]
    return phi, prim, low, high


_BASE = _tables(False)
_TIGHT = _tables(True)
PHI, P, LOW, HIGH = _BASE


def _check(n, v, h, p, z):
    if not all(type(a) is int for a in (n, v, h, p, z)):
        raise TypeError("integer arguments required")
    if not 2 <= v <= n <= LIMIT or min(h, p, z) < 0:
        raise ValueError("need 2 <= v <= n <= 805 and nonnegative prices")


def _q(s, j):
    if s < j:
        return 0
    a = s // 2
    b = s - a
    return ((a + 1) * (b + 1) - comb(j + 1, 2)
            + comb(max(j - a, 0), 2) + comb(max(j - b, 0), 2))


def _release(maxs, j, h, p, z, primitive, tight):
    # Upper bound on costs freed by omitted cross cells, net of lost price.
    phi = (_TIGHT if tight else _BASE)[0]
    partial = [0]
    val = [0]
    for k in range(1, maxs + 1):
        cost = p * (phi[k] if primitive else k - 1 - int(tight and k % 2 == 0)) + 2 * z
        partial.append(partial[-1] + max(0, cost - (h if k >= j else 0)))
        val.append(val[-1] + partial[-1] - partial[(k + 1) // 2])
    if tight and j >= 3:
        # A short missing pair can save costs only when a distinct longer
        # interval through both is absent. Shift into the longer side.
        events = [0] * (maxs + 1)
        for k in range(2, j):
            at = 2 * (j + k - 3) - 1
            if at > maxs:
                break
            l = k + j - 2
            c = p * (phi[k] if primitive else k - 1 - (k % 2 == 0)) + 2 * z
            f = p * (phi[l] if primitive else l - 1 - (l % 2 == 0)) + 2 * z
            if h >= c + f:
                events[at] += (k - 1) * c
        remove = 0
        for s in range(maxs + 1):
            remove += events[s]
            val[s] -= remove
    return val


def _others(n, j, h, p, crt, tight):
    _, P, LOW, HIGH = _TIGHT if tight else _BASE
    # Increment by changes in floor(w / d) rather than scanning all d at each w.
    N = n - 1
    top = N // 2
    rel = _release(top, j, h, p, 0, True, tight)
    anyrel = _release(top, j, h, p, 0, False, tight)
    delta = [0] * n
    s0 = j - 1
    f = g = None
    for d in range(N // j, 1, -1):
        s = N // d
        for l in range(s0 + 1, s + 1):
            price = h * _q(l, j)
            a = price - p * P[l] + rel[l]
            b = price - p * LOW[l] + anyrel[l]
            if f is None or a > f:
                f = a
            if g is None or b > g:
                g = b
        s0 = s
        initial = max(0, min(price, f, g if crt else f))
        delta[0] += initial
        prev = initial
        for m in range(2, s + 1):
            if prev == price:
                break
            amt = min(price, f + p * P[m])
            if crt:
                amt = min(amt, g + p * HIGH[m])
            amt = max(0, amt)
            delta[m * d] += amt - prev
            prev = amt
    return delta


@lru_cache(maxsize=256)
def responses(n, v, h, p, z=0, crt=True, tight=False):
    """Bound h*#AP + p*sum(Pool) + z*(n**2-W), indexed by unit span w.

    v is a lower bound on the size of every AP member. For no unit interval
    use w=0. Infeasible spans 1..v-2 reuse that index. tight=True reserves
    all three-term APs and forces coverage of selected short endpoint pairs.
    """
    _check(n, v, h, p, z)
    j = v - 1
    rel = _release(n - 1, j, h, p, z, False, tight)
    delta = _others(n, j, h, p, crt, tight)
    const = p * (comb(n, 3) - ((n - 1)**2 // 4 if tight else 0)) + z * n * n
    out = []
    for w in range(n):
        const += delta[w]
        if w < j:
            out.append(out[0] if out else const)
        else:
            out.append(const + h * _q(w, j) - p * (comb(w + 1, 3) - (w*w // 4 if tight else 0))
                       - z * (w + 1) ** 2 + rel[w])
    return tuple(out)


def response(n, v, w, h, p, z=0, crt=True, tight=False):
    """Single-span upper bound. See responses()."""
    if not 0 <= w < n:
        raise ValueError("span outside [0,n-1]")
    return responses(n, v, h, p, z, crt, tight)[w]


def best(n, v, h, p, z=0, lo=0, hi=None, crt=True, tight=False):
    """Return (upper bound, first maximizing index) over inclusive [lo, hi]."""
    hi = n - 1 if hi is None else hi
    if not 0 <= lo <= hi < n:
        raise ValueError("invalid span interval")
    r = responses(n, v, h, p, z, crt, tight)
    b = max(r[lo:hi + 1])
    return b, r.index(b, lo, hi + 1)


def frontier(n, v, w, h, p, z=0):
    """Relaxed step-one optimizer (AP cells, covered triples, W).

    Does not include n**2 or C(n,3) constants. A relaxation need not be
    physically attainable.
    """
    _check(n, v, h, p, z)
    if not 0 <= w < n:
        raise ValueError("span outside [0,n-1]")
    if w < v - 1:
        return 0, 0, 0
    count, pool, zone = _q(w, v - 1), comb(w + 1, 3), (w + 1) ** 2
    for k in range(2, w + 1):
        t = min(k - 1, w // 2, w + 1 - k)
        if k < v - 1 or p * (k - 1) + 2 * z > h:
            if k >= v - 1:
                count -= t
            pool -= t * (k - 1)
            zone -= 2 * t
    return count, pool, zone

@lru_cache(maxsize=256)
def _constant(n, v, h):
    """All nonunit terms with unit weight on the private triple pool."""
    _check(n, v, h, 1, 0)
    acc = comb(n, 3) - (n-1)**2 // 4
    out = []
    for change in _others(n, v-1, h, 1, True, True):
        acc += change
        out.append(acc)
    return tuple(out)


def _sqsum(t):
    return t*(t+1)*(2*t+1)//6


def _tail(w, k):
    """Balanced strict cross pairs with span >= k, and their non-AP triples."""
    r = w + 1 - max(k, 2)
    if r <= 0:
        return 0, 0
    b = min(r, w//2)
    count = b*(b+1)//2
    mid = (b//2)*(b//2+1) if w % 2 else ((b+1)//2)**2
    weight = w*count - _sqsum(b) - mid
    if r > b:
        u, t = w-b-1, w-r-1
        count += (u*(u+1)-t*(t+1))//2
        weight += _sqsum(u)-_sqsum(t)-((u+1)//2)**2+((t+1)//2)**2
    return count, weight


def _marginal(w, j, H):
    # Hth greatest cost, with zeros when more holes than eligible crosses.
    from math import isqrt
    if not H:
        return 2*w+2
    b = w//2
    if H <= b*(b+1)//2:
        k = w-(isqrt(8*H-7)-1)//2
    else:
        rem = b*(w-b) - H
        if rem < 0:
            return 0
        k = (isqrt(8*rem+1)-1)//2 + 2
    return 2*((k-1)//2) if k >= j else 0


def conditioned(n, v, h, w, Hlo, Hhi):
    """Bound h*#AP + sum(Pool) for Hlo <= Q(w,v-1)-#unit <= Hhi.

    Here Q(s,j) = _q(s,j) in the source, with j=v-1, i.e. balanced
    maximum #unit of length >=v on a support of w+1 points. Includes
    global AP triple reserve, CRT, short-cell injection. All integers.
    """
    if not 0 <= w < n or Hhi < Hlo:
        raise ValueError("invalid span or hole range")
    const = _constant(n, v, h)[w]
    j = v - 1
    if w < j:
        return const
    cells = _q(w, j)
    lo, hi = min(cells, max(Hlo, 0)), min(cells, max(Hhi, 0))
    cnt, cost = _tail(w, max(j, 2*(h//2)+3))
    if cnt < lo or cnt > hi or hi == 0:
        H = min(hi, max(lo, cnt))
        r = _marginal(w, j, H)
        cnt, cost = _tail(w, max(j, 2*(r//2)+3))
    else:
        r = h
    release = cost - r*cnt + (r-h)*(hi if r > h else lo)
    # For short crosses, only terms failing the extension test remain.
    if j >= 3:
        cut = (r-j+5)//2 if j % 2 else 2*((r-j+2)//4)+2
        cut = min(cut, (w-2*j+7)//2)
        if cut < j-1:
            release += _tail(w, cut+1)[1] - _tail(w, j)[1]
    return const + h*cells - comb(w+1, 3) + w*w//4 + release


def _require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def _small(n):
    from itertools import combinations
    triples = list(combinations(range(n), 3))
    always = sum(1 << i for i,(a,b,c) in enumerate(triples) if a + c == 2*b)
    members = []
    for mask in range(1, 1 << n):
        pts = [x for x in range(n) if mask >> x & 1]
        if len(pts) < 2:
            continue
        d = pts[1] - pts[0]
        if any(b-a != d for a,b in zip(pts, pts[1:])):
            continue
        cover = sum(1 << i for i, t in enumerate(triples) if set(t) <= set(pts))
        zone = sum(1 << (x*n+y) for x in pts for y in pts) if d == 1 else 0
        members.append((mask, len(pts), cover, zone, mask if d == 1 else 0))
    links = [[j for j in range(i+1, len(members)) if item[0] & members[j][0]]
             for i, item in enumerate(members)]
    edges = [sum(1 << j for j in js) for js in links]
    prices = ((0,1,1),(3,0,1),(100,1,0),(1,3,2),(4,1,1),(13,5,0))
    cases = {(v,w): [(h,p,z,responses(n,v,h,p,z,tight=tight)[w],tight)
                      for h,p,z in prices for tight in (False,True)]
             for v in range(2,n+1) for w in range(n)}
    def rec(cands, size, v, cover, zone, unit):
        w = unit.bit_length() - (unit & -unit).bit_length()
        missed = n*n-zone.bit_count()
        base = len(triples)-cover.bit_count()
        sharp = len(triples)-(cover|always).bit_count()
        for h,p,z,mx,tight in cases[v,w]:
            _require(h*size+p*(sharp if tight else base)+z*missed <= mx, (n,w,v,h,p,z))
        count = 1
        while cands:
            bit = cands & -cands
            cands -= bit
            i = bit.bit_length()-1
            _, t, a, b, c = members[i]
            count += rec(cands & edges[i], size+1, min(v,t), cover|a, zone|b, unit|c)
        return count
    return rec((1 << len(members))-1,0,n,0,0,0)



def _conditioned_tests():
    from time import perf_counter
    for w in range(1,63):
        b = w//2
        for k in range(1, w+2):
            costs = [2*((x+y-1)//2) for x in range(1, b+1)
                     for y in range(1, w-b+1) if x+y >= k]
            _require(_tail(w,k) == (len(costs),sum(costs)), ('tail',w,k))
            for H,cost in enumerate(sorted(costs, reverse=True)+[0],1):
                _require(_marginal(w,k,H)==cost, ('price',w,k,H))
    # Enumerate every unit subfamily fitting a pivot through order 6.
    count = 0
    for n in range(2,7):
        for pivot in range(n):
            options = [(a,b) for a in range(pivot+1) for b in range(pivot,n) if a<b]
            for mask in range(1,1<<len(options)):
                intervals = [v for i,v in enumerate(options) if mask>>i & 1]
                v = min(b-a+1 for a,b in intervals)
                w = max(b for a,b in intervals) - min(a for a,b in intervals)
                cost = len({(i,j,k) for a,b in intervals for i in range(a,b)
                            for k in range(i+2,b+1) for j in range(i+1,k) if 2*j != i+k})
                H = _q(w,v-1)-len(intervals)
                for h in (0,1,2,4,9):
                    val = _constant(n,v,h)[w]+h*len(intervals)-cost
                    for lo,hi in ((H,H),(max(0,H-2),H+1)):
                        _require(val<=conditioned(n,v,h,w,lo,hi), ('holes',intervals,H,h))
                count += 1
    print("unit subfamilies with pivot",count)
    start = perf_counter()
    acc = sum(conditioned(805,16,950,w,h,h+49)
              for w in range(500,805) for h in range(0,10000,50))
    print("61000 conditioned bounds",round(perf_counter()-start,4),"seconds, sum",acc)


def _replay():
    _conditioned_tests()
    from itertools import combinations
    from time import perf_counter
    for s in range(1, 33):
        triples = [(a, gcd(b-a,c-a), a+c == 2*b)
                   for a,b,c in combinations(range(s+1), 3)]
        for shift in range(s+1):
            for tight, (_,prim,lo,hi) in ((False,_BASE),(True,_TIGHT)):
                c = sum(gcd(a-shift,g)==1 for a,g,ap in triples if not (tight and ap))
                _require(lo[s] <= c <= hi[s], ('gcd',s,shift,tight))
                _require(sum(g==1 for a,g,ap in triples if not (tight and ap)) == prim[s], 'primitive')
    print("exhaustive AP subfamilies", [_small(n) for n in range(2,7)])
    for n,v in ((100,8),(300,14),(805,16)):
        for h,p,z in ((0,0,1),(5,3,1),(n,1,5),(1000,1,38)):
            r = responses(n,v,h,p,z)
            weak = responses(n,v,h,p,z,crt=False)
            _require(all(a<=b for a,b in zip(r,weak)), 'primitive upper')
            for w in range(v-1,n):
                count,used,zone = frontier(n,v,w,h,p,z)
                free = _release(w, v-1, h, p, z, False, False)[w]
                val = h*_q(w,v-1)-p*comb(w+1,3)-z*(w+1)**2+free
                _require(val == h*count-p*used-z*zone, 'unit')
        print(n, "primitive, CRT, tightened",
              [best(n,v,1000,1,38,crt=c,tight=t)
               for c,t in ((False,False),(True,False),(True,True))])
    start = perf_counter()
    acc = sum(best(805,16,800+i,1,38,tight=True)[0] for i in range(100))
    print("100 new 805-span sweeps", round(perf_counter()-start,4), "seconds, sum", acc)


if __name__ == '__main__':
    _replay()
