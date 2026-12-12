# What near equality forces

This is a written theorem under a saturation hypothesis. Notation follows
[the finite bounds](DIFFERENCES.md). It does not assert the existence of
mixed examples near saturation. It applies to hypothetical near-extremizers
for the weighted estimate, including any sequence with $k\sim\sqrt{2N}$.

**Main conclusion.** If $W/\sqrt N\to1$, the weighted points become
uniformly distributed. Apart from $o(\sqrt N)$ points, the core occupies
one interval or two equally long end intervals, and the outsiders occupy
the complement. On subsequences where the core fraction has a positive
limit, the single interval is centered at the limiting reflection center
in units of $N$. The two-end alternative requires $s/N\to1$.
There is also a short-scale count of the four-term relations in (4),
proved below without a subsequence.

## Finite form of the interval conclusion

Assume $k\ge2$ and let $I=[1,L]$ with $L=N+h-1$.
For the shifted counts $c,u$ on $R,D$ put

$$
 f=\frac{\sqrt L}{\sqrt2 h}c,\quad g=\frac{\sqrt L}{h}u,\quad w=f+g,\quad
 \mu=W/\sqrt L,\quad \tau=1+(Q-1)/h-\mu^2,\quad q=\tau/\mu^2 .
$$

Write $\langle v\rangle=L^{-1}\sum_{x\in\mathbb Z}v(x)$ with zero
extension, $v_t(x)=v(x+t)$ and $\lambda=\sqrt2-1$.
The set $E=\{x:f(x)\ge\mu/2\}$ is invariant under
$\iota x=s+h-1-x$ when the exceptional sum exists.
If $R$ is empty use the empty profile. Put $l=\max(1,\lceil625qL\rceil)$.
There is $E_*\subseteq I$ with

$$
 |E\mathbin{\triangle}E_*|\le96l,\qquad
 \max\{\langle|f-\mu1_{E_*}|\rangle,\langle|g-\mu1_{I\setminus E_*}|\rangle\}
 \le\sqrt\tau+4\tau/\mu+96\mu l/L . \tag{7}
$$

The set $E_*$ is empty, an interval invariant under $\iota$, or two equal
end intervals with $|s-N-1|\le24l$. In the last case the whole of $I$
is allowed as a degenerate case.

### 1. Translation bound

Charging all mixed pairs at full weight gives, for integer $t$,

$$
 \langle ww_t+\lambda(fg_t+gf_t)\rangle
 \le 1+(Q-1)(h-|t|)_+/h^2 .
$$

This averages the signed difference cap over the $h^2$ ordered shift
pairs. The zero distance occurs $(h-|t|)_+$ times. In particular
$B=(w-\mu1_I)^2+2\lambda fg$ satisfies $\langle B\rangle\le\tau$.
The amount assigned to the wrong side of $E$ is
$m=|f-w1_E|=|g-w1_{I\setminus E}|$. Pointwise
$\mu m\le4B$ and $m^2\le2B$. Indeed on $E$ use $B\ge\lambda\mu g$,
adding $(g-\mu/2)^2$ to this lower bound for $g\ge\mu/2$.
On $I\setminus E$, minimizing over $g$ gives
$B\ge2\lambda\mu f-f^2\ge(2\lambda-1/2)\mu f$.

For $0\le t\le L$ let $y=t/L$ and
$D_t=L^{-1}\sum_{x=1}^{L-t}|1_E(x)-1_E(x+t)|$.
Expanding around $\mu$ on the overlap gives

$$
 \langle ww_t\rangle\ge\mu^2(1-y)-2\mu\sqrt{y\tau}-\tau.
$$

The linear errors have zero sum on all of $I$ and are bounded by Cauchy
on the omitted strips. On the mismatches the corresponding lower bound
is $\mu^2D_t-2\mu\sqrt{D_t\tau}-\tau$.
There $fg_t+gf_t\ge ww_t-mw_t-wm_t$, while
$\langle mw_t\rangle,\langle wm_t\rangle\le(4+\sqrt2)\tau$ by the
pointwise estimates and Cauchy. Since $Q\ge1$ this gives
$\lambda D_t\le y+2\sqrt q(\sqrt y+\lambda\sqrt{D_t})+7q$.
Use $2\sqrt{qx}\le x/25+25q$ twice to obtain

$$
 D_t\le(21/8)t/L+107q. \tag{8}
$$

### 2. At most two changes

