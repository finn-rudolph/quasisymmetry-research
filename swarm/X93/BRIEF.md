# Lean statement lane X93: checkers for the closing steps of M152's certificates (kinds 5 and 6)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Context.** The proof of (N) rests on many exact certificates. M169 built their Lean format and a checker for three
kinds of step, now frozen: a polynomial is `QS.Cert.CPoly` (`lean/QS/Defs/CertPoly.lean`: integer coefficients,
packed exponent codes, `eval` into any commutative ring), with the checkers `checkSum` (Σ qᵢXᵢ = 0), `checkDeriv`,
`checkTable` (`lean/QS/Defs/CertCheck.lean`, `CertTable.lean`) and their soundness statements
(`QS/Statements/CertSumSound.lean`, `CertDerivSound.lean`, `CertTableSound.lean`; English `lean/statements/CertSound.md`;
design `swarm/M169/design.md`, result `swarm/M169/result.md`). The certificates of the curve and surface parts of the
core (M152, M155, M164) close their branches with further kinds of step: S5's inventory
`rounds/R19/formalization_plan/certificates.md`, kinds 5 (substitution steps) and 6 (unit ideals and case splits with
nonzero hypotheses). Their Python checker and format: `swarm/M152/FORMAT.md` (Steps; What the checker does not
check; Negative controls), `swarm/M152/check.py`, the certificates `swarm/M152/cert/*.json`; M155's extension
`swarm/M155/` (format M155/1). This lane writes the Lean checkers for these steps and their soundness statements.
**It does not prove them:** a statement and its proof come from different lanes (`rules/ORCH.md`); a proof lane
will prove your frozen statements next.

**Statements** (names are proposals; you may change them and say why):
- **Definitions** (new files only, e.g. `QS/Defs/CertBranch.lean`): a branch certificate in M169's `CPoly` format,
  with its equations (assumed zero), its nonzero hypotheses (each with an inverse symbol, entering closings as
  f·i_f − 1), and its steps, as a tree through splits; a Boolean checker for the kernel, in the style of
  `CertCheck.lean` (structural or `List.rec` recursion, plain `Nat`/`Int`, no typeclass-heavy code in the kernel
  path, every range condition checked inside, as M169 does for carries). At least these steps of
  `swarm/M152/FORMAT.md`: `lincomb`, `unit` and `identity` (closings with stored cofactors, over equations and
  hypothesis generators), `divide` (by a unit monomial, or by powers of nonzero hypotheses, exactness checked),
  `reduce` (h divides f − r, with a stored quotient), `split` (`zero_nonzero`, and `factors` with the product
  checked), `keep`; also `pivot`, `define` and `normalize` if they fit cleanly. Out of scope: `resultant`, `gcd`
  (kind 7), `expect` and weighted leading forms (kind 11), Laurent and congruence charts (kind 10).
- **`QS.CertBranchSound`** (or one statement per step family if cleaner), `QS/Statements/…`: `check c = true`
  implies the meaning of the certificate: for every field K of characteristic 0 (or a wider class, if the steps allow
  it; say which and why) and every assignment of the variables in K, the equations cannot all vanish while the
  hypotheses are all nonzero (a `unit` closing), or the stored conclusion vanishes (an `identity` closing); a split
  closes when every branch closes. Conclusions in terms of `QS.Cert.eval`, never of the checker; no hypothesis on
  ranges or sizes (those are the checker's job).
- **Witnesses**, proved by `decide +kernel`: the checker accepts a real certificate (the smallest certificate, or a
  real closing branch of one, from `swarm/M152/cert/`, `swarm/M155/` or `swarm/M164/cert/` that uses only these
  steps; its data from a generator in `lean/gen/` that reads the JSON and records the source sha256), and rejects
  controls: one stored datum changed (multiplier, quotient, cofactor: M152's `controls.py` does the same in Python),
  an inexact division, a non-exhaustive split, a closing that uses a hypothesis absent from the branch.
- **English text first:** `lean/statements/CertBranchSound.md`: the objects (a branch, its steps, what it means), the
  statements, the witnesses; written as a careful paper on a verified checker would state them, committed before
  the Lean. Rows `draft X93` in `lean/STATEMENTS.md`.

**Decisions already taken:**
- M169's files are frozen: import them, never edit them. Reuse `CPoly`, `eval`, `addP`, `mulP`, `checkSum`'s
  machinery where it fits.
- Kernel reduction only: no `native_decide`, `decide +native` or `Lean.ofReduceBool` (`lean/README.md`, Forbidden).
- Review: light (Opus), then freeze, then a separate proof lane.
- **Do not prove the soundness statements, not even outside `QS/`.** Witnesses (`decide +kernel`) and small lemmas
  that the statements make sense are fine. In `result.md`, say for each soundness statement why you expect it to be
  true and which step is the delicate one (the proof lane reads it).

**Small proofs:** the witnesses.

**Setup:** cores 0-3, memory 5 GB (`SW_MEM_GB=5 swarm/sw lean X93 …`), worktree `~/Code/mhd_wt/X93` (branch X93),
time limit 2 h from the start your log gives. Nothing else runs on the workstation's Lean slots. If 5 GB is not
enough, say so at once in your status line (`MEMORY: …`) and in result.md.
