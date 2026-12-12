# Definitions, prior work and scope · 12 December 2026

**Priority.** The proposed weighted inequality is already in public research
notes. The extensions in this branch are offered for checking. A search
miss does not establish priority, and separate private investigations
cannot be ruled out.

## Direct sources and discussion

* [Pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/864.lean),
  read in the checkout at commit `f606af160664c5a10952e9a957b100a1cd45bbeb`.
  File SHA-256 `daf645019ab16c5d48d2c699dac2583ad21755c010062ba4547c667149818c74`.
  `Erdos864.sumRepresentations` uses sorted pairs in the product including
  the diagonal. `HasAtMostOneRepeatedSum` equates any two totals with
  more than one such pair. The upper conjecture `Erdos864.erdos_864`
  quantifies over each positive real epsilon, then all sufficiently
  large natural $N$, then **every** eligible subset. The lower variant
  `Erdos864.erdos_864.variants.lower_bound` is existential in the set.
  Both inherited placeholders remain in the pinned dependency.
* [Bloom's problem page](https://www.erdosproblems.com/864) and
  [forum](https://www.erdosproblems.com/forum/thread/864) were read directly.
  The page showed two comments and zero proof claims. Desmond Weisenberg
  [on 11 August 2025](https://www.erdosproblems.com/forum/thread/864#post-75)
  obtained the $\sqrt2$ upper constant by splitting into two Sidon sets.
  Use the entire interval to the right of $s/2$, including elements
  above $s$ if any. Terence Tao
  [on 23 October 2025](https://www.erdosproblems.com/forum/thread/864#post-1398)
  linked [the finite investigation](https://github.com/teorth/erdosproblems/issues/143).
  [A389182](https://oeis.org/A389182) records small maxima.
* Erdős and Freud, [On sums of a Sidon-sequence](https://doi.org/10.1016/0022-314X(91)90083-N),
  J. Number Theory 38 (1991), 196–205. The publisher provided the
  abstract to the search service. Direct PDF attempts returned an unavailable
  page. We used the [page-specific account of 203–204](https://erdosproblems.ai/wiki/research/erdos_864/source_notes/erdos_freud_1991_sums_sidon_sequence)
  for those passages. We did not independently verify the full 1991 scan.
  Erdős, [Some of my forgotten problems in number theory](https://hrj.episciences.org/125/pdf),
  1992, section 2, pp. 39–40, was read directly. It singles out the
  one-exception question and contrasts the difference formulation.
  The broader quasi-Sidon property permits many different repeated sums.
* [Erdős Problem a Day report](https://www.erdosproblemaday.com/report/864)
  gives the reflection lemma, duplicate enumeration and a larger finite
  computation. The present finite control pass checks a different claim.
  It is not a record computation of the maximum.

The lower construction can be checked directly. For $m=\lfloor N/3\rfloor$
take a Sidon set $B\subset[1,m]$ with $|B|\sim\sqrt m$ (using the classical
ordinary Sidon asymptotic). The three kinds of sums in $B\cup(N-B)$ lie
in $[2,2m]$, $[N-m+1,N+m-1]$, $[2N-2m,2N-2]$, which are disjoint.
The middle sums are $N+b-b'$ with unique nonzero differences. Only $N$
can repeat. This explains the lower constant without assuming an upper
bound or invoking a placeholder.

## Closest prior results found

* Plasma's unrefereed [research index](https://erdosproblems.ai/wiki/research/erdos_864)
  and [established bounds](https://erdosproblems.ai/wiki/research/erdos_864/established_bounds),
  also [pinned on GitHub](https://github.com/plasma-ai/erdos/blob/bdb2d5d5baaee57fc2dfe588810e501d6063c745/wiki/research/erdos_864/established_bounds.md#L216-L250).
  Equations (4)–(5) there are the exact proposed bound and threshold.
  Equations (6)–(11) already retain mixed pairs, limit the span of a
  half-core, treat off-center sums and restrict residue concentration.
  The note also proves Fourier stability for ordinary Sidon sets.
  [Core completion](https://erdosproblems.ai/wiki/research/erdos_864/core_completion)
  identifies $D\cap3D$ in centered coordinates as one of three obstructions.
  We count that obstruction at individual scales and use it in a second
  quadratic inequality. See also [symmetric reformulations](https://erdosproblems.ai/wiki/research/erdos_864/symmetric_reformulations)
  for the ordinary Sidon arm with no three-against-one equality,
  and [obstructions](https://erdosproblems.ai/wiki/research/erdos_864/obstructions)
  for why much of the continuous information can be insufficient.
* Pikhurko, [Dense edge-magic graphs and thin additive bases](https://doi.org/10.1016/j.disc.2006.05.003),
  Theorem 3, concerns quasi-Sidon sets. Its constant for that larger
  class does not settle the present upper bound.
* Carter, O'Bryant and Tao, [On the diameter and distribution of Sidon sets](https://arxiv.org/abs/2610.36207),
  introduce the window and table framework. The October research note on
  864 also adapts a certificate from [Hou and Zhao](https://arxiv.org/abs/2607.01169v3).
  No numerical certificate from these works is assumed here.
* Cintioli, [On the Distribution of Dense Golomb Rulers](https://arxiv.org/pdf/2612.00687),
  December 2026, especially Theorem 1.6 and (7.6), gives the triangular
  renewal method and a diameter bound with linear term $8n/(9\gamma)$.
  Our [written proof](SECONDARY.md) uses a discrete version and estimates
  the projection error from increments over the whole line. Its proposed
  linear term is $16n/(9\gamma)$ at fixed $\gamma$. This compares displayed
  statements, without claiming the comparison is exhaustive.
  The [ordinary Sidon constant tracker](https://teorth.github.io/optimizationproblems/constants/5a.html)
  also lists a Lean proof by Nakamoto Umaru of the $2\sqrt2/3$ coefficient.
  That coefficient itself is prior work.

Searches covered the 1991 title and DOI, one repeated sum, one-exception
Sidon sets, symmetric and cyclic Sidon sets, the no-three-sum condition,
Golomb ruler diameter bounds and the recent renewal work. We found no
resolution of the full leading-constant problem in the sources consulted.

## Verification scope

The [formal audit](AUDIT.md) and [finite checks](COMPUTATION.md) use the
definitions above. The written extensions are open for independent review.