If $l>L$, the empty set works. Otherwise on $[1,L-l+1]$ let
$b(x)=l^{-1}\sum_{j=0}^{l-1}1_E(x+j)$.
Its total variation is $LD_l/l\le21/8+107/625<14/5$.
For a uniform threshold $z\in(0,1)$ the expected number of jumps in
$1_{\{b>z\}}$ equals this variation. The chance of at most two jumps
is at least $1/15$. Expected disagreements with $E$ are bounded by
$L\sum_{j<l}D_j/l\le3l/2$.
Some threshold with at most two jumps therefore has at most $45l/2$
disagreements. Extend by its final value to $I$, obtaining a set $F$
within $\delta=24l$ sites of $E$.

If $F$ is an interval use $F\cap\iota F$, at cost at most $2\delta$.
Otherwise $F$ consists of two end intervals of lengths $a,b'$.
Write $\Delta=|s-N-1|$. If $\Delta>\delta$ then $E$ misses a strip of
$\Delta$ sites at one end. That end component of $F$ has length at most
$\delta$, so drop it and apply the interval argument.
If $\Delta\le\delta$, the ordinary reversal $\iota_0 x=L+1-x$ satisfies
$|F\triangle\iota_0 F|\le2\delta+4\Delta$, by translating two intervals.
This symmetric difference has size $2\min(|a-b'|,L-a-b')$.
Equalizing the shorter and longer components or filling the central gap
costs at most $3\delta$. This proves the first assertion of (7).
The second follows from $\langle m\rangle\le4\tau/\mu$ and
$\langle|w-\mu1_I|\rangle\le\sqrt\tau$.

### 3. Returning to the marks

Use $h=\lceil N^{3/4}\rceil$ and
$\epsilon=|1-W^2/N|+N^{-1/4}\to0$. Then $\mu=1+O(\epsilon)$,
$\tau=O(\epsilon)$, $l=O(\epsilon N)$.
Any bounded number of intervals of total length $O(\epsilon N)$
contains $O(\epsilon\sqrt N)$ weighted marks, since every mark contributes
all $h$ shifts in the enlarged union and
$\langle w1_U\rangle\le\mu|U|/L+\sqrt{\tau |U|/L}$ there.
The same inequality bounds smoothed mass on $E\triangle E_*$.
Using the wrong-side estimate and removing $h$-neighborhoods of the
boundedly many boundaries now gives
$|R\setminus E_*|+|D\cap E_*|=O(\epsilon\sqrt N)$.
The original weighted mass on any interval in $[1,N]$ differs from
its length divided by $\sqrt N$ by $O(\sqrt{N\epsilon})$, by the same
boundary estimate and Cauchy for $w-\mu1_I$.
Together these facts give the stated distinct distributions for $R,D$,
with densities $\sqrt2$ and one respectively after rescaling positions
by $N$ and counting mass in units of $\sqrt N$.

## Short four-term relations

Assume $s$ exists and $W/\sqrt N\to1$. For **any** integer sequence
$h/\sqrt N\to\infty$, $h/N\to0$, we have

$$
 \frac{2P_h}{h}
 =\frac{d}{\sqrt N}-\frac{|s-N-1|}{N}+o(1). \tag{9}
$$

The same right side equals the number of tuples from (4) with
$|x+y-s|\le h$, divided by $h$. In particular, if the center is
asymptotically central and $d/\sqrt N$ stays positive, the sparsity
hypothesis in (6) fails at every such scale.

**Proof.** Write $Y=c/\sqrt2+u$, $m_0=hW/L$,
$K=h(h-1+Q)$ and $V_0=K-h^2W^2/L=o(h^2)$.
Using $M_0$ from [the finite proof](DIFFERENCES.md),
$\|Y-m_01_I\|_2^2+(2-\sqrt2)\sum cu\le V_0$.
Hence $0\le K-M_0\le V_0$ and $\sum cu=o(h^2)$.
With the same $J,T,\Delta$ as there,

$$
 \sum u\,Tu
 =\sum u\,TY-\sum cu/\sqrt2
 =m_0\sum_J u+o(h^2)
 =m_0(hd-m_0\Delta)+o(h^2).
$$

For the errors use $\|u\|_2=O(h)$, Cauchy, and $u=Y$ off $J$ in $I$.
The second moment (5) gives
$2hP_h\ge\sum u\,Tu-2(K-M_0)-2\sum cu$.
In the reverse direction each unordered outsider sum occurs at most once
and each matching nonzero difference has at most one outsider realization.
Thus $2hP_h\le\sum u\,Tu+hd$, the last term allowing for all diagonals.
This proves (9). Finally $G(h)=hP_h=\sum(h-|x+y-s|)_+$ is convex.
Its right derivative counts the tuples through $h$ inclusively.
Bound that derivative by secants to $\lfloor(1-\eta)h\rfloor$ and
$\lceil(1+\eta)h\rceil$ for fixed $0<\eta<1$, use (9) at all three
scales, then let $\eta\downarrow0$.

