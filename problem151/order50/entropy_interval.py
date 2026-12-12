"""Rational certificate for the optimizer bracket and leading coefficient."""
from fractions import Fraction as Q
from math import isqrt


def log_bounds(x, terms=80):
    # log x = 2 atanh((x-1)/(x+1)). Bound the tail by a geometric sum.
    assert x > 0
    z = (x - 1)/(x + 1)
    assert isinstance(z, Q) and abs(z) < 1
    v = 2*sum(z**(2*i+1)/(2*i+1) for i in range(terms))
    err = 2*abs(z)**(2*terms+1)/((2*terms+1)*(1-z*z))
    return v-err, v+err


def f_bounds(x):
    l, h = log_bounds(1-x)
    a, b = log_bounds(x)
    return (1+x)*l-x*b, (1+x)*h-x*a


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    left = Q("0.24148514180881117355")
    right = left + Q(1, 10**20)
    assert f_bounds(left)[0] > 0 and f_bounds(right)[1] < 0
    scale = 10**25
    a = Q(isqrt(int(left*scale**2)), scale)
    b = Q(isqrt(int(right*scale**2))+1, scale)
    assert 0 < a*a <= left < right < b*b
    lo, hi = log_bounds(Q(2))
    d_lo = -log_bounds(1-left)[1]
    d_hi = -log_bounds(1-right)[0]
    assert 0 < d_lo < d_hi and lo > 0
    lower = Q("1.232377608938216418")
    upper = lower + Q(1, 10**18)
    assert lower < lo*a/d_hi <= hi*b/d_lo < upper
    print("0.24148514180881117355 < u < 0.24148514180881117356")
    print("1.232377608938216418 < 2/A < 1.232377608938216419")


if __name__ == "__main__":
    main()
