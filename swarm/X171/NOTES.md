STATUS 23:41 | now: English for 41–44 | since last: read contract and reviews | next: definitions and both witnesses

Worktree X171, initial revision 20b5c1ec09e4a7228c4f5c6c9edab006f7764401.
Pressure project only. Read BRIEF and rules/lean/STATEMENT_LANE. Use
`SW_MEM_GB=2 swarm/sw lean-pressure X171 check.sh` (cached Mathlib present).
No inbox at start. X162 REVIEW accepts separate primitive lines. X164 removes
global pressure variation. Plan one common filling, one circle with its
rotation, and a force-free implication for any multiplier.

Port audit before writing Lean, at the initial revision

* `lean/QS/Defs/Space.lean` provides E3, cross, partialDeriv, curl and divergence.
  Direct imports are Mathlib.Analysis.Calculus.FDeriv.Basic,
  Mathlib.Analysis.InnerProductSpace.PiL2 and Mathlib.LinearAlgebra.CrossProduct.
  Keep the definitions and update comments. Indices count from zero. The last
  module's explicit formula gives the standard orientation.
* `lean/QS/Defs/Curves.lean` provides IsClosedCurve. Use just that predicate,
  adding a magnetic orbit separately and omitting tangentLine, normalPlane
  and the unneeded Orthogonal import. The remaining imports are Space above,
  Mathlib.Algebra.Ring.Periodic, Mathlib.Analysis.Calculus.ContDiff.Defs and
  Mathlib.Analysis.Calculus.Deriv.Basic.

These are all project dependencies recursively. All imports are public, with
no private or meta dependencies in either local file. Neither uses a project
theorem. Check them again in the pressure build.
