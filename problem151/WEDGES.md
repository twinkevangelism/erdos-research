# Occupied-slot wedges with shared traces

## Plan

After closing the unique 13-zero profile, start with the other
12 profiles and the open edge counts in the shared-residual
certificate. The most rigid families are the order-16 zero
profiles with an order-22 residual, and the order-14 profiles
with several saturated anchors. The same wedge restrictions
can be tested in every family. Use the complete six-slot
support at each saturated anchor, including slots with more
than one anchor in their traces.

For each profile and edge count, project to the existing
zero-vertex row model. At each saturated anchor enumerate
0 through 6 sole users and all possible numbers of double
users. First use the number of wedges forced on the owner
graph to bound the possible pair of aggregate counts.
Then test the strengthened weighted inequalities in the
existing arithmetic proof framework. Use all prior controls,
process one thread, cap the exploratory pass at 90 seconds,
and preserve any exact proof separately from open relaxations.

The pure one-deficit profile at zero order 14 reaches one
equality case at 21 internal edges. Scan the minimum
order-19 and order-20 catalogue cuts separately and then
join on isomorphism of their common zero graph. Enumerate
all five- and six-slot subsets, respectively, with exact
internal and crossing edge counts. The test has fewer than
one million cuts and a 30-second single-thread cap. Use
all catalogue records and independently check the order,
size, clique and independence conditions. If counts leave
any joint options, apply the per-vertex degree budgets.

For the pure profile at zero order 16 the degree budget
forces a minimum order-21 residual at each remaining edge
count. Check every five-slot cut in the four published
minimum graphs. This uses the same checker and time cap as
the order-20 equality case.

## Wedges in full supports

Fix a saturated anchor i, let B_i be its six exterior
neighbors, and write z = |Z|. If u slots are occupied and
w zeros use exactly two slots, at most u(6−u) double users
can use one occupied slot and at most 2 choose(6−u,2) can
use no occupied slot. The remaining double users choose
distinct globally lone edges of the owner graph F. Let m
count those chosen edges. The triangle-free graph F has
m ≤ floor(u²/4).

