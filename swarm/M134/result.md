# M134 result: the footing of Theorem A_p [190c9e49]

**Headline.** The footing is complete; I found no error. **Theorem A_p can be graded ACCEPTED.** The open item named in
M35 REVIEW verdict 2 was "the Cartesian identity with all jets symbolic". It is now done at levels 4 and 6, the levels
Lemma F_p uses: `c4_cart_symbolic.py` checks it at a general point of the line in 11 s. Necessity of the pressure
line system is proved at every level by an audit of the engine. Its complex transcription is proved symbolically for
arbitrary fields (`c1_transcription.py`). The pieces of M26's pressure section that A_p uses are written out in full.

Corrections, all to statements; none is an error in a proof:
- Prop. 1 needs P != 0 (or P not identically 0) for Qn = 0.
- The scaling to K(x0) = 1 above level 6 should use the dilation and the half-turn, not homogeneity.

Assembled proof: `theorem_Ap.md`.

Evidence levels:
- "proved" below means a complete written argument, with exact symbolic checks where a computation is involved.
- All checks are mine. They are **internally checked, not independent**, and await the referee.
- c4 is a second engine from the equations on, as M71's checks were for the vacuum line system [0daabb1d]: its own
  Cartesian residuals in real coordinates, its own gauge derivative, its own products. It takes only the engine's
  slaved coefficients and the derivation table, that is, the definition of the jet variables.

## Items reviewed

