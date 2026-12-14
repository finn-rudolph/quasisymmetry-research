STATUS 23:55 | now: complete | since last: clean check passed on 24 files and 127 declarations | next: blind review, then Opus proofs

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

English at `1185b97`, formal statements, stub proofs and register at `6fcb4ab`,
composition test at `bddc5ed`. The first project check passed before adding
the test. The test also builds separately. The wrapper's effective cgroup
cap changed from 2048 MB to 4096 MB during the first axiom scan. I did not
change the cap. Continue to use SW_MEM_GB=2 and a single Lean thread.

The force-free example in the English for 43 is an additional strong test.
`check_fields.py` checked the elementary identities in all three field designs
using the main checkout's swarm/sw run X171 and an absolute script path here.
This worktree has no .venv. Output in fields.txt. No mathematical proofs claimed.

The sandbox mounts this worktree's git index read-only. The initial
`swarm/sw sync X171` failed to stage NOTES.md, and escalation for the helper
was unavailable. The approved Git commands work for named commits to X171.
After those commits use `swarm/sw sync X171` for verification with a scratch
copy of the clean index. Read the inbox again at each update. None so far.

Final report in result.md. Final project check at 0457f4e passed with
all seven proof obligations left as requested. See check.txt. The
assembled statement needs only 41–43 on one filling. No inbox on the
final read. No running commands or outstanding requests.
