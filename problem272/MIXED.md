# Arbitrary members through a point, progression avoiders in any residues

**Theorem for review.** Let $n\ge74$ and let $\mathcal F$ consist of distinct subsets of $[n]$ with empty total intersection. Every two different members intersect in a nonempty arithmetic progression (AP), allowing one or two terms. If there is a point $c$ through which **all non-AP members** pass, then
$$
|\mathcal F|\le H(n)=1+\binom n2.
$$

The all-aligned and all-unaligned cases follow from [MAXIMAL_GCD.md](MAXIMAL_GCD.md) and [UNALIGNED.md](UNALIGNED.md). We prove the mixed case here. Both kinds of avoiders can occur at arbitrarily many steps as far as the hypotheses are concerned. The proof uses integer checks in [mixed.cpp](mixed.cpp). There is no claim of an unrestricted upper bound.

The [finite supplement](MIXED50.md) extends the result to $n\ge50$.
The [exception bound](EXCEPTIONS.md) treats additional non-AP avoiders.

## Two counts and a forbidden prime power

Assume a counterexample. There are no empty sets or singleton members. Translate $c$ to zero in $[-A,B]$, putting $m=A+B=n-1$. Rooted members contain zero. The other members, called avoiders, are APs by hypothesis. Let $k$ be their minimum length. An aligned avoider of step $d$ is on the multiples of $d$. It lies to one side of zero. Reflect so all aligned avoiders are positive, possible by intersection. The other avoiders are unaligned.

At each step, AP members are intervals on one residue line with a common term, by pairwise intersection. Put $T(x)=x(x+1)/2$ for positive integers and zero otherwise. For $w=\lfloor m/d\rfloor+1$ an upper bound on the number of APs at that step of length at least $k$ is
$$
U_d=T(w-k+1)-T(\lfloor(w-1)/2\rfloor-k+1)-T(\lfloor w/2\rfloor-k+1).
$$
Subtract intervals lying strictly on either side of the common term and use convexity. For length at least three, $2d\le m$, this gives $J_d=\lfloor(w+1)^2/4\rfloor-3$. Hence at most $\mathcal A=m+\sum_{2d\le m}J_d$ members are APs, since pair members are a star or lie in a triangle.

Write $Z$ for the actual number of AP members. A [pair matching](pair-degree.md) on a shortest avoider bounds the number of non-AP members by $\binom m2-\binom{m-k}2$. Indeed these members all contain zero and each meets that avoider. Thus
$$
Z> n+\binom{m-k}2. \tag{1}
$$

For each unaligned step choose a prime power dividing the step but not the residue. Let $p$ be the smallest of the chosen powers. Its witness avoids all multiples of $p$. No AP member on a step divisible by $p$ can be rooted or aligned. An unaligned step must be divisible by some prime power at least $p$ and be at most $D=\lfloor m/(k-1)\rfloor$. There are at most $k$ rooted pairs.

## Charging rooted non-APs

For a pair of distinct nonzero offsets in a rooted row, its hull is the AP spanning them and zero in steps of their gcd in absolute value. A pair whose hull is missing a point in the row is *defective*. It is private among rooted rows, since every AP containing the three points contains the entire hull. A defective pair is *bad*, meaning it does not form an AP triple with zero.

Each rooted non-AP contains a defect with gcd indivisible by $p$. A nearest nonzero point $u$ that is a multiple of $p$ gives such a defect with any hit on the witness, since a filled hull would force $u$ to divide the hit. Otherwise pair $u$ with a nonmultiple of $u$, if present, or with an extreme beyond a gap on its grid.

Assign each rooted non-AP to the **largest** such gcd $d$. Restrict the row to multiples of $d$ and divide by $d$, obtaining a trace on $[-a,b]$ where $a=\lfloor A/d\rfloor$, $b=\lfloor B/d\rfloor$. Each trace has a primitive defect (coprime endpoints). Every imprimitive defect has **both** endpoints divisible by
$$q=p/\gcd(p,d)>1,$$
since otherwise its gcd multiplied by $d$ would be a larger permitted defective gcd. Privacy holds for defects of the traces.

