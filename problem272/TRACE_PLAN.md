# Order 16 follow-up plan

Continue the unrestricted problem in [PROFILE_REFINEMENT.md](PROFILE_REFINEMENT.md).
Finish the ten-term interval test by checking zero-based start 3 separately.
Then try to exclude size 126 and finally 125 using the trace result in
[KERNEL16.md](KERNEL16.md).

For target $m$ use the same sixteen-bit set masks as before. Enumerate
subsets of exactly $m-121$ of the fourteen seven-term APs, in increasing
mask order up to reflection. Allow other covered progressions. Demand
an owner, both exact six-term trims and for intervals the alternating
four-term trace for each selected AP. Every family of the target size
supplies at least one such selection. Keep the existing clique and
omission bounds. For difficult cases test stronger bounds or return
to the exact covered profile with the additional trace conditions.

Start with a 10 to 15 minute exploratory CPU budget per target. Record
completed selections individually and separate any unfinished cases.
Check the selection counts independently and test candidate and trace
logic on the 124-member example where applicable. These are external
calculations. Keep the mathematical scope separate from Lean proofs.

## Outcome

The first subprofile pilot was stopped with many overlapping cases.
The [completed approach](TRACE_SEARCH.md) uses exact profiles with
minimality, a four-trace rank estimate and explicit subdivisions for
expensive profiles. The size-125 exclusion suffices for the unrestricted
answer at order 16.
