# X22 working memory

Status: active; protocol and all mission proof references read. No candidate
and no new rigidity conclusion yet. Only X22 files may be written; Python
uses `swarm/sw run X22`; root alone syncs. No network or installs.

## Round 1

The accepted X19/X20 quadratic obstructions do not settle higher contact.
X19's curvature calculation quotients by the union of all mixed images,
which is too large for a continuation in a fixed log or P2 direction.
Next computation will retain the actual allowed correction space
`im J + H(e,TN) + H(t,ker J)` for a fixed exceptional mode e and its
missing symmetric tangent t. Test the next forcing against this space,
then against the added pure quadratic column. Exact Q arithmetic first.

Delegated independent analytic work (same X22 restrictions):
- pressure_families: missing pressure-family dimension / scalar high
  pressure compatibility, writes pressure_reduction.md.
- vacuum_profiles: log/P2 mode-preserving profile families and possible
  dilation reduction, writes vacuum_profile*.md.

All old lanes are read-only. X21 is independently auditing old proofs.

## Round 1 result: actual vacuum continuation space

Exact Q, log/pitch at L11: ranks J951, J+H(e,TN)970,
actual correction space J+H(e,TN)+H(t,kerJ)972, plus pure Q(e,e)973,
plus continuation curvature R974. This is NEW: the second incidence
curvature is independent even after adding the pure nonlinear column.
All saved X19 linear solves were reverified exactly. File
`constrained_curvature.py`, `runs/constrained_pitch_L11.{json,txt}`.
The computation finished in 12 seconds. P2 analogue now running.

Interpretation currently limited to a second-order incidence obstruction.
The geometry subagent is checking a second blow-up/division theorem;
do not infer full arbitrary-contact rigidity yet. The old union of all
three mixed images did absorb R, so it was too large for this test.

## Known limits to preserve

Finite jets are not fields. A finite modular rank gives a rational LOWER
bound, not an upper bound without an independent argument. A second-order
mode obstruction is not arbitrary-contact rigidity. Any new claimed
lemma will include its full hypotheses and proof in theorem.md.
