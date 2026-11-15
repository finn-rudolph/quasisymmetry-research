# X27 working memory

Status: ACTIVE, 2026-11-15. Read protocol, SEARCH_INSTRUCTIONS, mission,
M18/M19 results and scripts, background, referee entries M16/M18/M19/X15/X24,
M21 strain and X15 tail results. No conclusion about stage 11 yet.

Scope: stellarator-invariant vacuum jets through stage 11, pressure through
stage 12, and the three conditional symmetry-line degeneracies. Writes only
X27; no network/install/direct git; Python only via `swarm/sw run X27`.
One heavy process at a time, memory <=4 GB. Root alone syncs.

Evidence inherited (refereed): M18 has a certified nonzero-low-strain,
rank-two invariant stage-10 jet at G=0. Its continuation failed stage 11
only along one sampled family: no global exclusion follows. M19 pressure
stage-11 family is predicted by a count, not established. X15 top-two-level
tails mean non-symmetry must be guarded in the LOW jet. X24 pressure defect
is normalized strain sym grad(u/a(p)), a'/a=(C'-D)/C, not raw strain.

Parallel helpers (all within X27): invariant_algebra studies exact vacuum
normal form / elimination; degenerate_geometry studies the three line
cases and topology; pressure_invariant studies pressure parity and exact
reductions. They must coordinate heavy runs; root is reviewing algebra and
will independently check decisive calculations.

Next: derive the invariant normal form and choose an elimination chart
without silently discarding components; exact computations at several
primes followed by Q where feasible. Investigate recentering along the
fixed line as a necessary prolongation constraint. Record limitations.
