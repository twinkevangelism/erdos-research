# Two anchors with witnesses of size at most eight

This extends [TWO100.md](TWO100.md) to eight. We use its definitions, ordered non-AP count, fixed-pair width estimate and proof of the rank inequality. No assumption about a previous numerical cutoff enters.

Suppose two distinct points together hit all members, and each point is avoided by a member of size at most eight. Orient the anchors as in TWO100. Let the least sizes of members hitting just the first or just the second be $2\le s\le t\le8$. This covers every $v=2$ group because the pair member hits all rows, and the empty intersection of small non-APs supplies the avoiders.

## Initial count

Let $C_k=\sum_{d=1}^{99}\max(0,\min(k,\lfloor99/d\rfloor+2-k))$. As in TWO100, every AP shorter than $s$ contains both anchors. An AP of length $s$ through $t-1$ contains the first and must hit a fixed witness of size $t$ avoiding the first. Thus with $f(j)=97j-\binom j2$ the initial bound is

$$
 U=98+f(s-1)+f(t-1)+
 \sum_{2\le k<t}\min\big(C_k,\binom k2(1+(t-1)\mathbf1_{k\ge s})\big)+
 \sum_{k\ge t}C_k .
$$

Suppose a counterexample has at least 4976 members. Use the unit intervals of length **at least $t$**. For their number $I$, the last sum allows $2550-\binom t2$ at step one. If the preceding count has saved $b$ units of non-AP capacity, then

$$
 2550-I \le L=U-b-4976+\binom t2.
$$

Start with $b=0$. Stop with a contradiction whenever $U-b\le4975$.

## Improve the saving from a bound on the deficit

At every step reached by the program $L\le309$, so the selected intervals exist. Let $c$ be a common point, $\delta=50-\min(c,101-c)$, and $M$ the actual missing cells among all $c(101-c)$ endpoint choices. Then $M\le L-\delta(\delta+1)$. Write $R=\lfloor\sqrt L\rfloor$. For each possible $\delta$ put $h=50-\delta-R$. The program checks $h\ge s-1$ and $h^2>L-\delta(\delta+1)$ before using a saving.

There is a selected interval in the radius-$R$ region about $c$ because $(R+1)^2>M$. Choose the anchor $a$ nearest to $c$. One of its two sides of the ordered count first uses a shortest witness avoiding $a$, which has at least $s$ sites. Choose any $s$ of them including one $z_0$ hitting that central interval. For each partner $z$, let $E_z$ be the number of sites outside the union of selected intervals containing $a,z$, assigning 100 if there are none. Each endpoint has at least $h$ choices when $z$ is in the central region. There is a covering interval, and at most $\lfloor M/h\rfloor$ losses on either side. Use

$$
 E=2\max_{\delta(\delta+1)\le L}
 \left\lfloor\frac{L-\delta(\delta+1)}{50-\delta-R}\right\rfloor .
$$

Thus $E_{z_0}\le E$. Sort the other $s-1$ sites by decreasing $E_z$. If the $k$th value is $e>E$, the extreme-site argument in TWO100 applies with $r=|a-c|\le R$. In particular the first and last $k$ possible sites stay clear of the missing central square of side $r$, since $h\ge s-1$. We obtain

$$
 L\ge \delta(\delta+1)+r^2+k\min(e,50-\delta-r)-3k^2/8.
$$

If the minimum is the second term, completing squares in $r,\delta$ gives $8L\ge400k-7k^2$. Therefore when $400k-7k^2>8L$, the $k$th value is at most
$\max(E,\lfloor(8L+3k^2)/(8k)\rfloor)$. Otherwise keep 100.

Sort these bounds and $E$ in increasing order as $e_0,\ldots,e_{s-1}$. Place the corresponding partners first in the entire avoiding witness. The $i$th allowance is $98-i$ before the width bound. Write $W(e)=e+\lfloor e/6\rfloor+\lfloor e/10\rfloor+\lfloor e/15\rfloor+6$ as in TWO100. Update $b$ to
$$
 \sum_{i=0}^{s-1}\max(0,98-i-W(e_i)).
$$
The new saving **replaces** the old one. Every update is valid under the same assumed counterexample.

For $s=t=8$ the initial count is 5257. The successive $(L,b_{\rm new})$ are $(309,69),(240,154),(155,281),(28,613)$. The estimate falls below 4976. The program [two8.py](two8.py) checks every one of the 28 choices of $s,t$. Its largest terminal value of 4972 is conditional on the counterexample assumption. The conclusion is $|\mathcal F|\le4975$.

The alternative [audit100.py](audit100.py) fixes the actual deficit, enumerates possible centers up to reflection and checks the rank inequality for every relevant distance. It needs no iterative update.