## How many outsiders must be removed?

Under the same saturation hypothesis $W/\sqrt N\to1$ and with $s$ present,
let $B\subseteq D$ be any retained subset. Set $q=d/\sqrt N$,
$\delta=\Delta/N$ and $p=q-\delta$. By (9), $p\ge-o(1)$. Write
$P_h(B)$ for the triangular count in (4) restricted to tuples entirely in $B$.

* If $P_h(B)=o(h)$ at **one** scale $\sqrt N=o(h)$, $h=o(N)$,
  then $d-|B|\ge(1-\sqrt{2/3})p\sqrt N-o(\sqrt N)$.
* If $B\cup(s-B)$ itself has at most one repeated sum, then
  $d-|B|\ge(1-1/\sqrt2)p\sqrt N-o(\sqrt N)$. This applies even if
  all the original core is discarded before completing the reflection.

Thus for an asymptotically central sum and $d\asymp\sqrt N$, reflection
completion requires losing at least $29.28\%$ of the outsiders in the limit.
The assertions concern hypothetical near equality for the weighted bound.
They impose no deletion requirement on arbitrary admissible sets.

**Proof.** Retain the notation $c,u,Y,m_0,T,I,J$ of (9).
Let $b$ count shifted marks of $B$ and $O=I\setminus J$. Then $0\le b\le u$.
In the first case put $\lambda=1/2$ and $\pi=P_h(B)/h$.
In the second put $\lambda=1$ and $\pi=0$. We have

$$
 \frac1{h^2}\sum_t(c^2/2+b^2+\lambda b\,Tb)\le1+\pi+o(1).
 \tag{10}
$$

For the first case apply (5) to $R\cup B$ and omit its nonnegative mixed
term. For the second, count both $B+B-s$ and its negative, with each
unordered pair once per sign. The triangular weight of these two lists
covers $\sum b\,Tb$, including diagonals. Neither list meets $R-R$ by
the original sum condition. In the completed set, translate signed values
back to sums by adding $s$. The two lists and the nonzero part of $B-B$
then correspond to pairs within $B$, within $s-B$, and across them.
These are disjoint kinds of pairs since $B\cap(s-B)=\varnothing$.
If $|B|\ge2$, the completed set already repeats $s$, so the three lists
cannot overlap away from zero. For $|B|\le1$ this is immediate. The zero
difference contributes at most $hQ=o(h^2)$, proving (10).

We spell out the projection to include the case $p\to0$. On $J$ put
$v=(b+Tb)/2$, and write $a=\sum_J b/(h\sqrt N)$,
$e=\sum_O b/(h\sqrt N)$. The proof of (9) gives
$\|Y-m_01_I\|_2=o(h)$, $\sum cu=o(h^2)$ and $m_0\sim h/\sqrt N$.
Pairing $Y$ with $c/\sqrt2$ and with $u$ on each part gives

$$
 \frac{\sum c^2}{2h^2}=1-q+o(1),\qquad
 \frac{\sum_J u^2}{h^2}=p+o(1),\qquad
 \frac{\sum_O u^2}{h^2}=\delta+o(1),\qquad e\le\delta+o(1).
$$

Indeed $Y=u$ on $O$, with $|O|=\Delta$. Since $Tc=c$, we have
$\sum_J vc=\sum_J bc=o(h^2)$ and $\|v\|_2=O(h)$. Thus
$\sum_J vu/h^2=a+o(1)$ and $\sum_O bu/h^2=e+o(1)$.
On $J$ the quadratic form for $b$ in (10) dominates
$(1+\lambda)\sum_J v^2$ by orthogonality. Compare $\sqrt{1+\lambda}\,v$
with $u$ on $J$, and $b$ with $u$ on $O$, by expanding squared errors.
This yields $2\sqrt{1+\lambda}\,a+2e\le2q+\pi+o(1)$. Consequently

$$
 \frac{|B|}{\sqrt N}=a+e\le
 \delta+\frac{p+\pi/2}{\sqrt{1+\lambda}}+o(1).
$$

This proves both claims and gives a quantitative bound when $\pi$ is positive.
