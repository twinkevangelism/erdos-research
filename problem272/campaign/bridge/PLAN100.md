# Erdős 272 · order 100

Private continuation on research/272-dec13-bridge at 36bce00.
Target 4975 from above, for the case where nonprogressions of size at most
eight have empty intersection. Cover (m,v) for 3 <= m <= 8 and 2 <= v <= m
in increasing m, with special treatment of v=2. Keep the earlier archive
and solver unchanged. The baseline closes (3,2) and (3,3). The other 25
pairs failed the baseline relaxation and remain tests, not counterexamples.

First try short AP counts and two-point transversals, then bound combined
AP and non-AP charges per pair under missing intervals. Also test
cross-intersection and incidence restrictions on the larger sizes. Use
integer upper bounds over the complete ranges in the accompanying notes.
The step budget uses a common point on one residue line for each step.
The non-AP budget uses pair-degree.md and BRIDGE.md. Check any relaxation
or discretization against exact small cases or an independent derivation.
Report the exact successful domain, with unresolved relaxations distinct.
One thread per run, at most two CPU processes, ten minutes per exploratory
run, standard library checker wherever possible. No public changes.
See Graph.lean for the upstream distinct-intersection formulation,
SOURCES.md for the pinned reference and BRIDGE.md for methodology.
