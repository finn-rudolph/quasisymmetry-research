Last updated 2026-12-07 by the brief writer of M163 (Claude Opus 5.5)

# Dictionary for `T_level5.md`

**Graph fact.** Part A is (T): no transcendental level-5 orbit closure (X78) [a6f912ca] in the guarded rows form in
which both parts are stated and proved: (T) at h_F != 0 [a282cf5c] and (T) at h_F = 0 [30ee138c] ("fix all complex
profile values with w_0 != 0; on t c d != 0 no irreducible D-invariant S of dimension >= 2 with the eight
fixed-profile rows in C(S) and D nonzero on C(S)"). Together they give Part A at every complex profile with
delta != 0 (M154 REVIEW, Important). Part B restates the setting of M147 (`swarm/M147/composition.tex` Sec. 0-3,
(C1)-(C3), Lemma "the orbit") and of `statements/N_proof_nodes.md` Secs. 1-3 and (R1), without proofs and without the
nodes of the proof of (N).

**Form chosen.**
- Part A: exactly the guarded form of [a282cf5c]/[30ee138c]. No "t not constant" (unlike
  `invariant_curves_surfaces.md`): (T) does not assume it ([30ee138c], M154 REVIEW verdict 3: an invariant S with
  constant t is excluded by [90f798f4]). No h_F != 0: every complex profile with delta != 0.
- Chart, field, jets, rows: identical to `invariant_curves_surfaces.md` and `threefold_dominance.md` (X88 `proof.md`
  Sec. 1, section K = 1, rows = X88's eight outputs 6H03, W12/i, W21/i, H04, H13, H22, H31, H40, each divided by
  K^m (m its frame charge) at K = 1). Files: `swarm/M146/attach/rows/`, staged with the provenance comment removed
  (`swarm/M163/brief/stage.sh`), sha256 as in `swarm/M146/BRIEF_NOTES.md`.
- The constants are named by role: lower = the seven constants of the level-<=4 field (h_F, h_FF, omega_F, omega_G,
  l_FF, l_FG, l_GG); h_FFF only in R_0; level-5 = h_FFFF, m_FFF, m_FFG, m_FGG, m_GGG. (`N_proof_nodes.md` Sec. 4 says
  "the first seven after delta are the lower constants", which in its own listing order is wrong; the names here are
  the graph's.)
- Part B: (F1)(a),(b) and (F2) of `N_proof_nodes.md` only as far as they define w_0, h, w and the constants; (L1)
  (level 2, M126 Thm 3(a), M147 (C2)); (C1)'s multipole elimination; the reduction (C3) / M147 Lemma "the orbit" /
  `N_proof_nodes.md` (R1); the reading of the rows as coefficients is M145 `hierarchy.md` l. 143, 241 ([9229f3d5]):
  H_ab = [zeta^a zetab^b] (H - h)_{a+b}, W_ab = [zeta^a zetab^b] (W - w)_{a+b}, "up to units of O" covers the
  normalizations by K^m at K = 1, the factor 6 and the W rows' i. "Constant solutions" is (F3)(b) (M126 Lemma
  6.1(ii), M147 (C7)) with c = the Frenet quadrupole (M147 Prop. tri).
- Left out on purpose (known results not in the setup): level 5 as rational first integrals [d5aef20e] (the X78
  "Phi constant" form of (T)), the genuine-row reduction [9229f3d5] (four rows suffice on an invariant S), the
  weights (R2), the velocity boundary [beca9ab9], the curve and constant-curvature results [c398917b], [90f798f4],
  and everything on the route of (T)'s proof.

**Checks** (run through `swarm/sw run M163`; scripts and transcripts in `swarm/M163/brief/`).
- `check_partB.py` / `.txt` (sympy, exact): under level 2 with independent bars the chart coordinates satisfy the
  first four components of D; delta is constant and equals w0/(2i); r_{j+1} = r_j' + u r_j for r_j = Q^(j)/Q; real
  data give conj(a) = a + delta t, d = conj(c), delta imaginary, t = 1/kappa^2, K'/K = a - 2c, torsion = (i/2) sigma;
  t, c, d, a, delta are invariant under the complexified frame rotation. ALL OK.
- `rerun_facts.txt` (M146's `facts.py`): R_0 = Xi_4 - h_FFF with Xi_4 free of h_FFF and of the level-5 constants;
  field free of h_FFF and the level-5 constants; R_1..R_7 affine in the level-5 constants. PASS.
- `rerun_knownjet.txt` (M146's `knownjet.py`): known solutions. At random rational stationary points of D (the
  Killing germs) the seven level-5 rows are consistent (rank 3 = augmented rank 3). PASS, identical to M146's.
- `rerun_check_own.txt` (M146's `check_own.py`): the attached field, A and all eight chart rows equal the X88 referee's
  independent engine `swarm/X88/review/own.py`, coefficient by coefficient over Q with all 14 constants symbolic; C3
  and W11 vanish on the solved field; jet and chart forms agree. Same output as M146's (47 s).
- `rerun_check_c3.txt` (M150's `check_c3.py`): the level-3 source condition C3 (Bishop-frame variables) vanishes
  identically on the chart with the attached A, and is rotation invariant: the chart field and the source rows of
  Part B agree. Output identical to M150's.
- The source rows of levels 3-4 (`source_rows/`, M150's attachment) are byte copies of
  `swarm/M150/attach/source_rows/` (checked by M150's brief writer against the printed level-3 formulas).
- The project's engine `qslib` has no near-axis engine; the comparison engine is the X88 referee's (as for M146,
  M148). The level-4/5 source rows [c0286807]: M145's referee re-derived them with an engine of its own and found
  that they can be graded ACCEPTED (exact) (`swarm/M145/REVIEW.md`).