Write $K_d$ for the number of primitive pairs of nonzero offsets on this scaled line. These budgets sum over all steps to $\binom m2$. At steps $p\nmid d$ define $E_d$ as the number of assigned non-APs, rooted APs of step $d$ and size at least three, and aligned avoiders of that step combined, minus $K_d$. Unaligned avoiders will be counted separately.

The first two classes alone use at most $K_d$. Give each assigned row one primitive defect, and each AP triple its good pair. [The starred rectangle estimate](STAR.md) bounds rooted APs of size at least four by their covered primitive bad pairs up to a possible excess of one when $a,b\ge2$. The good pair $\{-2,-1\}$ is then free because its triple misses every positive aligned avoider. Covered pairs cannot be defective in another row. Thus $E_d$ is at most the number of aligned avoiders of step $d$.

The total budget at steps divisible by $p$ is $\binom{\lfloor A/p\rfloor+\lfloor B/p\rfloor}2$. If $v$ is the number of rooted pairs and $G_1$ the number of unaligned avoiders, our counterexample must satisfy
$$
v+G_1+\sum_{p\nmid d}E_d >
n+\binom{\lfloor A/p\rfloor+\lfloor B/p\rfloor}2. \tag{2}
$$

## The aligned local bound with imprimitive defects

Fix a step with aligned avoiders. Use scaled coordinates and set $N=a+b$. The scaled avoiders have common interval $[L,R]$ where $L$ is the greatest left endpoint and $R$ the least right endpoint. Write $\ell=L-1$, $r=b-R$. Let $t$ be the largest positive endpoint of a rooted AP counted here, or $\ell$ if none. The possible avoider and rooted AP cells together number at most
$$
C=L(r+1)+(a+1)(t-\ell).
$$
We count every interval $[u,w]$ with $1\le u\le L$ and $R\le w\le b$, and each $[-i,j]$ with $0\le i\le a,\ L\le j\le t$. Counting possible pairs or singletons here only weakens the bound.

First use two charges as in [MAXIMAL_GCD.md](MAXIMAL_GCD.md), testing **primitive defects only**.

1. If a primitive defect $x<y$ touches $[L,R]$ and $y\le t$, it has $x<0$ since a rooted interval attains $t$. Use the missing cell $[x,y]$, absent by privacy. Otherwise a primitive defect touching the core with $y>t$ is counted in $Q$, the number of primitive bad pairs of this form.
2. Failing that, choose a primitive defect $1\le x<L\le R<y$ of least gap if possible. With no avoider strictly inside $[x,y]$, use the missing cell $[x+1,y-1]$. If there is such an avoider, use $[x,y]$. Indeed if $[x,y]$ were itself present the trace on it would be an AP from $x$ to $y$ with an interior point. Consecutive pairs of this AP are primitive by $\gcd(x,y)=1$ and defective. A step larger than one gives a gap, and for step one an earlier missing point in $[0,x]$ is forced by the original defect. A consecutive pair now touches the core or crosses it with smaller gap, a contradiction. Privacy gives injectivity within each rule. A cell used by the second rule contains a strictly interior avoider, so cannot also be used by the first rule of this step.

