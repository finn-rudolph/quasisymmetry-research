# Lean statement lane X100: checkers for resultants, gcds and integer determinants (kinds 7 and 8)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Sources:** S5's inventory `rounds/R19/formalization_plan/certificates.md`, kinds 7 and 8 (their instances and
Python originals) and "Requirements"; `plan.md` there, track C, items 3 and 4. M173's pilot: `swarm/M173/result.md`
§3 (one stored form per kind, and the range checks) with its referee's verdicts and additions, `swarm/M173/REVIEW.md`
(verdicts 3, 4, 6, 7; E4, E5), and its measured Lean files in `swarm/M173/pilot/`. The models for checkers and their
statements: M169's format (`swarm/M169/result.md`, `lean/QS/Defs/CertPoly.lean`, `CertCheck.lean`,
`lean/statements/CertSound.md`) and X93's branch checker (`swarm/X93/result.md`, `lean/QS/Defs/CertBranch*.lean`,
`lean/statements/CertBranchSound.md`).

**Statements**, all **light**:
- Definitions (new `QS/Defs/` files): the stored forms of kinds 7 and 8, M173's with its referee's additions, and
  Boolean checkers for the kernel.
- One soundness statement per stored form: a passing check implies what the certificate means, stated in Mathlib's
  own objects (resultant, gcd, determinant, rank) and `QS.Cert.eval`, never in the checker's.
- Witnesses: the checker accepts a real small instance from the inventory's list, its data written by a generator in
  `lean/gen/` that records the source sha256, and rejects controls (one stored datum changed).
- English text first: one file in `lean/statements/` for both kinds. Lean names and file names are yours to choose.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited: among them M169's and X93's
  checkers.
- No new certificates go through the Python checkers of M152, M155: the Lean checkers replace them (the user, 9 Dec).
- Kernel only: no `native_decide`, `decide +native`, `Lean.ofReduceBool` (`lean/README.md`, Forbidden). Before a
  kernel check of real data, lint it for the hash pitfall (`lean/README.md`, Data; `swarm/M173/review/lint64.py`).
- The review tier is the user's choice (9 Dec): light.
- Do not prove the soundness statements, not even outside `QS/`. In `result.md`, say for each why you expect it to be
  true and which step is the delicate one.
- Running beside you: X98 (statements for the surfaces and germs) and X99 (checkers for kinds 10 and 11). None of you
  writes another's files.

**Small proofs:** the witnesses.

**Setup:** cores 8-11, memory: your scope's cap of 3 GB, Lean included (a statement file checks in 1.2-1.6 GB;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X100` (branch X100), time limit 3 h from
the start your log gives. If 3 GB is not enough for a check you need, say so at once in your status line (`STATUS
HH:MM | MEMORY: <which check, how much> | ...`) and in result.md; never weaken a statement or skip a check to fit.
