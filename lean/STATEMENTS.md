# The register of the Lean project

One row per file in `QS/Defs/`, `QS/Statements/` and `QS/Data/`. A lane adds a row `draft <ID>` for each new file;
review marks, states and freezes are the orchestrator's. `check.sh` reads it: a frozen file must have the sha256 of
its row, and a file in these directories without a row fails the check.

- **file:** relative to `lean/`. **declarations:** the Lean names it declares.
- **source:** the natural-language source (file, section, graph id); for data, the generator and its command.
- **review:** `careful (N)` for (N) and every definition it uses; `careful (the user, <date>)` for a statement the
  user has marked; `light` for everything else.
- **state:** `planned`, `draft <lane>`, `review <referee>`, `frozen <date>, <review file>`.
- **sha256:** of the file (`sha256sum`), written at the freeze; empty before.
- No `|` inside a cell: the check splits rows at it.

The user's decisions that bear on the rows (8 Dec):
- The version of (N) (decided 8 Dec): B in C^∞ and u in C^1 along a closed embedded curve, with the Hessian
  definite at one point (the one-point form of M156's Corollary 2, `swarm/M156/composition.tex`, with B smooth).
  The C^6, C^2 and C^1 versions follow from Weyl's lemma (a C^1 field with curl B = 0 and div B = 0 is C^∞), which
  stays an explicit assumption (a hypothesis, never an axiom) until it is proved.
- The core of the proof is (T*_4), the four-row form; it gets its own row when its lane is briefed (its tier: the
  user's call).
- Small proofs are allowed in R19: the witnesses.
- File names below are proposals; the first brief fixes them, and the orchestrator renames a row to match.

| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Defs/Space.lean` | `QS.E3`, the cross product on `E3`, `QS.curl`, `QS.div` | `lean/README.md`, Conventions; (N) [2f15dd88], `statements/N_closed_axis.md` | careful (N) | planned | |
| `QS/Defs/Curves.lean` | closed embedded C^1 curves (periodic, injective on a period, nonvanishing derivative) | `lean/README.md`, Conventions (Curves); (N) [2f15dd88] | careful (N) | planned | |
| `QS/Defs/Pairs.lean` | the pairs (B, u) of (N) along a closed curve (B C^∞, u C^1); the ellipticity of the axis at one point | (N) [2f15dd88] (`swarm/M126/BRIEF.md`); `swarm/M156/composition.tex` §0-2 (the one-point form) | careful (N) | planned | |
| `QS/Statements/N.lean` | `QS.N` | (N) [2f15dd88] in the one-point form of M156's Corollary 2 (`swarm/M156/composition.tex`), with B C^∞ and u C^1 (the user, 8 Dec) | careful (N) | planned | |
| `QS/Statements/N_witness_pair.lean` | `QS.N_witness_pair` | witness (`rules/lean/STATEMENT_LANE.md`): every hypothesis of (N) but ellipticity can be met | careful (N) | planned | |
| `QS/Statements/N_witness_elliptic.lean` | `QS.N_witness_elliptic` | witness: the ellipticity condition can hold (for a pair that drops another hypothesis of (N); which one: the lane's) | careful (N) | planned | |
| `QS/Statements/TStar4.lean` | `QS.TStar4` | (T*_4) in ideal form: `statements/N_proof_nodes.md` §4-5 with rows 0-3 (`swarm/M163/lane/result.md` Theorem A), at δ h_F ≠ 0; `rounds/R19/strategy/strategy.tex` §Axioms first, item 1 | careful (the user, 8 Dec) | planned | |
