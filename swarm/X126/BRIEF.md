# Lean proof lane X126: the curves, part one (R20, K2b)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (frozen; register `lean/STATEMENTS.md`, sources and reviews there; proofs in `QS/Proofs/` are `sorry`):
- `QS.TCurveOfLeaves`: `CurvePoleCells → CurveNoPoleI → CurveNoPoleII → CurveNoPoleIII → TCurve`, from
  `swarm/X75/result.md`, second paragraph, in chart form. A composition of frozen leaves (`TCoreOfParts`, X110, is
  the model).
- `QS.TConstCurvOfLeaves`: `ConstCurvAlgebraic → ConstCurvNoPole → TConstCurv`, from `swarm/X73/constant_curvature.md`.
- `QS.ConstCurvAlgebraic`: [90f798f4], first leaf (`swarm/X73/constant_curvature.md`, "Algebraicity follows at level
  four"), chart form at δ ≠ 0, four rows.
- `QS.ConstCurvNoPole`: [90f798f4], second leaf ("The pole is impossible").
Not yours: `CurvePoleCells`, `CurveNoPoleI`-`III` (they rest on X118's stored certificates, not merged yet; a later
lane).

**The natural-language proof:** `swarm/X73/constant_curvature.md` and its review `swarm/X73/REVIEW.md`;
`swarm/X75/result.md`; the reviews named in the register rows. You may use every frozen statement through its
`X.proof` (the four curve leaves through theirs in the composition), and every merged lemma: X109's place lemma,
X111's `QS/Lib/`, X122's `QS/Lib/LaurentBoundary.lean` (Laurent lower bounds and Euler jets), the checkers with their
proved soundness theorems `Cert*Sound`.

**Order:** the two compositions first, then `ConstCurvAlgebraic`, then `ConstCurvNoPole`.

**Decisions already taken:**
- Never edit a frozen file. If a statement is false as frozen, report it (`URGENT:`); prove the rest. A step you cannot
  close becomes a named `sorry` lemma with its exact statement and source, for a proof referee; one that needs a
  stored certificate of M152, M155, M160/M165 or M164 is such a lemma (X118 brings them in Lean).
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not hold for
  any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X121 (the surfaces' five lemmas), X123 (the hierarchy's two lemmas),
  X124 (the regular leaves' twelve lemmas), X125 (the threefolds' lemmas). The orchestrator's short checks share your
  cores. None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 16-19, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X126` (branch X126), time limit 4 h
from the start your log gives.
