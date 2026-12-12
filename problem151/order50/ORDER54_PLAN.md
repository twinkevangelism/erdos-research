# Order 54 proof checks

For [issue 7](https://github.com/twinkevangelism/erdos-research/issues/7)
the primary target is the remaining order-54 case of the
[pinned statement](../PLAN.md). The [proof](ORDER54.md) is a written
argument. Its controls are independent of the archived census.

* Recheck the supplied lower construction on its first 54 vertices.
  Test triangle-freeness by common neighbors and independence by
  including or excluding a vertex of maximum remaining degree. Compare
  on induced orders 1–12 with direct enumeration of subsets.
* Recompute the budget bounds for all four labelled deficits in 0–2,
  including every multiset of pair and triple traces of excess 7 or 8.
  Only distinct signatures, coverage requirements, residual orders
  and support sizes are necessary here. Apply the six-pair conclusion
  separately for excess 6. Use integer arithmetic throughout.
* At a zero, check the insertion count for zero through two missed
  anchors and groups of one to three eligible anchors, including the
  truncation to three insertions. Check the local link exceptions by
  direct enumeration of three ports and at most one active singleton.
  Larger active counts at cost at most 12 are arithmetically impossible.
  Verify the final ten-vertex deletion using all subsets, including
  the maximality test. The line graph before deletion has five stars
  and ten maximal triangles.

Single process, deterministic, no seed. Allow 60 seconds for the checks,
starting with the small link and inclusion controls. Fail on any mismatch.
These calculations do not prove the Ramsey inputs, the mixed-cost lemma
or that arbitrary graphs reduce to the tested cases.