Consider a remaining trace. It contains a positive point at most $R$ and one at least $L$. If all its positive points are multiples of $q$, a negative nonmultiple $v'$ exists by the primitive defect. Its pair with each positive point must be a primitive defect. A filled hull would produce a positive nonmultiple of $q$. Thus there are points $x<L$ and $y>R$ with primitive defects $\{x,v'\},\{y,v'\}$.

Otherwise let $h$ be the least positive nonmultiple of $q$. Any filled hull through $h$ and another point forces that point to be divisible by $h$, because the positive gcd on the hull is a nonmultiple of $q$. Any defect incident to $h$ is primitive. Consequently $h>R$ is impossible by pairing it with a positive point at most $R$. Nor is $L\le h\le R$ possible, since every hull through $h$ would be filled, making the entire trace an AP on its grid. Thus $h\le\ell$. Every positive point at least $L$ is a multiple of $h$ with its hull through $h$ filled. The first such point is
$$
y=h(\lfloor\ell/h\rfloor+1).
$$

If $h=1$, all positive points form an initial interval. Some negative $v'$ gives a primitive defect with $1$. For $h>1$ take a point $v'$ not divisible by $h$, which exists by the primitive defect. Its pair with $h$ is defective and therefore primitive.

### Negative second point

When $t<R$, charge the low primitive pair $\{h,v'\}$, or $\{x,v'\}$ in the all-multiples case. This costs at most $a\ell-\lfloor a/2\rfloor\lfloor\ell/2\rfloor$ rows.

When $t\ge R$, allow $a$ extra rows for $h=1$. In every other case $\{y,v'\}$ is defective, possibly imprimitive. Indeed for $h>1$ a filled hull produces a positive $g=\gcd(y,|v'|)$ coprime to $h$. Then $\{h,g\}$ is primitive defective since $1$ is absent. This is impossible by the rooted interval attaining $t$ if $g<L$, or by the first two charges if $g\ge L$. The all-multiples case already has the high defect. For $y\le t$ use the missing rooted cell $[v',y]$ as in step 1. Otherwise these rows have both a low defect and a high defect. Their number is bounded by $a\min(\ell,b-t)$, counting even imprimitive mixed pairs on the high side.

### Positive second point

Now $h\ge2$, $v'\le\ell$, and $t=\ell$ since otherwise the attaining rooted interval contains the low defect. If $v',y$ are both multiples of $q$, count the ordered private pair $(h,v')$ in
$$
D_1(t,q)=\#\{2\le h\le t,\ 1\le v'\le t:
 q\nmid h,\ q\mid h(\lfloor t/h\rfloor+1),\ q\mid v',\ \gcd(h,v')=1\}.
$$
Otherwise the pair of $v',y$ has a filled hull. Its gcd $g$ is a positive nonmultiple of $q$, coprime to $h$, so $g>h$ and $g\mid \lfloor t/h\rfloor+1$. The pair of $h,g$ is a primitive defect since $1$ is absent. Count this private pair in
$$
D_0(t)=\#\{2\le h<g:\ g\mid \lfloor t/h\rfloor+1,\ \gcd(h,g)=1\}.
$$
Write $D_*=D_0+D_1$.

## Bounding the local excess

**When $t<R$**, take the three blocks $[-a,-1],[1,t],[R+1,b]$ of total size $s=a+t+r$. Let $K_0$ count their primitive pairs. At most $(t-\ell)r$ pairs in $Q$ have both endpoints in these blocks, necessarily one in $[L,t]$ and one above $R$. Thus $Q-K_d\le(t-\ell)r-K_0$. Combining charges gives
$$
E_d\le s+1+t(s-t)-K_0+
[t=\ell]\left(D_*(t,q)-\lfloor a/2\rfloor\lfloor t/2\rfloor\right). \tag{3}
$$
In fact the quadratic terms before the parenthesis are $\ell r+a(t-\ell)+a\ell+(t-\ell)r=t(s-t)$. We discard the even-even saving when $t>\ell$.

**When $t\ge R$**, put $z=R-\ell$ and $w=b-t$. Then $Q\le zw$. The quadratic terms in $C+Q+a\min(\ell,w)+a$ are bounded by
$$
\ell r+a(z+r-w)+zw+a\min(\ell,w).
$$
For $w\le\ell$ this is at most $(\ell+a)(r+z)$. On $[\ell,r]$ if nonempty use affinity in $w$, with value $(\ell+z)(r+a)$ at $r$. The remaining terms are at most $N+r+1$. In either product the factors sum to $N$ and the second is at least $r$. Hence
$$
E_d\le\lfloor(N+1)^2/4\rfloor+N+1-K_d. \tag{4}
$$
For $N\ge100$ the sieve $K_d\ge0.27N^2+N/4$ in [STAR.md](STAR.md) suffices. For smaller $N$ subtract $\sum_{u\le N}\binom{\lfloor N/u\rfloor}2$ from $\binom N2$, with $u$ prime.

### A three-block sieve

For an integer $j$ the number of multiples in the three blocks is between $l_j=\lfloor t/j\rfloor+\lfloor a/j\rfloor+\lfloor r/j\rfloor$ and $u_j=\lfloor t/j\rfloor+\lfloor a/j\rfloor+\lceil r/j\rceil$. One may weaken these to $\lfloor s/j\rfloor-2$ and $\lceil s/j\rceil$. Set $\binom x2=0$ for $x<2$. Lower bound $K_0$ by
$$
\binom s2-\sum_{i\le s}\binom{u_i}2+
\sum_{i<j\le29}\max\left(0,\binom{l_{ij}}2-\sum_{j<f\le29}\binom{u_{ijf}}2\right),
$$
with all indices prime. A prime common to a pair is at most $s$, by magnitudes or by the difference in the last block. For each small prime pair $i<j$ add back a lower bound on pairs divisible by both with no larger common prime through 29. A ground pair with $b'$ common small primes can thus be added back at most $\max(0,b'-1)$ times, compensating only for overcount.

