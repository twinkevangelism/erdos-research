# Two-point transversals with sparse repeated intersections

Let $F$ be an admissible family on $[n]$. A transversal $\{x,y\}$ is a pair meeting every member, whether or not it is itself a member. Put $m=n-2$, $U=[n]\setminus\{x,y\}$, and
$$
 H_x=\{A\setminus\{x\}:x\in A\in F,\ y\notin A\},
 \qquad H_y=\{A\setminus\{y\}:y\in A\in F,\ x\notin A\}.
$$
Write $B(n)=1+\binom n2+\lfloor(n-1)/4\rfloor$. A collection on $U$ is linear if any two different members meet in at most one point. Write $e(H)$ for the minimum number of deletions making $H$ linear.

**Theorem.** For $n\ge15$, put
$$
 D_n=\min\left(\left\lfloor n/2\right\rfloor-1,
 \left\lfloor(n-1)/2\right\rfloor+\left\lfloor(n-1)/4\right\rfloor-6\right).
$$
If $e(H_x),e(H_y)\le D_n$ then $|F|\le B(n)$. For $n\ge25$ one may take $D_n=\lfloor n/2\rfloor-1$. There is **no condition** on the members containing both $x,y$. There is no upper bound on the lengths of intersections between the two layers.

More generally, if $H_y$ has five members forming a linear family, put $s=\min(x-1,n-x)$ and
$$
 p_x=\lfloor(x-1)/2\rfloor+\lfloor(n-x)/2\rfloor+s,\qquad
 \delta_x=\lfloor(n-1)/4\rfloor-\lfloor s/2\rfloor .
$$
It suffices for $|F|\le B(n)$ that $|H_y|\le m+p_x+\delta_x-6$, independently of $H_x$. The symmetric criterion also holds.

## Rooted loss

It suffices to treat the nonstarred case by [the fixed-centre theorem](STAR.md). Both layers are then nonempty, no member is a singleton, and the layers are cross-intersecting on $U$. Let $H=H_y$ and $q=|\bigcap H|$. In the rooted argument at $x$ of STAR.md, the singleton cannot occur. There are also $m-q$ unavailable pairs through $x$, since the avoiders of $x$ have exactly $1+q$ common points, including $y$.

Call a pair $u,v$ in $U$ good if $x,u,v$ form an AP. Let $a$ count such pairs missed by at least one member of $H$. Their rooted triples cannot occur. These further losses are disjoint from all the primitive bad pairs and private defective pairs already used to account for the larger rooted members in STAR.md. Hence
$$
 |F|\le\binom n2+\lfloor s/2\rfloor-(m-q)-a+|H|.\tag{1}
$$
In particular the conclusion follows whenever $|H|\le m-q+1+a+\delta_x$.

If $H$ has five members forming a linear collection then $q\le1$. Its graph of transversal pairs on $U$ has no disjoint edges. Indeed each of the five members would have to contain a pair joining the two disjoint edges, with only four choices and no repeats by linearity. A graph with no two disjoint edges is contained in a star or a triangle. To see it, any edge missing the centre of two adjacent edges must join their leaves. Once these form a triangle no edge outside it can meet all three.

Among all $n-1$ noncentral points there are $p_x$ good pairs, from the two one-sided doubling rules and the opposite-equal-distance rule. Each point has degree at most three in this graph. Deleting $y$ therefore loses at most three good pairs. A star or triangle contains at most three good pairs, so $a\ge p_x-6$. Substituting in (1) proves the stated one-layer criterion. Also $p_x+\delta_x\ge\lfloor(n-1)/2\rfloor+\lfloor(n-1)/4\rfloor$ by parity.

## Choosing the layer

Take largest linear subfamilies $L_x,L_y$ of the two layers. The [cross-intersecting linear hypergraph lemma](LAYERS.md) gives $\min(|L_x|,|L_y|)\le m$ if neither has singleton edges. If one contains a singleton then every member of the other must contain its point. A linear collection through a fixed point has at most $m$ members since the remaining parts are disjoint with at most one empty part. Relabel so $|L_y|\le m$.

Now $|H_y|\le|L_y|+D_n$. For $|L_y|\ge5$ the one-layer criterion applies. When $2\le |L_y|\le4$, we have $q\le1$ and $|H_y|\le4+\lfloor n/2\rfloor-1\le m$, so (1) suffices. If $|H_y|=1$ the same inequality suffices directly since $q\le m$.

It remains that $|L_y|=1$ and $|H_y|\ge2$. The full avoiders of $x$ have a common intersection of size $1+q$. It is an AP, since it is the intersection of the nonempty AP traces on a fixed avoider, all containing $y$. If it contains two consecutive points then every pairwise intersection of these avoiders is an interval. Apply the [interval theorem](INTERVAL.md). Otherwise $1+q\le\lceil n/2\rceil$. Hence $|H_y|\le1+D_n\le\lfloor n/2\rfloor\le m-q+1$, completing the proof by (1).

Equivalently, one can check the deletion hypothesis by finding at most $D_n$ original members per layer that together touch every pair of members of that same layer meeting in at least three points. This is a sufficient criterion, not a bound for unrestricted transversal layers.
