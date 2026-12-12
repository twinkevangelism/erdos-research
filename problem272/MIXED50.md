# The mixed case from 50 through 73

The theorem of [MIXED.md](MIXED.md) also holds for $50\le n\le73$, using the supplementary integer check [mixed50.cpp](mixed50.cpp). Taken together the two notes prove $|\mathcal F|\le1+\binom n2$ **for $n\ge50$ whenever all non-AP members pass through one point**, under the nonstarred and pairwise AP intersection hypotheses there. The all-aligned and all-unaligned cases use the previous results linked in that note.

Use the notation of MIXED throughout. We retain the bounds before the three-block sieve and combine the two necessary inequalities with several weights.

## Counting the local charges directly

In **active** fix $a,b,q$ and compute an upper bound on $E_d$ for any active aligned step with those parameters. Loop over $1\le L<b$, $\max(L,2)\le R\le b$, $\ell=L-1\le t\le b$. These ranges use only the minimum length two. Count all primitive pairs to obtain $K_d$ and form a prefix sum of the primitive bad pairs $x<y$ with $y>0$.

* Count $Q$ by the two disjoint tests $\max(L,t+1)\le y\le R$ and $L\le x\le R,\ y>\max(R,t)$.
* Let $S$ count primitive bad pairs with $x<0$ and $1\le y\le\ell$. The negative-second-point charge in MIXED always uses one of these low pairs, unless already paid by a missing rooted cell. For $t<R$ allow $S$ rows. For $t\ge R$ use $\min(S,a(b-t)+a)$ by also counting high pairs and the $h=1$ exceptions.
* For $t=\ell$ add the positive labels $D_0,D_1$ from MIXED. The routine **positive** retains $q\nmid h$ and $h(\lfloor\ell/h\rfloor+1)\le b$ throughout. For $D_0$ it also keeps $q\nmid g$, which was proved for this case.

Start with $C$ in MIXED, subtracting $[L=1,\ t\ge1]$ for the rooted pair cell $[0,1]$. It cannot be the missing cell of a charge. Add the above allowances, then subtract $K_d$. Also bound $E_d$ by $L(b-R+1)-[L=R]$, the number of possible aligned avoiders after removing a singleton. This second bound permits skipping a core when it cannot increase the running maximum. Finally use $E_d\le T(b-k+1)$ for the actual minimum length $k$.

## Joint finite comparison

Enumerate $n=50,\ldots,73$ and $k\ge2$ with $2(k-1)\le m$. The latter condition follows from the required unaligned avoider. The bound $\mathcal A$ and (1) discard small $k$. For each remaining $k$, enumerate the prime power $p\le D$, the largest aligned step $P$ with $Pk\le m$ and $p\nmid P$, and $Pk\le B\le m$. Use the bound $v_*$ on rooted pairs from **detail** in MIXED.

At each step $d$, the choices are either a nonzero residue or the zero residue, allowing an empty step. For the former the two counts in (1) and (2) each receive at most $U_d$ if eligible. Eligibility requires some prime power at least $p$ dividing $d$, and $d\nmid P$. Otherwise take $U_d=0$ here. For the zero residue the AP bound $R_d$ is exactly the maximum used in **detail**. Use the new nonnegative local bound $F_d$ above if aligned avoiders are possible, zero otherwise. For $p\mid d$, both zero-residue allowances vanish. At a nonzero residue where $p\nmid d$, the assigned rooted non-APs still contribute at most their primitive budget, so their local excess is nonpositive.

After removing the rooted pair allowance, write the two right sides of (1) and (2) as
$$
X=n+\binom{m-k}2-v_*,\qquad
Y=n+\binom{\lfloor A/p\rfloor+\lfloor B/p\rfloor}2-v_*.
$$
Both counts would have to exceed those thresholds by at least one. Therefore for nonnegative integers $f,g$ not both zero we would have
$$
\sum_{d=1}^m\max\{(f+g)U_d,\ fR_d+gF_d\}
\ge fX+gY+f+g.
$$
This takes the larger weighted total at each step. The checker uses each count separately, then the ratios $f:g$ equal to $2:1,4:1,8:1,16:1,1:1,1:2,1:4,1:8$. In every case at least one test rules out simultaneous strict inequalities. In the code, integer division of the difference from $fX+gY$ by $f+g$ gives a positive integer only if the displayed necessary inequality holds.

## Reproduction

~~~sh
g++ -std=c++20 -O2 -Wall -Wextra mixed50.cpp -o mixed50
./mixed50
~~~

The single-threaded run returned

~~~text
Passed 450372 weighted 9 local 25821 cells 417947541
~~~

Thus nine of the 450,372 parameter tuples needed the weighted comparison. The run computed 25,821 distinct local bounds. The check is of numerical inequalities and uses no search over actual families.