For $s\ge5000$ this gives
$$
K_0\ge0.302s^2-(4+\tfrac12\log s)s\ge0.300s^2.
$$
Indeed use $\binom{\lceil x\rceil}2\le(x^2+x)/2$ and $\binom{\lfloor x\rfloor-2}2\ge(x^2-7x)/2$. Bound $\sum_i i^{-2}$ by the sum through 1000 plus $1/1000$, and $\sum_{i\le s}1/i\le\log s$. The routine **tails** checks the resulting quadratic and linear constants.

### Bounding the positive labels

For $D_0$ any eligible $h$ has $h^2\le t$. Count the possible complementary divisors $(\lfloor t/h\rfloor+1)/g$. There are at most $(t/h+1)/(h+1)\le t/(h(h-1))$, so $D_0\le t$ by telescoping.

When $q\ge3$ and $t\ge450$, $D_1\le t^2/7$. For $q\ge7$ simply count possible second points. For $q=3,5$ the first point satisfies $h\le t/(q-1)$ and is a nonmultiple of $q$, giving at most $(t/q+1)t/q$ pairs. For $q=4$, either $h$ is odd with $h\le t/3$, or $h=2\bmod 4$. This gives at most $(t/6+t/4+2)t/4$ pairs.

For $q=2,\ t\ge800$, eligible odd $h$ lie in $(t/j,t/(j-1)]$ for $j=2,4,\ldots,16$ or in $(0,t/17]$. The nine lengths sum to less than $0.7217t$. In an interval of length $x$, count odd $h$ and even $v'$ excluding common divisors 3 and 5. This gives
$$
(x/2+1)t/2-(x/6-1)(t/6-1)-(x/10-1)(t/10-1)+(x/30+1)t/30.
$$
Summing yields $D_1(t,2)\le0.154t^2+8t$. For smaller $t$ one can also use this last estimate for all prime powers $q$ by the same arguments when $t\ge14$ (the displayed bounds for $q\ge3$ suffice there), and by $D_1\le t^2/4$ below 14. For $q=2$ the interval estimate itself works for $t\ge10$.

Consequently for $s\ge5000$ the right side of (3) is at most
$$s+1+(s+9)^2/(4\cdot0.846)-0.300s^2<0,$$
by completing the square. For $s<5000$ the routine **local** tests the two possibilities in (3). It counts $D_0$ exactly. It uses exact $D_1$ for $q=2$ below 800, and for $3\le q\le11$ below 450, allowing $t\lfloor t/13\rfloor$ for larger powers there. It first uses the weaker sieve and skips refinements only when they cannot raise the running maximum. For fixed $s,t$ the even-even deduction is nondecreasing in $a$.

The computed upper bounds from (3) are 131 for $q=2$ and 19 for $q>2$. The computed upper bound from (4) is 11. The table **loss** stores the largest nonnegative bound for sizes up to its index, separately for the two choices of $q$. Thus $E_d\le131$ uniformly, and for $N<5000$ the table at $N$ applies since $s\le N$.

## Summation over steps

