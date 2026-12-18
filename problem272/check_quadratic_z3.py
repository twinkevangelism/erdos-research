"""Optional independent checks of the real-variable comparisons in QUADRATIC.md."""
import z3 as z


def test(name, formulas, expected=z.unsat):
    solver = z.SolverFor("QF_NRA")
    solver.add(*formulas)
    answer = solver.check()
    if answer != expected:
        raise ArithmeticError((name, answer, solver.model() if answer == z.sat else ""))
    print(name, answer)


def main():
    q = z.Q
    n, k, v, s, root, x = z.Reals("n k v s root x")
    test("initial", [
        n >= 300, k >= 0, k <= n/16,
        n + (n-1-k)*(n-2-k)/2 < (q(41125,100000)+q(13,600)+q(1,250))*n*n])
    # log(s) <= 9 + (s-5000)/5000 for s >= 5000.
    lower = q(294,1000)*s*s - ((1+9+(s-5000)/5000)/2 + q(7,4))*s
    test("large spans", [
        s >= 5000, root >= 0, root*root == s+1,
        10*(s*s/4+2*s+1)+18*root > 9*lower])
    for count, cap in [(1,2*n/3), (2,n/2), (15,n/3)]:
        test("aligned up to %d" % count, [
            n >= 300, 0 <= v, v <= (n+3)/4, 0 <= k, k <= cap,
            10*(n-v-n*n/250) + (n-1-k)*(n-2-k)/2 < 909*count+q(863,105)*n])

    # x = 1/n. Check the actual variable x instead of substituting 1/5000.
    alpha = q(85,1000)
    test("large order start", [
        0 <= x, x <= q(1,5000),
        (1-alpha)**2/2 - x/2 <= q(41125,100000) + q(12,5000) + q(1,250)])
    for p in (2,3,4,5,7,8,9,11):
        demand = 0
        for d in range(p,12):
            side = q(1,2*d) - alpha - x
            demand += ((q(1,d)-alpha+3*x)**2/2
                       - z.If(side > 0, side**2, 0))
        reserve = (q(1,p)-3*x)**2/2
        loss = z.If(1310*x*x > x/4, 1310*x*x, x/4)
        test("unaligned %d" % p, [
            x >= 0, x <= q(1,5000), demand + loss + q(1,250) > reserve])
        if p == 11:
            # This tests the relaxation only, never a set family.
            test("control p=11 at 1/240", [
                x == q(1,5000), demand + loss + q(1,240) > reserve], z.sat)


if __name__ == "__main__":
    main()
