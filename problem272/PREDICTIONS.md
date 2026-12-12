# Independent predictions before running any code

I am using distinct unordered pairs of different nonempty subsets of [n].
The only test on a pair is that its intersection be a nonempty arithmetic
progression (AP). Singletons and pairs count. A set is allowed to be a
non-AP. For example {1,2,4} can coexist with {2,3}.

## Graph counts

There are 2^n - 1 vertices. Let p(n,k) count k-term APs in [n].
Then p(n,1) = n. For k >= 2, put D = floor((n-1)/(k-1)).
Summing n - (k-1)d possible starts for each step d from 1 through D gives

    p(n,k) = D n - (k-1)D(D+1)/2.

For any fixed nonempty intersection S of size k, each of the other n-k
elements has three possible placements (left, right, or neither). Remove
the single equal pair and divide by two to forget ordering. Thus the
predicted number of undirected compatibility edges is

    E(n) = sum_k p(n,k) (3^(n-k) - 1)/2.

| n | vertices | edges | predicted maximum |
| -: | -: | -: | -: |
| 1 | 1 | 0 | 1 |
| 2 | 3 | 2 | 2 |
| 3 | 7 | 15 | 4 |
| 4 | 15 | 78 | 7 |
| 5 | 31 | 348 | 12 |
| 6 | 63 | 1418 | at least 16 |
| 13 | 8191 | 11707547 | at least 79 |

For n=13, the AP counts by increasing size should be
13,78,36,22,15,11,8,6,5,4,3,2,1. The lower bound 79 comes from taking
the singleton {1}, all pairs containing 1, and all triples containing
1. The same construction gives 16 at n=6. Distinct members intersect
in one or two points, so these lower bounds require no search.

## Small maxima by hand

At n=1,2,3 all nonempty intersections are APs. Complementary pairs
give an upper bound of 2^(n-1), attained by the sets containing 1.

At n=4 the four triples and three pairs through 1 achieve 7. A family
of size 8 would have to contain one of every complementary pair, hence
[4] itself. It would exclude the bad triples 124 and 134, forcing both
singletons 3 and 2, which are disjoint.

At n=5 the AP triples are 123,234,345,135. Two distinct four-sets
are compatible precisely when their omitted elements form one of the
pairs 45,15,12,24, a triangle-free graph. At most two four-sets can
occur. If [5] is included, all members must be APs, giving at most
1+4+4+2+1=12 members by increasing size. For the pairs, a pairwise
intersecting family is either contained in a star or a triangle.
The 12 APs containing 3 realize this bound.

If [5] and all singletons are absent, there are at most ten pairs
and triples combined by complementarity, so the bound is again 12.
With a singleton x and no [5], all other members contain x, giving
at most four pairs, six triples and two four-sets. If any four-set
occurs it contains three triples through x, at least one of which
is a non-AP (each four-set contains at most two AP triples), so
that triple is forbidden. This leaves at most 12 members.