For $n\ge5000$, expand the terms of $\mathcal A$ to get
$$
\mathcal A\le 0.41125n^2+n(\log n+3).
$$
Use $\sum_{d\ge1}d^{-2}\le\sum_{d=1}^{20}d^{-2}+2/41<1.645$ by telescoping the tail with $1/(d-1/2)-1/(d+1/2)$. If $k\le0.089n$, the right side of (1) divided by $n^2$ is at least $(1-0.089-3/5000)^2/2>0.41125+12/5000$, a contradiction. Thus $D\le11$.

Set $M=5000$. Both (2) and the upper bounds just proved cannot hold, because for each prime power $p\le11$,
$$
\sum_{d=p}^{11}\min\left(\frac{(1/d+2/M)^2}{4},
\frac{(1/d-0.089+3/M)^2}{2}\right)
+\frac{11\cdot131}{M^2}\le\frac{(1/p-3/M)^2}{2}.
$$
The sum bounds $G_1/n^2$ by counting either intervals through a common term or intervals of length at least $k$. The next term pays for all active aligned steps. The right side lower bounds the reserved binomial in (2) divided by $n^2$, and $v\le k<n$. The routine **tails** checks these inequalities using directed rounding in billionths.

### Finite orders

For $74\le n<5000$ the routine **finite** first rules out small $k$ by (1) and $\mathcal A$, including $k=2$. Take all remaining $k$ and prime powers $p\le D$. In (1) bound $Z$ by
$$
 k+\sum_{2d\le m,\ p\nmid d} J_d+\sum_{d\le D,\ p\mid d}U_d,
$$
since all pairs are rooted. For (2) take $v\le k$ and $\lfloor A/p\rfloor+\lfloor B/p\rfloor\ge\lfloor m/p\rfloor-1$. At each step $d\le D$ take the larger of the following two allowances, using zero if ineligible.

* If a prime power at least $p$ divides $d$, allow $U_d$ unaligned avoiders.
* If $p\nmid d$ and $dk\le m$, allow an aligned excess bounded by the table at $\lfloor m/d\rfloor$ and by $T(\lfloor m/d\rfloor-k+1)$, the count of intervals of length at least $k$ on the positive line.

These cases are exclusive by intersection. Other steps have nonpositive excess and no avoiders.

For surviving parameters **detail** tries the largest aligned step $P$ with $p\nmid P$, and $Pk\le B\le m$. Put $A=m-B$. A rooted pair endpoint is a positive multiple of $P$ lying in one residue modulo $p$ by the witness. Thus use
$$v\le\min(k,\lceil\lfloor B/P\rfloor/(p/\gcd(p,P))\rceil).$$
Use the actual binomial in (2). For $2d\le m$, disallow the unaligned choice when $d\mid P$. At $p\nmid d$ put $h=P/\gcd(P,d)$, $a=\lfloor A/d\rfloor$, $b=\lfloor B/d\rfloor$. Any aligned or rooted AP must reach at least $h$ on the positive side by meeting the step-$P$ avoider.

* For a rooted-only step this allows $(a+1)(b-h+1)-[h=1]$ APs of size at least three if $h\le b$, otherwise zero.
* For $d\le P$, $h\le b$, also try $1\le L\le b-k+1$. The least avoider right endpoint is at least $R_0=\max(h,L,k)$. The number of aligned avoiders is at most $I=L(b-R_0+1)-T(L+k-1-R_0)$ by deleting the intervals shorter than $k$. Count at most $I+(a+1)(b-\max(h,L)+1)-[h=L=1]$ APs, since rooted APs must also reach $L$. Bound the excess by the smaller of $I$ and the table at $a+b$.

Maximize the AP and excess allowances separately at each step, including the unaligned option. Steps with $2d>m$ contribute neither an AP of size at least three nor positive excess. These upper bounds rule out simultaneous strict inequalities (1) and (2) in all cases tested.

## Reproduction

Run in this directory with a C++20 compiler.

~~~sh
g++ -std=c++20 -O2 -Wall -Wextra mixed.cpp -o mixed
./mixed
~~~

The single-threaded check returned

~~~text
Local losses 131 19 rooted tail 11
Minimum tail slack in billionths 2625317
Global passed 11192365 refined 573 max D 16 minimum slack 0
~~~

The finite part checks numerical inequalities. It does not enumerate families or formalize this proof. The mixed result here leaves smaller orders outside its scope.
