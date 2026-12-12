# Erdős 864 · Weighted differences and stability

**The proposed inequality holds for every positive integer $h$.**
It appears as equation (4) in [Plasma's notes](https://erdosproblems.ai/wiki/research/erdos_864/established_bounds).
We found no general proof of the conjectured leading constant. No priority
claim is made for the extensions below.

Take $A\subseteq[1,N]$, allowing at most one total $s$ with multiple
unordered representations, doubles included. The core $R$ consists of
the endpoints of that total and is empty if all sums are unique. Put
$k=|A|$, $r=|R|$, $D=A\setminus R$, $d=|D|$ and $W=d+r/\sqrt2$.

## Results and dependencies

| Result | Scope and evidence |
|---|---|
| $W^2\le(N+h-1)(1+(k-r/2-1)/h)$ and $W\le\sqrt N+N^{1/4}+1/2$ | [Lean source](Reflection.lean). The [full project build and independent axiom audit](AUDIT.md) passed, as did a separate check on the two verbatim pinned definitions. |
| $(2/\sqrt3+o(1))\sqrt N$ upper bound on $k$ for $\limsup r/k\le0.4574178834\ldots$ | Exact threshold from the scalar estimate, with integer shift optimization, equality conditions and a concentration test in [the finite proof](DIFFERENCES.md). |
| Extended threshold $0.5997796355\ldots$ | [Written proof, (4)–(6)](DIFFERENCES.md). Sufficient extra hypotheses are $s=N+1+o(N)$ and $o(N)$ tuples $x,y,z,w\in D$, $x\le y$, $x+y+z=s+w$. A local version also suffices. |
| At most two transitions between core and outsiders, the asymptotic count of short relations and a deletion bound for reflection completion | [Written stability theorem](STABILITY.md) assuming $W/\sqrt N\to1$. |
| At least $(1/13662-o(1))\lceil N/2\rceil$ doubly represented nonzero difference residues in the positive arm | [Written high-symmetry result](SYMMETRY.md) assuming $k\sim\sqrt{2N}$. A separate secondary-scale hypothesis forces one class to dominate. |
| $k\le\sqrt{2(N-1)}+(2\sqrt2/3)[2(N-1)]^{1/4}+o(1)$ | [Written diameter argument](SECONDARY.md) for review. Its linear term and endpoint distribution need independent scrutiny. The leading constant remains $\sqrt2$. |
| No counterexample through $N=16$, $1\le h\le N$ | [Independent exact replay](COMPUTATION.md), 131,070 masks and 213,765 inequalities. No general deduction relies on the computation. |

### The remaining obstacle

At the conjectured lower construction almost every element is paired.
At $r=k$ the strengthened outsider moment loses its entire extra term,
and central reflection offers no improvement from displacement alone.
The high-symmetry obstruction restricts a construction at the larger
$\sqrt2$ ceiling. It leaves open dense noncyclic Sidon arms avoiding
$X+Y+Z=W$ and the mixed regimes with many outsider relations. A useful
next step is to quantify the cost of the doubled residues in terms of
the arm's size, away from saturation. Equation (9) of the stability
argument also shows why uniform sparsity of the outsider relations
cannot simply be assumed in the proof.

## Reproduction

The [Lean audit](AUDIT.md) covers the 20 declarations added for this
problem. The [finite replay](COMPUTATION.md) checks the computations.
The conditional extension, stability and diameter results are written
arguments. See the [research plan](PLAN.md) and [prior work](SOURCES.md).
