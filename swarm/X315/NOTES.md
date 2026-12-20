STATUS 04:39 | now: measure the shared polynomial printer | since last: nine late modules gone from 20 by source imports, bench requested at 35e1c2e | next: production term trials and cached Lake check
X315, base 9efd254 on the dedicated worktree branch. Read the brief, both
Lean guides, rules/COMMON.md and rules/lean/PROOF_LANE.md. No GAP. Preserve
all frozen files. ORCH submits cluster requests from this worktree.
Use the workstation clock (deadline 09:31 unless paused). Use one thread
under the shared pressure-slot-audit.lock for small Lean jobs.

The [bench request](cluster/README.md) compares both modules on the verified
cache. No local heavy build. [pilot.py](pilot.py) uses the real Jet fields,
a minimal profile type and Mathlib imports. The 89-term prefix was three
left branches into Jet.vW40. Explicit powers first, then explicit coefficients,
improved the counter. Both are proposed for the generator. An abandoned trial
annotating every numerator and denominator separately by regex also touched
an index of higher. Emit typed coefficients directly from the polynomial.

Next inspect the import graph to separate Q,C,M,N and Correct from proof-only
raw rows. Keep all proofs, move the late imports to 13-only callers, recheck
20 and 13 via the private cached cluster build and axiom checks. Compare whole
module/family results against the originals. Carry AGENTS.md to any handoff.

The split goes further than M273 review step 1 because only the two
TransverseLargeTiltRows files outside the derivations use Qd or diff_Q, and
both are 13-only. Leave Q,C,M,N together in InvEquations. Keep Correct,
Correct.fixed and Correct.fixed_r in InvConditions. Only 13's four callers
privately import InvCorrect. The full import graph is checked by
`swarm/sw run X315 swarm/X315/audit.py`. It reproduces 3991 modules for 44
and 1224 for 20 at base. New sizes 3993 and 1217. Changed closure includes
QS.Tests.OneCircleWitness. No 21,23,25 edits.
The original generator --check took 36.57 s and the import split --out 36.18 s.
Register writes via `swarm/sw run X315 swarm/X315/register.py`.
At the first status sw sync and sw ask hit a read-only .git/worktrees/X315.
Sandbox approval for sync failed. The REQ and scripts were committed using
approved git access. Stage and commit explicitly before status sync.
