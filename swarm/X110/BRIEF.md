# Lean proof lane X110: the K5 composition, `QS.TCoreOfParts` and `QS.TCore` (R20)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:**
- `QS.TCoreOfParts`, `QS/Statements/TCoreOfParts.lean`, frozen 10 Dec, light (`swarm/X105/REVIEW.md`); its proof
  file `QS/Proofs/TCoreOfParts.lean` is `sorry` now.
- `QS.TCore`, `QS/Statements/TCore.lean`, frozen; its proof file `QS/Proofs/TCore.lean` is `sorry` now. Prove it as
  `TCoreOfParts.proof` applied to the five parts' `.proof` terms.

**The natural-language proof:** `swarm/X105/result.md`, "Proof sketch against the frozen statements" (six steps);
`swarm/X105/REVIEW.md` (verdict and the note on `TConstCurv`); `rounds/R19/RESULTS.md` §2 item 1;
`swarm/X95/REVIEW.md` (K5); `swarm/X98/REVIEW.md` §3; `statements/N_proof_nodes.md` §5, (P5). The frozen statements
it uses: `TConstCurv`, `ThreefoldDimension`, `ThreefoldDominance`, `NineRowsGenericFibre`, `NoSurface`, and the
definitions they and `TCore` use (`QS/Defs/`). You may use every frozen statement through its `X.proof`, proved or
still `sorry`; `TCoreOfParts.proof` itself uses only its hypotheses.

**Decisions already taken:**
- The fifth hypothesis `TConstCurv` stays (the user's freeze, 10 Dec); `ConstCurvAlgebraic` is not to replace it.
- Never edit a frozen file. If `TCoreOfParts` is false as frozen, report it (`URGENT:`) with the reason; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden.
- General lemmas (for example on `trdegMod` as a cardinal bounded by 3) go to new files under `QS/Lib/`, public,
  with names that say what they are.
- Running beside you, each in its own worktree: X103 (track H), X106 (stored certificates as Lean data), X109 (the
  place lemma). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 0-3, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X110` (branch X110), time limit 2 h
from the start your log gives. Memory is not a design constraint (`lean/README.md`): if a check needs more, say so
in your status line (`STATUS HH:MM | MEMORY: <which check, how much> | ...`).
