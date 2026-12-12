# Erdős #1206(ii) · Sources and scope

Checked 12 December 2026. **Both questions remain open in the sources checked.**
A single finite search cannot decide either asymptotic question. All external
results below are cited as literature or comparison data. The local proof and
search records specify which claims were independently checked.

## What the sources ask

Paul Erdős, [*A survey of problems in combinatorial number theory*](https://combinatorica.hu/~p_erdos/1980-03.pdf#page=21),
*Annals of Discrete Mathematics* **6** (1980), 89–115, §7, p. 109,
[DOI](https://doi.org/10.1016/S0167-5060(08)70697-6). The finite question there
also considers worst cases over arbitrary sets of roots. The infinite question
asks about a sequence with linear growth and unique sums of two cubes.
For increasing positive integer roots, $a_k=O(k)$ is equivalent to positive
lower density. Indeed $a_k\le Ck$ eventually puts at least $\lfloor m/C\rfloor$
roots up to each sufficiently large $m$. Conversely a lower bound $cm$ for
that count implies $k\ge ca_k$ at every sufficiently large $a_k$.

T. F. Bloom, [Erdős Problem #1206](https://www.erdosproblems.com/1206), last
edited 8 April 2026. On the check date the page showed two comments, zero proof
claims and nobody listed as currently working on the problem. These are counts
on that site only. The [discussion](https://www.erdosproblems.com/forum/discuss/1206)
contains two distinct leads.

- [Woett, 18 April 2026](https://www.erdosproblems.com/forum/thread/1206#post-5578)
  points out that the arbitrary-root comparison already fails for cubes at
  size four. The roots $1,9,10,12$ collide at 1729, whereas $1,2,3,4$ work.
  Neither numbered question asks for that comparison.
- [Kevin Barreto, 23 June 2026](https://www.erdosproblems.com/forum/thread/1206#post-7169)
  points to the finite lower bound stated by Tait, discussed below.

## Exact formal target

The [repository pin](../lake-manifest.json) is Formal Conjectures
`f606af160664c5a10952e9a957b100a1cd45bbeb`. The two
[upstream declarations](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/1206.lean#L36-L54)
are open placeholders. Neither supplies a proof.

- `Erdos1206.erdos_1206.parts.i` asks for a real constant $c>0$ such that
  every sufficiently large $N$ admits a Sidon subset of the first $N$
  positive cubes of size at least $cN$. The choice can depend on $N$.
- `Erdos1206.erdos_1206.parts.ii` asks for
  `∃ A : Set ℕ, A.Infinite ∧ 0 < A.lowerDensity ∧ IsSidon ((fun a : ℕ => a ^ 3) '' A)`.
  Density is measured on the roots. A positive liminf suffices even if
  the ordinary density fails to exist.

[Set.partialDensity and Set.lowerDensity](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjecturesForMathlib/Data/Set/Density.lean#L42-L67)
use $[0,b)$ and denominator $b$ on $\mathbb N$, taking a real liminf at infinity.
For $b\ge1$, switching to $[1,b]$ changes the count by at most one. Deleting
zero preserves infinitude and the Sidon property. Conversely a positive
eventual lower bound for prefix densities forces infinitude.
[IsSidon](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjecturesForMathlib/Combinatorics/Basic.lean#L68-L69)
permits only equality up to swapping summands. Cubing is injective on the
naturals, so one must check each root pair $x\le y$, including $x=y$.

## How to compare finite results

Call a set of positive roots admissible when its cubes are Sidon, and write
$a(n)$ for the largest admissible size in $[1,n]$. For $1\le M\le N$ the
quantity studied here satisfies

$$
D(M,N)=\max_{A\subseteq[1,N]\ \mathrm{admissible}}
\min_{M\le m\le N}\frac{|A\cap[1,m]|}{m}
\ \le\ \min_{M\le m\le N}\frac{a(m)}m.
$$

Restriction of any one witness proves the inequality. The right side
permits a different optimizer at each $m$. Equality holds for $M=N$.
For (ii) one needs **fixed** $M$ and $d>0$ with $D(M,N)\ge d$ for arbitrarily
large $N$. The finite witnesses need not be nested in advance. Their valid
prefixes form a finitely branching tree of unbounded height, so an infinite
branch retains every required inequality. A positive upper density alone
controls only a subsequence of endpoints.

- Leandre Jack, [OEIS A401479](https://oeis.org/A401479), 26 October 2026,
  [table](https://oeis.org/A401479/b401479.txt) and
  [methods and certificates](https://github.com/leandrejack-afk/erdos-computations/blob/main/e1206/README.md).
  The table reports $a(1),\ldots,a(300)$, ending in $244$. Requiring $n^3$
  to be present changes this maximum by one at $80,108,156,238$ through 300.
  Both variants optimize one endpoint. [A062292](https://oeis.org/A062292)
  instead records a greedy sequence.
- [Erdős Problem a Day, working report](https://www.erdosproblemaday.com/report/1206),
  dated 29 July and updated 12 August 2026, reports separate maxima through
  $191$, with $a(191)=159$, using a collision hypergraph. Its §6 and the
  [E1206 section of *Sidon constants and polynomial images*](https://erdosproblems.ai/wiki/research/sidon_extension_interfaces/constants_and_polynomial_images)
  already identify the need to control compatible prefixes and cross-block
  collisions. These are research notes, not peer-reviewed proofs.

## Analytic inputs and distinctions

- D. R. Heath-Brown, [*The density of rational points on cubic surfaces*](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf),
  *Acta Arithmetica* **79** (1997), 17–30, [DOI](https://doi.org/10.4064/aa-79-1-17-30).
  Equation (1) and Theorem 1, pp. 17–18, bound nontrivial ordered cube
  collisions on $[1,N]$ by $O_\varepsilon(N^{4/3+\varepsilon})$. Insert
  $(x,y,-z,-w)$ and use Euclidean radius $2N$. The Fermat form is nonsingular
  and has the three rational coplanar lines displayed on p. 18. The excluded
  points pair opposite coordinates, exactly the trivial equalities here.
  The theorem counts all integer vectors, including nonprimitive ones.
  The corollary on p. 19 instead counts the *values* with multiple
  representations. [Theorems 2 and 3, pp. 20–21](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf#page=4)
  give the uniform ternary quadratic form bounds for primitive triples in a
  box and at fixed first coordinate, respectively. The latter also requires
  a nonsingular binary restriction at first coordinate zero.
- Michael Tait, [*Connections between graph theory, additive combinatorics,
  and finite incidence geometry*](https://escholarship.org/uc/item/65v3m58c),
  UC San Diego dissertation (2016), [Theorem 5.1.3, p. 61](https://mathweb.ucsd.edu/~mtait/thesis.pdf#page=73),
  states $a(N)\gg N^{8/9}$. The preceding attribution to Hooley of an
  asymptotic with main term $cN^{4/3}$ for collisions was not verified.
  Heath-Brown, pp. 18–19, describes earlier estimates and proves an upper
  bound with an $\varepsilon$ loss. Do not infer the asymptotic or remove the
  loss from that source. The thesis statement itself is finite. The
  [simultaneous argument](THEORY.md) uses Heath-Brown's two conic bounds
  directly. Its [refinement](SHARPENING.md) obtains $N^{8/9}/(\log N)^C$
  roots through every sufficiently large $N$ in a single infinite set.
- P. Erdős's random middle-third argument for sum-free subsets appears in
  the introduction of S. Eberhard, B. Green and F. Manners,
  [*Sets of integers with no large sum-free subset*](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n2-p05-p.pdf#page=1),
  *Annals of Mathematics* **180** (2014), 621–652. This is a precedent
  for the circle-interval filter. The scales and small frequencies in
  [the present argument](THEORY.md) account for sums involving earlier roots.
- H. Darmon and L. Merel, [*Winding quotients and some variants of Fermat's
  Last Theorem*](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2),
  *J. Reine Angew. Math.* **490** (1997), 81–100, Main Theorem, part 1.
  At exponent three, dividing by the common gcd rules out nonconstant
  positive solutions of $x^3+y^3=2z^3$. Direct pair enumeration can keep
  the diagonal and avoid relying on this theorem.
- M. R. Gabdullin and S. V. Konyagin, [*Trigonometric polynomials with
  frequencies in the set of cubes*](https://arxiv.org/abs/2311.14937),
  *Mathematical Notes* **115** (2024), 336–340, and M. Z. Garaev,
  F. M. Garayev and S. V. Konyagin, [*On Sidon sets with squares, cubes
  and quartics in short intervals*](https://doi.org/10.1007/s10476-026-00184-y)
  (9 September 2026), [Theorems 3–5](https://arxiv.org/pdf/2602.08807#page=3),
  study whole blocks of consecutive roots. Length of order $N^{1/2}$ is
  available at every starting point $N$, and $N^{4/7-\varepsilon}$ at
  infinitely many starts. A collision somewhere in every sufficiently long
  whole block leaves open what can be selected from that block.
- A. Dubickas and A. Novikas, [*No cubic integer polynomial generates a
  Sidon sequence*](https://doi.org/10.1002/mana.202000334),
  *Math. Nachr.* **294** (2021), 1859–1865. Applied to $(qn+r)^3$ for
  $q\ge1$, this supplies a fixed four-root collision in any chosen residue
  class $r\bmod q$. If its largest root is $H$, dilating by
  $t\equiv1\pmod q$, $1\le t\le X/H$, gives collisions in that same class.
  Each omitted root hits at most four such dilates. Thus every admissible
  set omits at least $X/(4qH)-O(1)$ roots in the class through $X$. This
  excludes a full progression even after deleting a density-zero subset.
- S. Z. Kiss and C. Sándor, [*Generalized Sidon sets of perfect powers*](https://doi.org/10.1007/s11139-022-00622-z)
  (2022), Corollary 1, allows bounded multiplicity for distinct-term pairs.
  E. Croot, J. Mao, C. Pohoata, A. Sheffer and C. H. Yip,
  [*A combinatorial large sieve for Sidon sets, distances, and norm forms*](https://arxiv.org/abs/2606.17487v2)
  (24 June 2026), treat $B_3[g]$ for cubes. These hypotheses differ from
  uniqueness of unordered pairs of cubes.

## Precedents for multiplicative restrictions

Every positive integer dilation of a cube collision is a collision. Keeping
only selected primitive patterns and their dilations relaxes admissibility.
Thus a density upper bound for that larger family also bounds (ii), whereas
a construction avoiding only those patterns need not have Sidon cubes.

- F. Chung, P. Erdős and R. Graham, [*On sparse sets hitting linear forms*](https://cseweb.ucsd.edu/~fan/research/papers/linear.pdf),
  *Number Theory for the Millennium* I (2002), 257–272, study finite hitting
  sets for dilates of a prescribed pattern. N. Veselinov,
  [*Extremal densities for forbidden configurations in S-smooth numbers*](https://arxiv.org/abs/2604.15515)
  (16 April 2026), gives related finite extremal formulas for prime patterns.
- T. Khovanova and S. Konyagin, [*Sequences of integers with missing
  quotients and dense points without neighbors*](https://doi.org/10.1016/j.disc.2012.01.029),
  *Discrete Mathematics* **312** (2012), 1776–1787,
  [Theorem 4 and §2, especially Lemmas 15 and 17](https://arxiv.org/pdf/1104.0441#page=9),
  optimize reciprocal weights over integers supported on finitely many
  primes. For forbidden ratios (two-element patterns) they relate maximum
  lower and logarithmic densities to an attained ordinary density.
- N. McNew, [*On sets of integers which contain no three terms in geometric
  progression*](https://www.nathanmcnew.com/GPFsets.pdf), *Math. Comp.*
  **84** (2015), 2893–2910 ([DOI](https://doi.org/10.1090/mcom/2979)),
  Theorems 4.2 and 6.1, compares finite and upper-density optimization with
  logarithmic-density estimates for restricted ratios. The distinction
  between choosing separate optimizers and maintaining one set across
  scales already occurs in this literature.

The search covered the tracker and its comments, OEIS and the linked
computation, the pinned definitions, indexed papers and public research
notes on Sidon cubes, prefix density, and forbidden multiplicative patterns.
I found no table optimizing this simultaneous $D(M,N)$, no earlier
all-prefix bound of exponent $8/9$ for one infinite set of roots, and
no resolution of (ii) in those sources. This limited search establishes
no priority claim.
