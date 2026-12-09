# Lean statement lane M171: the pair and axis layer, and the hypotheses that give (N) from (T*_4)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Context.** The frozen `QS.N` (`lean/QS/Statements/N.lean`, English text `lean/statements/N.md`) is (N) for C^∞ pairs
elliptic at one point; the frozen `QS.TStar4` (`lean/statements/TStar4.md`) is the algebraic core in ideal form. M156's
composition (`swarm/M156/composition.tex`) proves (N) from cited inputs (C1)-(C6): the field step and the flow box
(§§2-3), the chart and the orbit (§4), constancy (§5), the endgame (§6), the proof (§7). The plan
(`rounds/R19/formalization_plan/plan.md`, lane T2 and "Where (T*_4) enters") keeps three of those inputs as explicit
hypotheses for now, and uses (T*_4) once, in the constancy step, evaluated along the frame-quotient curve P. This lane
writes the definitions of the axis data and states the three hypotheses and the composition.

**Statements:**
- `QS.Level2`, `QS/Statements/Level2.lean`, **careful**. Source: M156 (C2) (§1: (L2) K' = g − 2K̄Q, g' = h_F K − 2ḡQ,
  4 Im(K̄g) = w_0, and h(1,0) = 0); M126 Theorem 3(a) (`swarm/M126/lane/result.md` §4.2) = M145 (11)
  (`swarm/M145/result.md`); `statements/N_proof_nodes.md` §3 (L1). For C^∞ pairs, on every arc of Γ.
- `QS.Bridge`, `QS/Statements/Bridge.lean`, **careful**. Source: M156 (C1), (C3) (§1), Lemma `lem:orbit` (a) (§4);
  `statements/N_proof_nodes.md` §4 (R1); graph facts 64f35a61, c0286807, 9229f3d5, d25aee00. Content: on an arc of Γ
  with Q ≠ 0, the frame quotient P = (t, c, d, a, u, v, η) of (C3)(ii) solves P' = D(P) and R_0..R_3 vanish at P, at
  the pair's own constants. It is the largest analytic item of the proof and a long-term hypothesis (S4,
  `rounds/R19/strategy/strategy.tex` §4.5 "Axioms first, discharged later").
- `QS.QZero`, `QS/Statements/QZero.lean`, **careful**. Source: graph fact 8af2d63b (X73 `swarm/X73/zero_quadrupole.md`)
  read as M156 (C6) (§1, and its use in §5): if Q ≡ 0 on an arc, then t = 1/(KK̄) and a = g/K are constant there.
- `QS.NOfInputs`, `QS/Statements/NOfInputs.lean`, **light**: `Level2 → Bridge → QZero → TStar4 → N`. Source: M156 §§4-7
  with Steps 1-2 of Prop. `prop:const` replaced by (T*_4) along P (`plan.md`, "Where (T*_4) enters"). It is the test
  that the three hypotheses are what the composition uses: in `result.md` give a proof sketch of `NOfInputs` from
  them, step by step against M156, and flag any step that needs more than they say.
- Definitions, four new files you own (`definitions.md` #2-#5), committed first, with a status line when they are:
  `QS/Defs/FieldFunctions.lean` (B(f), F, G, H, W), `QS/Defs/Frames.lean` (arclength, Bishop frame, complex curvature
  K, Frenet data where κ > 0), `QS/Defs/Profile.lean` (the profile (h, w) near (1, 0), the normalized pair, the 14
  constants as X91's `Constants ℂ`), `QS/Defs/AxisData.lean` (Q, g, the frame quotient P as `Coord → ℂ`). Write no
  other `QS/Defs/` file. These files will be frozen and used tomorrow by the top layer's statements (Theorem 1, the
  field step, the flow box, Riccati, constancy, the endgame: `plan.md` track M) and by the hierarchy (track H, which
  must prove that your Q is χ's c_2, never redefine it): make them serve those, not only your four statements.

**Decisions already taken:**
- C^∞ pairs: the frozen `IsPair ∞` of `QS/Defs/Pairs.lean`, as in `QS.N`; the frozen `Space`, `Curves`, `Pairs`.
- The three hypotheses are statements (`def … : Prop`), used as hypotheses of `NOfInputs`; never axioms.
- **Conventions must match the frozen data**, or `Bridge` is false or vacuous: Q := c_2 with a positively oriented
  Bishop frame as in M156 §1 (= M126 Lemma 4.1, `swarm/M126/lane/result.md` §4.1); δ := Kḡ − K̄g = −i w_0/2 (M156
  (C3)(ii)); the 14 constants in X91's order and meaning (`lean/statements/TStar4.md`, `QS/Defs/TStarTerms.lean`),
  with ω, ℓ, m the derivatives of log(w/w_0) as M156 §1 defines them. Check the convention by computation
  (`swarm/sw run M171 <script>`, sympy): on an exact solution where one is available (helically or axially symmetric
  vacuum fields; M126 §6.1, §7e), P must land on the zeros of the frozen rows `QS/Data/TStar4.lean` (source:
  `swarm/M146/attach/rows/`) at that solution's constants. Report what you checked; the careful referee will repeat it.
- The profile is a germ at (1, 0): quantify over (U, h, w); that the constants do not depend on the choice
  (M156 Prop. `prop:box` (a)) is a lemma, not part of a definition.
- Mathlib lacks Bishop and Frenet frames and the Poincaré lemma: state with them as defined objects (a frame is
  quantified with its defining properties, not constructed); report what is missing.
- If time runs short, `QZero` and `NOfInputs` move to tomorrow; the definitions and `Level2`, `Bridge` come first.
- Your statement names and the definition names are proposals; change them if you see better ones, and say why.

**Small proofs:** witnesses, as `STATEMENT_LANE.md` asks, proved if you can. M168's frozen witnesses
(`QS/Statements/N_witness_*.lean`, `QS/Proofs/N_witness_lemmas.lean`, `swarm/M168/result.md`) give explicit pairs.

**Setup:** cores 4-7, memory 5 GB (`SW_MEM_GB=5 swarm/sw lean M171 ...`), worktree `~/Code/mhd_wt/M171` (branch
M171), time limit 6 h from the start in your prompt. Running beside you: M169 (the certificate checker, cores 8-11)
and M170 (the core's parts, cores 0-3); none of you writes another's files. **Memory:** if 5 GB is not enough for a
check you need (Lean killed at the cap, or a build you cannot run), say so at once and plainly in your status line,
`STATUS HH:MM | MEMORY: <which check, how much you think it needs> | ...`, and again in your final message. Never
work around it by weakening a statement or skipping a check.
