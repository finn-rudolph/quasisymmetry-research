Last updated 2026-12-02 13:41 by the referee of M134 (Claude Opus 5.5)

# Review of M134: the footing of Theorem A_p

M134 (review lane, Opus, 2 Dec 12:53-13:18) was asked to review the footing of Theorem A_p [190c9e49]: M35's
Proposition 1 (the pressure line system) and the pieces of M26's pressure section that A_p uses. Read in full:
`BRIEF.md`, `result.md`, `NOTES.md`, `engine_audit.md`, `line_formulas.md`, `m26_transfers.md`, `theorem_Ap.md`,
`cluster/README.md`, the scripts c1-c5; against them `swarm/M35/theorem.md` (Sec. 0-5), `swarm/M35/REVIEW.md`,
`swarm/M35/pline.py` (all 539 lines), `swarm/M35/pcross.py` (all), `swarm/M35/review_checks/cart8.py` (head),
`swarm/M26/stellarator_vacuum.tex` l. 273-300, 482-560, 787-880, 1708-1831, `swarm/ORCH/referee_round3.md` (M26),
`swarm/X53/REVIEW.md` verdicts 6, 8, 11, `swarm/M133/BRIEF_NOTES.md`, facts 190c9e49, 992e4afc, ac5295d1, 5120c321,
4b2a142b, 4b61b244, 0daabb1d.

Reruns (scratch copy of `swarm/M134` and `swarm/M35`, cores 12-15, `swarm/sw run M134`; logs in `review/`):
- c1, c2, c3, c5: ALL OK (each under 1 s). c4 at level 6: ALL OK, 11 s, 0.59 GB, output identical to `c4_L6.txt`.
- M35's `lemmaFp_check.sh` steps 1-7 and 11 (pickles deleted first): ALL OK, 68 s (`rerun_lemmaFp_check.txt`).
- The M35 referee's independent Cartesian check `cart8.py` (explicit gauge factors exp(int ...), true x-derivatives,
  random rational data) at two fresh seeds 7, 8 to level 10 (NT = 11): ALL OK, 48 s each.