The [wedge argument](EIGHTEEN.md#the-wedge-inequality)
extends to this setting without change to its free-set
construction. Two double users assigned edges sharing an
owner must supply a crossing between one of the users and
the opposite owner. Their four-vertex test set lies in Z,
so it misses every other anchor. After deleting the three
slots of the wedge, the rest of N(i) is still free and
anticomplete to the four zeros. Each crossing witnesses at
most one wedge because a globally lone edge cannot belong
to a triangle in the owner graph. A slot with multiple
anchor neighbors does not change this argument.

Let W(u,m) be the minimum sum of choose(d,2) over u
nonnegative integer degrees summing to 2m. It is computed
by balancing the degrees, since moving one unit from a
degree at least two larger than another decreases the sum.
The zero edges inside the owner set, across the owner cut,
and within the nonowners are disjoint. The nonowners need
at least max(0,z−u−6) edges, since one deletion per edge
leaves an independent set. Therefore every saturated
anchor satisfies

    e(Z) ≥ m + W(u,m) + max(0,z−u−6).

The replay bounds w by maximizing m over this inequality
and the triangle-free edge cap, and adding the capacity
for the other two types of pairs. It also uses
x_i ≥ 3z − 2u − w. These are individual statements for
full supports. The row projection continues to count shared
slots once in the total capacity and at each anchor where
they occur in its support.

For example, with z = 14 and x_i = 22 there are six owners
and eight double users, requiring eight owner edges and
fourteen wedges. Together with at least two edges on the
nonowners this forces e(Z) ≥ 24. The analogous equality
with z = 15 and x_i = 24 forces e(Z) ≥ 30. At z = 16
and x_i = 26, the ten required owner edges already violate
the triangle-free bound on six owners.

## Family exclusions and pure degree budgets

The 12 profiles after the 13-zero exclusion had 66 edge
counts open in the shared row projection. CLP generated
integer-checkable weighted obstructions for 24, including
all eight edge counts of the pure (5,5,6,6) profile. That
profile also has a direct proof on its previous range
21–28. Each saturated support needs at least 25 attachments
by the wedge bound. Each degree-eight singleton fibre
needs at least 43−e using the order-20 lower bound and its
one allowed internal edge. The resulting demand 136−2e
exceeds the zero budget 135−2e.

For pure profiles the fixed anchor sizes also permit an
exact budget calculation without LP. At each edge count
give every unsaturated anchor its density-based minimum
number of attachments. The remaining capacity bounds the
attachments to the saturated anchors, whose attachment
counts are sorted. Each saturated fibre has one of the
eight previously verified local shapes. A fibre with at
least 0,1,2,3,4,5 edges needs at least 0,2,3,3,4,5
nonisolated slots, respectively. A lower bound on owners
for its attachment count follows from the wedge pair
bounds. Subtract the maximum possible vacancies to get
a lower bound on nonisolated owned slots. With a deficit
budget D, the insertion argument permits at most
D + floor(D/3) nonisolated owned slots overall. A vertex
with deficit 0, 1 or 2 contributes at most its deficit,
and one with deficit ≥ 3 contributes at most four.
This calculation excludes the pure (4,6,6,6) profile.

The pure (5,6,6,6) profile retains only e(Z) = 21 and
saturated attachment counts (23,23,23). The unsaturated
fibre needs at least 15 attachments and the total forces
exactly 15, so all zeros are saturated. Each saturated
fibre has at least five owners by its attachment count.
Every owner is isolated within that fibre, so the whole
fibre is independent. Its order-20 residual has 44 edges.
The unsaturated fibre needs one internal edge and its
order-19 residual has 37 edges.

For the order-20 equality, strengthen the previous
K₄ analysis. All cases with a K₄ already exceed 44 in the
[order-20 count](PROFILES.md#dense-residuals-and-the-counting-certificate)
except the one-doubleton case and the one-deficit case.
In the one-doubleton case the two unaffected saturated
singleton fibres supply at least two crossing edges
additional to the counted zero and anchor edges. In the
one-deficit case a vertex in the deficient singleton
fibre must see the support of each saturated anchor,
separately for each of those three targets. These three
crossings were not counted. For both observations use
sole-attachment injectivity at a saturated target. Thus
a 44-edge residual is K₄-free, and the triangle-edge
density bound at order 20 forces triangle-freeness.
The analogous conclusion at order 19 was used previously.

The minimum order-19 catalogue has 2,188 five-slot cuts
with one internal edge and 15 crossing edges. The minimum
order-20 catalogue has 11 six-slot cuts with independent
slots, 23 crossing edges, positive support and distinct
sole owners. No zero graph from one list is isomorphic
to a zero graph from the other. The two residuals cannot
coexist, excluding the pure (5,6,6,6) profile.

Finally the pure (5,5,5,6) profile has z = 16 and open
edge counts 33 and 34. The saturated support needs at
least 27 attachments by the lone-edge cap at 26. At
e = 33 the total capacity is 78. Each degree-eight
anchor needs at least 17 attachments, so all three
have exactly 17 and one internal edge. At e = 34 the
capacity is 76 and each degree-eight anchor needs at
least 16 attachments. At least two have exactly 16
and one internal edge. These degree-eight residuals
have order 21 and exactly 51 edges. The prior order-21
clique exclusion and the triangle-edge density bound
force triangle-freeness. The minimum order-21 catalogue
has no five-slot cut with one internal edge and either
16 or 17 crossing edges, closing the last pure profile.

## Evidence and handoff

The new scope is **84 of 92 marked-K₄ profiles excluded**.
The eight open profiles all have shared traces. Their
remaining edge counts are recorded in the new certificate,
where a null weight and nonempty or null pure budget
identifies an open relaxation before the final catalogue checks.
These are necessary screens, with no counterexample search
or new full-graph solver runs.

```sh
timeout 90s python3 problem151/profile_wedges.py > .scratch/profile-wedges.jsonl
timeout 30s python3 problem151/profile_wedges.py --replay problem151/profile_wedge_certificates.jsonl
timeout 30s python3 problem151/pure_catalogues.py
```

Python 3.13.5 and CLP 1.17.10 were used on one thread.
The weighted checks need neither CLP nor Z3 during replay.
The order-20 and order-21 graph6 records are from the
House of Graphs. Their completeness uses the published
counts of 15 and 4 in Table VI and the checker verifies
that many valid, nonisomorphic records. The other
catalogue is the previously verified order-19 transcription.
The structural proofs and finite calculations are external
to Lean. [Radziszowski and Kreher, Table VI](https://www.cs.rit.edu/~spr/PUBL/paper14.pdf#page=12) · [House of Graphs minimum Ramsey catalogue](https://houseofgraphs.org/meta-directory/minimal-ramsey)

The highest priority is the shared-trace profile
`[4,4,1,6,0,0,0,6,0,0,0,0,0,0]` at 28–29 zero edges.
It has two exclusive order-22 supports and a single shared
slot in the two degree-eight supports. Try coupling the
minimum catalogue orientations and the available deficit
at those two exclusive supports. The single-doubleton
order-14 profile has the widest remaining edge window.
Its high counts already failed the new wedge rows.
