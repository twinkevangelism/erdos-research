"""Integer comparisons for QUADRATIC.md. Standard library only."""
from fractions import Fraction as Q
from math import factorial, gcd, isqrt

M = 5000
PRIMES = [p for p in range(2, M) if all(p % i for i in range(2, isqrt(p)+1))]
SMALL = [p for p in PRIMES if 3 <= p <= 23]


def pairs(x):
    return x*(x-1)//2 if x >= 2 else 0


def sieve(s, shifted):
    # Union bound, adding back common multiples of 2p for odd p <= 23.
    blocked = 0
    for p in PRIMES:
        if p > s:
            break
        blocked += pairs((s+p-1)//p if shifted else s//p)
    recovered = sum(pairs(s//(2*p)-1-shifted) for p in SMALL)
    return pairs(s) - blocked + recovered


def weights():
    # Prefix table of coprime pairs in a positive rectangle. The
    # one-sided count for length a adds the new pairs (b,a), b<a.
    limit = 500
    cross = [[0]*(limit+1) for _ in range(limit+1)]
    axis = [0]*(limit+1)
    for a in range(1, limit+1):
        for b in range(1, limit+1):
            cross[a][b] = (cross[a-1][b] + cross[a][b-1] - cross[a-1][b-1]
                           + (gcd(a,b) == 1))
        axis[a] = axis[a-1] + cross[a][a-1] - cross[a-1][a-1]

    peak, envelope, cost = 0, 0, Q(0)
    increases = []
    for s in range(M):
        centred = sieve(s, False)
        shifted = sieve(s, True)
        if 2 <= s <= limit:
            value = max(10*((a+1)*(s-a+1)-1-(a>0)-(s>a))
                        - 9*(axis[a]+axis[s-a]+cross[a][s-a])
                        for a in range(s+1))
        elif s > limit:
            value = 10*(s*s//4 + s - 2) - 9*centred
        else:
            value = 0
        if value > envelope:
            increases.append((s, value-envelope))
            cost += Q(value-envelope, s)
            envelope = value
        for extra, count in [(s, shifted), (2*s, centred)]:
            # E and U each bounded via the same quadratic, with
            # 2 sqrt(s+1) and the negative sieve term entering E only.
            peak = max(peak, 10*(s*s//4 + extra + 1)
                       + isqrt(324*(s+1)) - 9*count)
    return peak, cost, increases


def intervals(m, d, k):
    w = m//d + 1
    return (pairs(w-k+2) - pairs((w-1)//2-k+2) - pairs(w//2-k+2))


def min_k(n, ap_bound, exceptions):
    # Smallest k for which n + binom(n-1-k,2) < ap_bound + exceptions.
    x = ap_bound + exceptions - n - 1
    if x < 0:
        return n
    return max(2, n-1 - (1+isqrt(1+8*x))//2)


def unaligned(n, exceptions):
    m = n-1
    j = [0]+[(m//d+2)**2//4-3 for d in range(1, m//2+1)]
    total = sum(j)
    start = min_k(n, total + m, exceptions)
    if start <= 2:
        return False
    top = m//(start-1)
    powers = set()
    for prime in PRIMES:
        if prime > top:
            break
        p = prime
        while p <= top:
            powers.add(p)
            p *= prime
    for p in sorted(powers):
        base = total-sum(j[p::p])
        kmax = m//p+1
        k = start
        while k <= kmax:
            cap = sum(intervals(m,d,k) for d in range(p,m//(k-1)+1,p))
            raised = min_k(n, base+kmax+cap, exceptions)
            if raised <= k:
                break
            k = raised
        if k > kmax:
            continue
        only = mixed = 0
        for d in range(1,m//(k-1)+1):
            u = intervals(m,d,k) if any(t >= p and d%t == 0 for t in powers) else 0
            loss = 0
            if d % p and d*k <= m:
                loss = min(131 if p//gcd(p,d)==2 else 19, pairs(m//d-k+2))
            only += u
            mixed += max(u, loss)
        need = n + pairs(m//p-1)
        used = kmax + max(mixed, only+m//4) + exceptions
        if used > need:
            return False
    return True


def tail(p):
    def allowance(d):
        x = Q(1,d)
        u = Q(85,1000)
        return (x-u+Q(3,M))**2/2 - max(0,x/2-u-Q(1,M))**2
    return ((Q(1,p)-Q(3,M))**2/2 - sum(allowance(d) for d in range(p,12))
            - max(Q(10*131,M*M),Q(1,4*M)) - Q(1,250))


def require(condition):
    # The repository runs Python with -O.
    if not condition:
        raise ArithmeticError("failed bound")


def eventual():
    n = 500000
    coeff = [0,323,626,827,1028,1228,1400,1500]
    near = Q(0)
    for j in range(1,8):
        capacity = j + min(2,j) + min(6, j*(1+Q(39,132*j+38)))
        require(100*capacity <= coeff[j])
        near += Q(22,17)*Q(coeff[j]-coeff[j-1],100*(132*j+38))
    # log(n) < 13.2 and log2(n) < 19 at the starting point.
    require(n < 2**19)
    require(sum(Q(66,5)**k/factorial(k) for k in range(41)) > n)
    far = Q(210,209)*(Q(1,39) + Q(39*71,5*n))
    require(Q(41125,100000) + Q(15,n) + Q(1,2*n) < Q(412,1000))
    require(209**2 < Q(88,1000)*n)
    require(near < Q(559,10000) and far < Q(269,10000))
    print("Near and far upper coefficients", near, far)
    for a,b in [(52,139), (139,770), (770,840)]:
        fraction = Q(a,10000)
        require(Q(88,1000)-1/(fraction*(fraction*n-1)) > Q(b,10000))


def main():
    # Elementary logarithm bounds used at the two cutoffs.
    for t, limit in [(Q(11,2),150), (Q(9),5000)]:
        require(sum(t**k/factorial(k) for k in range(41)) > limit)
    require([intervals(9,1,k) for k in (1,2,3,10,11)] == [30,29,27,1,0])
    require(Q(27,100)+sum(Q(1,8*p*p) for p in SMALL) > Q(294,1000))
    require(sum(Q(7,4*p) for p in SMALL) < Q(7,4))
    # At M the large-span sieve dominates even the larger weighted count.
    lower = Q(294,1000)*M*M - (5+Q(7,4))*M
    require(9*lower > 10*(M*M//4+2*M+1) + 18*(isqrt(M+1)+1))
    peak, cost, increases = weights()
    require(peak == 909 and cost < Q(411,50))
    print("Active maximum", peak, "inactive cost", cost, "increments", increases)
    require(Q(15,16)**2/2 > Q(41125,100000)+Q(13,600)+Q(1,600)+Q(1,250))
    for scale, steps in [(3,1), (2,2), (Q(3,2),15)]:
        # Positive leading coefficient, positive value and slope at 300.
        a = 1/(2*Q(scale)**2) - Q(10,250)
        b = -3/(2*Q(scale)) + Q(15,2) - Q(411,50)
        c = 1 - Q(15,2) - peak*steps
        require(a > 0 and 600*a+b > 0 and a*300**2+300*b+c > 0)

    bad = [n for n in range(200,M) if not unaligned(n,n*n//250)]
    print("Unresolved by finite unaligned test", len(bad), "last", max(bad, default=0))
    require(not any(n >= 300 for n in bad))
    require(Q(915,1000)**2/2 > Q(41125,100000)+Q(12,M)+Q(1,2*M)+Q(1,250))
    margin = min((tail(p), p) for p in (2,3,4,5,7,8,9,11))
    print("Smallest normalized unaligned margin", margin[0], "p", margin[1])
    require(margin[0] > 0)
    eventual()


if __name__ == '__main__':
    main()