- M26's `checks/c07_lemma1G.py` (Lemma 1G, n = 2, 3): ALL OK, 103 s.
- New: `review/pivot_check.py` (the q_n pivot at levels 4-10 in pcross, all parameters and unknowns random rationals,
  two seeds, 13 s each): 8 K, 12 K, 16 K, 20 K. `review/crest5.py`: the unused (C) slot at level 5 is
  -(1/3) P~_0 E4 exactly (as M35's v5_crest).
- Cluster result CART8 (job 31359767) checked: addendum at the end.

**Summary.** I agree with the lane: the footing is complete, and **Theorem A_p is ACCEPTED**. I found no error in a
proof. The decisive step, necessity of M35's conditions at every level, is a short structural argument; I re-derived
it from the code and the equations. One small gap remained in it: the pivot of q_n was asserted by the code only at
the levels and parameters actually run. I close it by hand: the pivot is 2 n i K at every even level n >= 4
(verdict 4). The closed forms E4, E6 and E8 are now exact symbolic identities at a general point. E10 is confirmed at
random points by an independent engine (cart8, three seeds at level 10). The lane's two corrections to statements
are right: Prop. 1 needs P != 0, or div u = 0 as an equation; and the normalisation K(x0) = 1 should be geometric.

## Verdicts

1. **Consequences of (S)** (`line_formulas.md` Sec. 1; M35 Sec. 0): u.B = 1, B x u = grad psi, [u, B] = 0,
   S_u B = -(l/2) grad psi, u(F) = 0, v = c(psi) u in V(B), anti-invariant. **ACCEPTED** (re-derived; c2 rerun). The
   precision is right: div curl B = -P div u, so div u = 0, and with it [u, B] = 0 and u(F) = 0, needs P != 0. Sharper
   (referee, from (I1), (I3), (I5) with the other equations of (S), any P): [u, B] = -B div u and
   **Qn = F u(F) = -F^2 div u**. The conditions E_n are exactly the Taylor content of div u = 0.
2. **Levels 1-2, (1.1_p), (E0_p) by hand** (`line_formulas.md` Sec. 2-4). **ACCEPTED** (each line re-derived:
   C_0 = i(k - ih - 2 b_01) + P~_0 (1 - ia) + l_0; T at w: -a b_10 + 2 psi_20 + q; d_z u_x = -(h + P~_0 + l_0) + aK - 4q;
   the extra term c a^2 l_0/(2b) of S_v; c3 rerun, hand = engine). A simpler argument than `v0_look.py`.
3. **S_v = O(rho^2) on a segment iff s^ = 0 and m_v'' = 0** (`line_formulas.md` Sec. 5). **ACCEPTED** (parity:
   S_xx = S_mn = 0 on l; S_v B = 0 kills (x, par); v|_l = (0, Re m_v, Im m_v); then verdict 7).
4. **M35 Prop. 1 (a), (b): necessity of the conditions at every level**, for a smooth stellarator-symmetric solution
   of (S) near a segment I with B != 0, K != 0, and P(psi) != 0 near I (or div u = 0 imposed, as in vacuum's system
   E). **ACCEPTED (proved).** Evidence: `engine_audit.md` Sec. 1-4, read against `pline.py` line by line by me:
   - the transcription (each formula re-derived by hand; c1 proves them for arbitrary fields);
   - the gauge rule d/dx + d k + i(p - q - e) h (a definition of the invariants; A, B are integers by parity);
   - the derivation table (P~_j' = -a P~_(j+1) - 2k P~_j etc.);
   - the truncations in `eqs`;
   - the slot structure: at odd n, slots p <= q of (C) with pivot -2i(q+1); at even n, T with pivots (p+1),
     D + X with 2(p+1), beta_(0,n) from Qn_(n-1,0) with pivot n kappa; beta_(0,n) enters no other slot at degree
     n - 1; everything is affine in q_n, asserted in `sub1`.

   **Gap, closed here.** Step 4 of the audit ("Im Qn_(m,m-1) is affine in t0 with coefficient c K, asserted by the
   code at each run", `engine_audit.md` l. 74, 114) proves the pivot only where the code ran. pline ran symbolically
   at n = 4, 6, and at n = 8 on the cluster. pcross asserts it only at each run's parameters. A_p at stage 11 also
   uses n = 10, at the parameters of an arbitrary solution. **Hand proof that the pivot is 2 n i K at every even
   n = 2m >= 4** (write d for the q_n-coefficient; beta_00 = F_00 = 1, F_x,00 = 2k; R_T is free of q_n and beta_n):
   - T at degree n - 1: (p+1) d psi_(p+1,q) = -(q+1) d psi_(p,q+1). So d psi_(m+1,m-1) = -m/(m+1) and
     d psi_(m+2,m-2) = m(m-1)/((m+1)(m+2)), both real.
   - D + X: q_n enters only through P~_0 (psi_w beta - cc), so d beta_(p+1,q) = P~_0 (q+1) d psi_(p,q+1)/(p+1). This
     gives d beta_(m+1,m-1) = d beta_(m-1,m+1) = P~_0 m/(m+1) and d beta_(m,m) = -P~_0. Hence
     d F_(m+1,m-1) = 2 P~_0 m/(m+1) and d F_(m,m) = -2 P~_0.
   - Qn_(m,m-1) = [uxn F_x + ucn F_w + conj(ucn) F_wb]_(m,m-1). Here d uxn_(m,m-1) = -i((m+1) d psi_(m+1,m-1) - m) =
     2 i m. So the q_n-coefficient is 2k (2im) + (1 - ia)(m+1)(2 P~_0 m/(m+1)) + (1 + ia) m (-2 P~_0)
     = 2 i n (k - a P~_0) = **2 n i K**.

   It agrees with the asserted 8 K, 12 K and with `review/pivot_check.py`: 16 K and 20 K at n = 8, 10, two random
   seeds, the full X-series asserted proportional to K. So the pivot is a unit wherever K != 0, at every level.
   Machine confirmation of the closed forms: c4, symbolic at a general point. Levels 4, 6 were rerun (ALL OK); level 8
   is CART8 (addendum). Independently of c4's gauge code: cart8 at random points, seeds 1, 2 to level 8 and seed 3
   to level 10 (M35 referee), seeds 7, 8 to level 10 (here). Not proved, and not needed: sufficiency, and the claim
   of Prop. 1 (a) that the unused (C) slots at
   odd levels are multiples of lower conditions. That claim is exact at level 5 (-(1/3) P~_0 E4) and a CLAIM for
   n >= 7.
5. **pcross is faithful** (`result.md` item 5). **ACCEPTED** (read in full). Same LineSystem over truncated series
   with D = d/dX. The adapted series rebuild k, h from (1.1_p), and 1/b^2 = |m_v|^2 Q / c^2 with
   c = exp(-int a l_0). P~_j = P^(j)(psi_0) / b^2 and q come from (E0_p). At X = 0: K = 1, h = h0, q = -g0/8, P~_0 = p0,
   a_1 = g0/2 - 2hh + 2s0 (I checked each). Every pivot is a unit (asserted by `inv`; `ratio` asserts the q_n pivot is
   c K; c = 2n by verdict 4). The precision is tracked, and the profile sums are cut beyond X^(T+1). The qslib copies
   differ only in defaults and demos (diff checked). The necessity argument of verdict 4 runs verbatim over the series
   ring, so a real solution's adapted Taylor data solve the conditions of every stage.
6. **Lemma F_p** (M35 Sec. 4). **ACCEPTED, now unconditionally.** Its inputs E4, E6 are necessary (verdict 4) and are
   exact Cartesian identities (c4). Regression rerun: steps 1-7 and 11 ALL OK.
7. **M26 Prop. base with pressure** (`m26_transfers.md` T1; tex l. 1768). **ACCEPTED** (tex l. 852-880 read). The
   proof uses only: S_v = 0 on I; parity (d_y v_z odd, v_x odd); S_v B = 0, so (d_m S_v) B_0 = 0 on I;
   tr S_v = 0; and B_0 != 0, B_0 perp l. It never uses curl B = 0.
8. **Lemma 1G** (T2; tex l. 1742-1765). **ACCEPTED** (read line by line; c07 rerun). With S_w B = 0 and
   div w = div B = 0, (I2) gives Lap f = J.curl w - w.curl J. At degree n the right side is a multiple of eta^n, so
   the coefficient (n+1) n c b_zeta of eta^(n-1) zeta vanishes. The sign at l. 1764 depends on the orientation, as the
   lane says, and is irrelevant.
9. **Corollary 3P** (T3). **ACCEPTED**: force balance gives kappa_l = P'/F; the zeros of P' are isolated; Lemma 1G
   applies for all n; then the identity theorem; d_i d_j v_k = d_i S_jk + d_j S_ik - d_k S_ij = 0 makes v Killing.
   Both standard steps carry complete one-line proofs; no citation is needed.
10. **"The axis"** (T4; tex l. 1777). **ACCEPTED.** The steps:
    - (a) two fixed points of an orientation-reversing circle map (proof complete);
    - (b) Lemma A (tex l. 482-509) transfers: its hypotheses hold for u_o (Lemma P1 gives [u_o, B] = 0 and
      u_o(F) = 0, even without C != 0); (B.grad)B = grad P = grad F/2 on Gamma;
    - (c) K(x0) = F'(x0)/(2F) != 0;
    - (d) Hess p . t = 0 on Gamma, so Lap_perp p(x0) = Q(e_perp, e_perp);
    - (e) a Killing field with a closed non-constant orbit is a rotation.

    Lemmas B and N with pressure are not needed.
11. **W = 2 k g b^6 on the line, all jets free** (c5). **ACCEPTED** (rerun). At a = 0, W = -16 K^2 q b^6. So when
    F'(x0) != 0, "W(x0) != 0" is equivalent to "Lap_perp p(x0) != 0" (also M35 REVIEW verdict 6 at the crossing).
12. **Normalisation K(x0) = 1, c_1(x0) = 1** (`theorem_Ap.md` step 3). **ACCEPTED** (re-derived). Under
    x -> lambda x, the one-system holds with C -> lambda C and D -> lambda D, and K -> lambda K. The half-turn about
    the y-axis commutes with sigma and reverses K. B -> mu B holds with p -> mu^2 p, C(s) -> mu^2 C(s/mu^2),
    D(s) -> D(s/mu^2). This replaces M35's appeal to weighted homogeneity, which `rem.py` checks only for E4, E6
    (enough inside Lemma F_p, but not for applying (AX_p) at stage 11).
13. **Theorem A_p as assembled** (`theorem_Ap.md`): (AX_p), and a real-analytic stellarator-symmetric one-system
    solution on connected N with B != 0, C(p) != 0, at x0 in l with grad p(x0) = 0, F'(x0) != 0 and
    Lap_perp p(x0) != 0. Then u_o = a(p) K with K Killing, and B, p are K-invariant. The corollary covers the closed
    C^2 axis invariant under sigma, with definite transverse Hessian. **ACCEPTED** (proved, as an implication from
    (AX_p)). Every step points to verdicts 1-12; M26's "in outline" grade concerns Theorem P (X32's jet model, X36),
    which A_p does not use (`referee_round3.md`, M26).
14. **(AX_p)^jet** (`theorem_Ap.md` l. 54-69, optional restatement without the engine). **CLAIM** (not checked): the
    order bookkeeping L -> L + O(1) is not done, as the lane says. Not needed.
15. Structure remarks and the cost guess for level 10 (`result.md` l. 50-68): **heuristic**.

## Errors and overstatements

- `swarm/M35/theorem.md` l. 45, 64, 69-70 (found by M134). Prop. 1 is stated for solutions of (S) with only K != 0,
  and "Qn = F u(F) vanishes on solutions". Correct: P(psi) != 0 near I, or div u = 0 imposed. Qn = -F^2 div u on
  every solution of (S) (verdict 1), so for P = 0 without div u = 0 the conditions are not necessary.
- `swarm/M134/result.md` l. 10, 29, 44 and `NOTES.md` l. 18: "or P not identically 0" is loose. A profile not
  identically 0 can vanish on the range of psi. Correct: "P(psi) not identically 0 on a connected neighbourhood of I"
  (then div u = 0 on a dense set, hence everywhere).
- `swarm/M134/engine_audit.md` l. 74, 114 and `result.md` l. 29 ("necessity ... at every level"): the q_n pivot
  rests on run-time assertions at the levels and parameters run. Correct: the pivot is 2 n i K at every level (verdict
  4); with this the claim holds as stated.
- `swarm/M35/theorem.md` l. 52-53 (Prop. 1 (a): "the remaining components are multiples of the conditions of level
  n - 1"): proved only at level 5 (v5_crest). Correct: CLAIM for n >= 7, not used by any proof.
- `swarm/M134/result.md` l. 67-68 ("level 10 symbolic ... far beyond 1 TB"): written before CART8, which needed
  11.25 GB at level 8 where 120 GB was requested. The guess is unsupported.

## Relation to the graph

- **190c9e49 Theorem A_p**: grade "accepted in outline" -> **ACCEPTED** (proved, as an implication from (AX_p)
  [5120c321]). Proposed text: "Theorem A_p [ACCEPTED]: (AX_p) and a real-analytic stellarator-symmetric solution of
  the one-system on a connected open N with B != 0, C(p) != 0; at a point x0 of the symmetry line with
  grad p(x0) = 0, F'(x0) != 0 and Lap_perp p(x0) != 0 (equivalently W(x0) != 0 there), u_o = a(p) K with K a
  Killing field and B, p K-invariant. Corollary: a closed C^2 magnetic axis invariant under sigma with definite
  transverse Hessian of p gives axisymmetry. Footing: M35 Prop. 1 (necessity, every level, ACCEPTED: M134 REVIEW
  verdict 4); Lemma F_p (ACCEPTED, M35 REVIEW v5, M134 REVIEW v6); M26 Lemma P1, Prop. base, Lemma 1G, Cor. 3P and
  'The axis' (ACCEPTED, M134 REVIEW v7-10); normalisation by similarity (v12). Files: `swarm/M134/theorem_Ap.md`,
  `swarm/M134/engine_audit.md`, `swarm/M134/m26_transfers.md`, `swarm/M134/line_formulas.md`. Verdicts:
  swarm/M134/REVIEW.md#13, #4, #6, #7-#12."
- **992e4afc M35's line system with pressure**: Prop. 1 from "accepted in outline" to **ACCEPTED** for (a) slaving
  with pivots 1/(n kappa), 1/(2 n K) and constants, and (b) necessity of E_n at every level n >= 4. Proposed text: add
  to the hypotheses "P(psi) != 0 near I (or div u = 0 imposed)", and add "Qn = -F^2 div u on solutions of (S);
  q_n-pivot 2 n i K at every level (M134 REVIEW verdict 4). Symbolic Cartesian identity at a general point for E4,
  E6, E8 (`swarm/M134/c4_L6.txt`, `swarm/M134/c4_L8.txt`); E10 at random points (cart8, seeds 3, 7, 8). The claim that the
  unused (C) slots at odd levels are multiples of lower conditions: exact at level 5 (-(1/3) P~_0 E4), CLAIM for
  n >= 7, unused. Sufficiency not proved, unused." Verdicts: swarm/M134/REVIEW.md#4, #1.
- **ac5295d1 pcross**: replace the note "The Cartesian residual check is at random rational points (to level 10), not
  symbolic" by "Faithful to Prop. 1 at every stage (M134 REVIEW verdict 5); the line system it evaluates is a
  symbolic Cartesian identity at levels 4-8 (M134 c4, CART8), at random points at level 10 (cart8, seeds 3, 7, 8)".
- **4b2a142b Scope of (AX_p) in Theorem A_p**: "as a statement about Theorem A_p accepted in outline" ->
  **ACCEPTED** (its footing is now ACCEPTED). New note (follows from T4): the elliptic hypothesis enters only through
  Lap_perp p(x0) = Q(e_perp, e_perp) != 0. A closed magnetic axis of any type with Q(e_perp, e_perp) != 0 at one of
  its two crossings with l therefore gives axisymmetry from (AX_p) on its own region; for a hyperbolic axis that is
  g0 (g0 - 4h^ + 4s0) < 0. (ACCEPTED as a reading of verdicts 10, 13; no new computation.)
- **4b61b244 Q4**: note "reduced to (AX_p) by Theorem A_p, ACCEPTED (M134)". Missing items unchanged (W = 0
  crossings, C(p_axis) = 0).
- Knowledge (K38, "check a normal-form engine against Cartesian residuals"): add the cheap symbolic form. At a
  general point the X^0 identity of a first-order system needs only the fields and their first x-derivatives. It
  costs about the engine run: 11 s at level 6; 450 s and 11 GB at level 8 (CART8).

No fact is contradicted.

## Open questions

- O1. For n >= 7 odd, are the unused (C) slots of M35's engine at degree n - 1 equal to P~_0 times combinations of
  the level-(n-1) conditions? Level 5: -(1/3) P~_0 E4 exactly. Sketch of a proof: div(R1/F) = P div u + (terms in T,
  D), and Qn = -F^2 div u. If a slot is not such a combination, (AX_p) as stated omits necessary conditions, which
  would only make it easier to prove.
- O2. The order bookkeeping that makes (AX_p)^jet (engine-free) follow from (AX_p) at stage L + O(1).
- O3 (existing, Q4): crossings with Lap_perp p(x0) = 0 (W = 0), and C(p_axis) = 0.

## What it answers; the premise

The brief asked for what M133's brief writer named: make A_p's footing ACCEPTED by an audit or a restatement, and
write out M26's two transfers. The lane did both, plus the symbolic check of E4, E6 (E8 on the cluster). The answer
is complete: Theorem A_p is now at the level of the vacuum Theorem 1. The premise was right but modest, as M133 said:
the result removes no counterexample and decides no case. Q4 in the elliptic-axis, C(p_axis) != 0 case is now an
ACCEPTED reduction to the single finite statement (AX_p). (AX_p) itself rests on CLAIM evidence on slices (mod p,
stages 10-11). A full-domain run is estimated infeasible (M133).

## Tools and techniques

- The symbolic Cartesian identity at a general point (c4): cheap, because only first x-derivatives enter at X^0.
  It turns a sample-point engine check into a proof for any normal-form line engine (vacuum or pressure). Worth
  reusing whenever an engine's closed forms are inputs of a proof.
- Qn = -F^2 div u: M35's conditions are the Taylor content of div u = 0. This explains why they are unaffected by
  dividing by W or g, why P != 0 is needed, and (O1) why the (C) remainders carry the factor P~_0.
- The pivot computation of verdict 4 is level-independent, so a level-independent engine audit needs no machine
  assertion of pivots.

## Important

- **Theorem A_p [190c9e49] is ACCEPTED**, and with it M35 Prop. 1, necessity [992e4afc], and the scope fact
  [4b2a142b]. Add Prop. 1's hypothesis P(psi) != 0 (or div u = 0 imposed).
- No accepted fact is shown wrong.

## Next steps

- No further footing work is needed for A_p. The open part of Q4 is (AX_p). M133's alternative, the census of the
  stellarator-symmetric pressure class at level 4 (`swarm/M133/BRIEF_NOTES.md`, after M132's vacuum census), remains
  the better use of a pressure slot than more slices.
- If (AX_p) campaigns continue: O1 at level 7 (sample points of the variety of E4, E4', E6; minutes), because extra
  necessary conditions would lower the stage.
- A symbolic run at level 10 (E10) is not needed for any proof; with CART8's 11 GB at level 8 it may fit one cluster
  node, if ever wanted as confirmation.

## Addendum (2026-12-02 13:41): cluster result CART8 (job 31359767)

- Code: the job ran checkout a1206884 (`shell_job` log line in `rounds/R14/cluster_out/M134_CART8/CART8_31359767.txt`),
  the request commit a120688. `c4_cart_symbolic.py` and `swarm/M35/pline.py` are unchanged between a120688 and HEAD
  (`git diff` empty). No input file: the script generates the system.
- Answer: `swarm/M134/c4_L8.txt` (sha256 f90876bc...). The last lines are `SYMBOLIC CARTESIAN IDENTITY, LEVELS 4..8:
  ALL OK` and `exit 0`; the perturbed control fails as it should. COMPLETED 0:0, 456 s, peak 11.25 GB, no restart.
  Read correctly: div B, B.grad psi, R1_x vanish through degree 7. (C) vanishes in the solved slots. The Qn slots
  (4,3), (5,2), (6,1) equal E8_re43, E8_re52 + i E8_im52, E8_re61 + i E8_im61: 5 = n - 3 conditions. (7,0) and all
  other slots vanish. The level-4 and level-6 sizes agree with the workstation run. With verify=True the run also
  passed pline's symbolic pivot assertion at level 8 (constant times K; 16 by verdict 4).
- Meaning: E8 is an exact symbolic identity at a general point. This is confirmation only; verdicts 4 and 13 do not
  depend on it. The unused (C) slots at level 7 ((5,1): 29916 terms, (4,2): 20609 terms) are the object of O1.
