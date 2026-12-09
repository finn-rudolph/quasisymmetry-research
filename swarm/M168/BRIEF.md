# Lean statement lane M168: (N) and its definitions

**Rules:** `rules/lean/STATEMENT_LANE.md`.

**Statements:** all careful. The rows are planned in `lean/STATEMENTS.md`; file names there are proposals: fix them
and say so in `result.md`.
- `lean/statements/N.md` first, as the rules say: the exact source, then (N) and its definitions in your own words,
  then the witnesses. It is the text the user reads as the statement of (N): write it as one coherent piece, as a
  careful paper would. Commit it before you write any Lean, so that the order shows in the history.
- The definitions (`QS/Defs/`): Euclidean space `E3` with whatever vector calculus (N) needs; closed embedded C^1
  curves in `E3`, with the tangent and the normal plane at a point; a pair (B, u) along a closed curve Γ: fields on
  an open neighbourhood of Γ with B C^k, u C^1 and the conditions (eq:pair) of `swarm/M156/composition.tex` §0; Γ
  elliptic at a point p of Γ ("Ellipticity without ψ" there: the bilinear form β_p(v, w) = ⟨D_v(B × u)(p), w⟩,
  restricted to the normal plane at p, is definite).
- `QS.N` (`QS/Statements/N.lean`): no pair along a closed curve is elliptic at a point of the curve. Source:
  `swarm/M156/composition.tex` §0, Corollary 2 (cor:N), with B C^∞ in place of C^6; graph [2f15dd88]
  (`knowledge/graph/2f15dd88.md`); the original (N) in `swarm/M126/BRIEF.md`.
- The witnesses (`rules/lean/STATEMENT_LANE.md`):
  - `QS.N_witness_pair`: every hypothesis of (N) but ellipticity can be met.
  - `QS.N_witness_elliptic`: ellipticity can hold, for fields that drop some other hypothesis of (N); which one is
    your choice.
  - `QS.N_witness_elliptic_vacuum`: every pair condition but the bracket [u, B] = 0 holds, with B C^∞, the bracket
    is nonzero at some point of the neighbourhood, and the curve is elliptic at a point. A candidate (the
    orchestrator's sympy check, yours to confirm): Γ the unit circle in the plane z = 0, s = x^2 + y^2,
    K = (-y, x, 0), a neighbourhood of Γ away from the z-axis, B = K/s, u = K + w with w = (xz, yz, 1 - s - z^2).
    Then curl B = 0, div B = div u = 0, u·B = 1, B tangent to Γ and u parallel to B on Γ; [u, B] =
    (2yz/s, -2xz/s, 0) up to the sign convention, nonzero at (1, 0, 1); at (1, 0, 0), β(v, v) = -2 v_x^2 - v_z^2 on
    the normal plane, negative definite.

**Decisions already taken:**
- (N) with B in C^∞, u in C^1, along a closed embedded C^1 curve, definite at one point (the user, 8 Dec). The C^6,
  C^2 and C^1 forms follow from Weyl's lemma later; Weyl's lemma, the C^1 form and (T) are not part of this lane.
- B's regularity is a parameter k of the pair (the user, 8 Dec): C^k with k ≥ 1 meant (for k = 0 the derivatives
  are junk; require it or say why it is harmless); `QS.N` and the witnesses use k = ∞. The aim: a later Weyl step
  reads "a pair with k = 1 is a pair with k = ∞".
- `QS.N` is unconditional. Corollary 2 assumes (T) at h_F ≠ 0; that is an input of its proof, to be formalized
  later, not a hypothesis of `QS.N`.
- Ellipticity through β_p (no primitive ψ). It agrees with the Hessian of ψ of [2f15dd88] where dψ = (B × u)·dx;
  flag the choice in `result.md`.
- Two earlier formalizations of these statements exist (lanes X90 and X92). Yours is meant to be independent of
  both: read nothing of them. Not the branches X90 and X92, nor any commit of `swarm` after your base commit 4ae2258
  (no `git show`, `git log` or `git diff` of them); not the directories `~/Code/mhd_wt/X90`, `X92`, `X92eq`,
  `swarm/X90/` or `swarm/X92/`; not their rows in `rounds/R19/LANES.md` or the review files that
  `lean/STATEMENTS.md` names.

**Small proofs:** the witnesses. If a witness proof grows long, leave its proof `sorry` and say so.

**Setup:** cores 0-3; memory 5 GB: run Lean only as `cd ~/Code/mhd_wt/M168 && SW_MEM_GB=5 swarm/sw lean M168
<command>`; worktree `~/Code/mhd_wt/M168` (branch `M168`, based on 4ae2258); time limit 3 h from the start named in
your prompt.
