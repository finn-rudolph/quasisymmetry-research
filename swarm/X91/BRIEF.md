# Lean statement lane X91: (T*_4), the four-row core

**Rules:** `rules/lean/STATEMENT_LANE.md`.

**Statements:** careful (the user, 8 Dec).
- `QS.TStar4` (file name your choice, in `QS/Statements/`): (T*_4) in ideal form. Fix complex constants
  κ = (δ, h_F, ..., m_GGG) with δ h_F ≠ 0. On the chart U, with coordinate ring
  O = ℂ[t^±1, c^±1, d^±1, a, u, v, η] and the derivation D of O at these constants, let J be the ideal of O generated
  by all D^k R_j (k ≥ 0, 0 ≤ j ≤ 3). Then Dt, Dc, Dd, Da, Du, Dv, Dη ∈ √J.
  Sources: `statements/N_proof_nodes.md` §4 (constants, chart, the derivation, the rows) and §5 ((T*), form (b),
  there with rows 0-7); `swarm/M163/lane/result.md` Theorem A (rows 0-3 generate the same ideal as rows 0-7 with
  DR_1, DR_2; so the four-row statement is the same statement); `rounds/R19/strategy/strategy.tex` §"Axioms first"
  item 1 (this form as the Lean target).
- The definitions it needs (`QS/Defs/`): the ring O or an equivalent presentation, the 14 constants, D. If you
  present O as polynomials in t, c, d, ti, ci, di, a, u, v, η modulo t·ti = c·ci = d·di = 1, or as a localization,
  make sure that your D, your J and your radical mean those of O; state in `result.md` why.
- The data (`QS/Data/`, from a generator in `lean/gen/`; `lean/README.md`, Data): the components of D
  (`D_t` ... `D_e` in `field.txt`) and the rows `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04` (768, 2902, 2894, 9424 terms;
  about 0.4 MB) of `rows_chart.txt`, both in `swarm/M146/attach/rows/` (committed; conventions in its `README.md`,
  a Python loader `laurent.py`). A test in `QS/Tests/` compares your Lean data with the source at random rational
  points.
- Witnesses: the hypotheses can be met, and the statement is not true about nothing: J is a proper ideal for some
  constants with δ h_F ≠ 0 (for instance an exact point of U where D vanishes and R_0..R_3 vanish:
  `swarm/M163/review/indep/killing_indep.py` found one), and the rows alone do not force D = 0 (a point of
  V(R_0, ..., R_3) where D ≠ 0; the rows are affine in h_FFF, h_FFFF and the m's, so such points are easy to make).

**Decisions already taken:**
- The four-row form (T*_4), stated in ideal form (the user, 8 Dec).
- δ h_F ≠ 0, the case (N) uses. (T*_4) is proved also at h_F = 0 (M163 REVIEW, Relation 1); not part of this lane.
- (T*_4) is an algebraic statement at fixed complex constants: no fields, curves or pairs. The definitions of (N)
  (lane X90, branch X90, not merged) are not needed here; do not write geometric definitions.

**Small proofs:** the witnesses. If a witness proof grows long (evaluating large rows in Lean), leave its proof
`sorry` and say what it would take.

**Setup:** cores 4-7; memory 6 GB: you run inside a capped scope of that size, Codex included, and `swarm/sw lean`
uses it (`SW_MEM_GB` does not apply); worktree `~/Code/mhd_wt/X91` (branch `X91`); time limit 5 h from the start
named in your prompt. If a row does not elaborate within your memory or time, stop and say so with numbers.