| # | Item (where) | Verdict | File |
|---|---|---|---|
| 1 | M35 Sec. 0: (S), u.B = 1, B x u = grad psi, div u = 0, [u,B] = 0, S_u B = -(l/2) grad psi, u(F) = 0; v = c(psi) u in V(B), anti-invariant | **sound as it stands** (ACCEPTED in M35 REVIEW v1); one precision: div u = 0, hence u(F) = 0, needs P != 0 (div curl B = -P div u) | `line_formulas.md` Sec. 1; `c2_identities.py` |
| 2 | M35 Sec. 0: (1.1_p), (E0_p) (derived by the engine, `v0_look.py`, `plib.py`) | **simpler argument**: hand derivation from levels 1-2 (b_01 = (K - i(h + P~_0 + l_0))/2, psi_20 = (a b_10 - q)/2), half a page | `line_formulas.md` Sec. 2-4; `c3_level2.py` (hand = engine, symbolic, ALL OK) |
| 3 | M35 Sec. 0: "S_v = O(rho^2) on a segment iff s^ = 0 and m_v'' = 0" | **sound**; parity and S_v B = 0 leave the single entry S_(x,perp); then M26 Prop. base (c) (item 7) | `line_formulas.md` Sec. 5 |
| 4 | M35 Prop. 1 (a), (b): slaving, pivots and **necessity of the conditions at every level** (M35 REVIEW v2: "in outline") | **sound; proved.** Five steps: (i) the five residuals and why each vanishes on solutions; (ii) the complex transcription, proved for arbitrary fields; (iii) the gauge as a change of variables, with no symmetry used; (iv) the level step, its pivots (constants, n kappa, K) and why beta_(0,n) enters only the slots (n-1, 0) and (0, n-1); (v) the induction. Machine confirmation: symbolic Cartesian identity at a general point; E4_re21, E6_re32 and E6_re41 + i E6_im41 ARE the Taylor components of (F u).grad F (ALL OK, control fails). **Small gap in the statement, closed:** Prop. 1 must assume P != 0, or that P is not identically 0 for analytic profiles, because Qn = 0 uses div u = 0. A_p has C(p) != 0. Prop. 1 (c), the vacuum limit of the polynomials, is unaffected: vacuum witnesses have div u = 0 by definition | `engine_audit.md`; `c1_transcription.py`; `c4_cart_symbolic.py`, `c4_L6.txt` |
| 5 | `pcross.py` (adapted pointwise engine; (AX_p) is stated through it; graph [ac5295d1]: "Cartesian check at random points, not symbolic") | **sound.** It runs the same `LineSystem` over truncated series, which is a base where D = d/dX. The series it builds satisfy the derivation rules of the jet ring as series identities: P~_j' = -a P~_(j+1) - 2k P~_j because 1/b^2 = \|m_v\|^2 Q / c^2 and k = -a l_0 + a a' Q - Re(m_v'/m_v) come from the same m_v, and psi_0' = -a. Q (1 + a^2) = 1 and K KI = 1 hold exactly. Truncation is precision-tracked and asserted. Profile sums are cut where the omitted terms have order >= X^(T+1). At x0 the adapted data give K = 1, h = h0, q = -g0/8, P~_0 = p0, and a_1 = g0/2 - 2 hh + 2 s0, which follows from (E0_p). So every real solution's Taylor data at an axis-type point (normalised) has pcross's form. The copies `qslib/engines/pline.py` and `qslib/engines/pcross.py` differ from M35's only in defaults (verbose) and the removed demos (diff checked), so the audit covers them. Not audited: M47's driver `pcross2` (coordinates h^, c0), which only feeds evidence | this file; `theorem_Ap.md` step 4 |
| 6 | Lemma F_p (M35 Sec. 4; ACCEPTED "relative to item 2") | the condition is now met: its inputs E4, E6 are symbolic Cartesian identities (item 4). **Unconditionally ACCEPTED** | `c4_L6.txt` |
| 7 | M26 l. 1768: Prop. base "holds verbatim ... for any B with (L')" | **sound as it stands.** The proof uses only B != 0, B perp l on I, v anti-invariant and C^3, S_v B = 0 and div v = 0. It does not use curl B = 0 or chi, nor even (L')'s d_m B_n = 0 | `m26_transfers.md` T1 |
| 8 | M26 Lemma 1G (pressure propagation of zero strain) | **sound as it stands**. Re-read line by line; identity (I2) proved symbolically for arbitrary fields. Remark: the sign written for J.(grad_perp(c eta^(n+1)) x e_x) at l. 1764 depends on the orientation of the frame and is irrelevant; only the absence of an eta^(n-1) zeta term is used | `m26_transfers.md` T2; `c2_identities.py` |
| 9 | M26 Cor. 3P (the tex says only "Therefore") | **sound; proof written out**: force balance gives kappa_l = P'/F; analytic P' has isolated zeros; Lemma 1G for every n; the identity theorem; zero strain on a connected set gives an affine Killing field; Lemma P1 gives invariance | `m26_transfers.md` T3 |
| 10 | M26 l. 1777 "The axis" (Lemmas A, B, N "apply with psi = p") | **sound; what A_p needs is written out**: a crossing exists, by a short proof that an orientation-reversing circle homeomorphism has two fixed points; Lemma A with pressure, using (B.grad)B = grad P = grad F/2 on Gamma; F'(x0) != 0; definiteness gives Lap_perp p(x0) = Q(e_perp, e_perp) != 0; a Killing field with a closed orbit is a rotation. Lemmas B and N with pressure (the W formula) are routine and **not needed** once A_p is stated with Lap_perp p | `m26_transfers.md` T4 |
| 11 | Theorem A_p's statement: "axis-type point with F'(x0) != 0 and W(x0) != 0" (M35 REVIEW E6 called it unclear: with pressure M35 defines W only through g) | **sound as it stands**, with W := B.(grad F x grad G), G := B(F) (M26's definitions). `c5_W.py` shows that W = 2 k g b^6 holds identically on the line, all jets free, with M35's formula for g; at a = 0 this gives W = -16 K^2 q b^6. So with F'(x0) != 0, "W(x0) != 0" is equivalent to q(x0) != 0, i.e. to Lap_perp p(x0) != 0, which is what the proof uses. Either form may be stated; `theorem_Ap.md` uses Lap_perp p(x0) != 0, which is simpler | `c5_W.py`; `theorem_Ap.md` |
| 12 | Scaling to K(x0) = 1 in (AX_p) and Lemma F_p | **small gap, closed.** M35 relies on weighted homogeneity, asserted only for E4, E6 (`rem.py`). For an actual solution the normalisation is geometric: a dilation (C, D scale by lambda); if K(x0) < 0, the half-turn about the y-axis, which commutes with sigma and reverses l; and a rotation about l with B -> mu B to get c_1(x0) = 1. This covers every level | `theorem_Ap.md` step 3 |
| 13 | M26's pressure section as graded "in outline" (referee_round3, M26) | the outline grade concerns Theorem P, which uses X32's jet model and X36's counterexamples. **A_p uses none of that.** The pieces it uses (items 7-10, Lemma P1) are complete | `m26_transfers.md` |
| 14 | Standard pieces: identity theorem for real-analytic functions; zero strain => infinitesimal Euclidean motion; fixed points of an orientation-reversing circle map; closed orbits of Euclidean Killing fields | **standard.** I give one-line proofs instead of citations; X53 verdict 8 accepted the same pieces. I did not look up textbook page numbers (X53 found that Lee and Krantz-Parks could not be read online) | `m26_transfers.md` T3, T4 |

## Graph changes proposed (for the referee)

- 992e4afc (M35's line system with pressure): Proposition 1, necessity at every level, from "accepted in outline" to
  **ACCEPTED**, adding the hypothesis P != 0 (or P not identically 0 for analytic profiles). Sufficiency stays
  unproved and unused.
- ac5295d1 (pcross): the remark "Cartesian check at random points, not symbolic" is superseded: the engine is audited
  (item 5), and the line system it evaluates is symbolic at levels 4 and 6.
- 190c9e49 (Theorem A_p): **ACCEPTED** (the footing: items 1-13). Its hypothesis W(x0) != 0 is equivalent to
  Lap_perp p(x0) != 0 when F'(x0) != 0 (item 11).
- The KNOWLEDGE entry K38 ("check a normal-form engine against Cartesian residuals ... identity at random rational
  sample points, not symbolic") can add the cheap symbolic version: the identity at X^0 at a general point needs only
  the fields and their first x-derivatives, so it costs about as much as the engine itself (11 s at level 6).

## What this says about the structure (heuristic)

- With pressure, the line system's correctness reduces to five residual formulas. Each is a two-line Wirtinger
  identity, and the rest is a level-independent triangular loop. The hard part of A_p lies entirely in (AX_p), not
  in its footing.
- At a general point of the line, a first-order system's Taylor identity at X^0 needs only first x-derivatives. That
  is why the symbolic check is cheap, while a check at a special point to high X-order (cart8, at level 10) is not.

## What failed, and its scope

- c4 at level 8 on the workstation was killed above 6 GB during the symbolic engine run. A level-6 run uses 0.62 GB.
  It is sent to the cluster as CART8 (`cluster/README.md`). It is confirmation only: the necessity proof does not
  depend on it.
- Level 10 symbolic, which (AX_p) at stage 11 would touch, is not attempted. A guess from the growth: far beyond
  1 TB. It is not needed for the proof.

## Unfinished runs; pending cluster requests

- CART8 (registered): `python3 swarm/M134/c4_cart_symbolic.py 8`, 1 core, 120 GB, 24 h; expected ALL OK.

## Optional, not pursued

- **Route (a)**, the engine-free restatement of (AX_p): stated in `theorem_Ap.md` ("(AX_p)^jet"). It is a weaker
  hypothesis with the same evidence, and A_p from it uses Prop. 1 only at levels 4 and 6. It would take about an hour
  to fix the order bookkeeping L' = L + O(1) exactly. Not needed now that route (b), the audit, is complete.
