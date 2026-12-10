# Lean proof lane X122: cell (ii) for germs (R20, after M176-a)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** the frozen `QS.GermCellII` (`QS/Statements/GermCellII.lean`, light, `swarm/X98/REVIEW.md`); its
proof `QS/Proofs/GermCellII.lean` is `sorry`. `NoTransversalTX.proof` (X111) applies it, on the way to `NoSurface`.

**The natural-language proof:** X116's written proof, `swarm/X116/result.md`, with its certificates and checker
(`swarm/X116/certificate_{Z,C,D}.json`, `check.py`, `affine.py`, generator `make_certificate.py`, `field_faces.py`),
ACCEPTED (exact, as frozen) by its research referee: `swarm/X116/REVIEW.md`. Its §8 says what a Lean proof needs:
the hypotheses used (the derivation clause, ord t > 0, δ ≠ 0, `IsAlgClosed`, characteristic zero; not J, V ≠ 0,
h_F ≠ 0), the general lemmas (θ = −2D/ℓ, the Euler jets through θ³, products at lower bounds and the face version),
the residuals S, F, G as polynomials in the θ-jets derived from the frozen tables (not copied: REVIEW on
`field_faces.py` l. 134; the referee's polynomial route `swarm/X116/review/indep_rows.py`, with
`QS/Lib/PolynomialDerivationEval.lean`), and the cover as generated data (groups, three sign trees, 866 comparisons,
19 leaves). You may use every frozen statement through its `X.proof`, and every merged lemma.

**Decisions already taken:**
- Never edit a frozen file. If the statement is false as frozen, report it (`URGENT:`). A step you cannot close
  becomes a named `sorry` lemma with its exact statement and source, for a proof referee.
- The form of the cover is yours: one lemma per leaf, generated, is fine. A generic fan checker (X114's kind-12
  design, `swarm/X114/result.md`, "Fan") is not required; build one only if it is the simpler route, and say so.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256s; lint it for the hash pitfall. A checked identity must not hold for any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X118 (the stored certificates), X120 (kinds 9 and 13 soundness), X121
  (the surfaces' five lemmas), and the proof referees of X112 and X117. None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 4-7, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X122` (branch X122), time limit 4 h
from the start your log gives.
