# M37 NOTES

**Status (17 Nov 12:30, machine time = bulletin time): session 1 ended by M37 (context nearly used). Nothing is running.**
(AXG'_L) is NOT proved; by M36 it is false at L = 9, the target is (AXG_10) (or the weaker (A*_10) / Proposition F).
Written: `theorem.md` (Lemma H, Lemma C, Propositions T and F, Corollary F', Theorem G*; all with hand proofs),
`result.md` (what is proved, numerical findings, answers to the brief, what remains), `cluster/README.md` (jobs TS10e,
TS10h, TS9e, BS10; ASK posted 12:20).

RESUME HERE:
1. Cluster answer for TS10e / TS10h (stage 10 on a 2-parameter slice that meets Y'; expected [1]). If msolve cannot
   do the raw model, use the linear structure (36 variables of levels 7-9 linear: block elimination) or a weighted
   ordering in Singular; see cluster/README.md "Sizes and local experience". If NOT unit: first-order finding, look
   at the real points and go to stage 11.
2. Follow all real branches of the tangency curve C in Y' (`c1_trcurve.py`; 6 points so far, angle 45-77 degrees,
   rho_10 ~ 1e-4): the Newton step slows down where the Jacobian of the defect grows (C+5 of runs/c1_ell3.txt).
3. Certified versions (interval arithmetic) of Proposition T / F at M36's two certified jets.
4. Structure not yet used: Lemma H (vii) (quadrupole = deviation of z' from the rotation field of H^2) and the validated
   bridge to M23's near-axis flow (`a8_q2.py`): the third-order objects of M23 (runs/xi_polys.txt: T2expr, C3hat,
   Xi-hat) can now be evaluated on jets (eta^4 = y^2 kappa^4/det Q, nu = y kappa^2; elliptic jets only).

## 0. First observations (now proved in theorem.md and machine-checked: a3, a5, a6, a9; kept as the short version)

1. (h) **Invariant form of the second jet at an axis point.** With M32's notation (kappa, tau, P, T, s1, s2; B0 = 1) put
   z := (P + s1) + i (T - tau). Then grad F = 2 kappa n, grad G = -2 kappa [(P + s1) n + (T - tau) b], so z is the
   conformal structure (point of the hyperbolic plane H^2) of the Euclidean metric of the normal plane in the invariant
   chart (F, G) of the orbit space of u; W = -4 kappa^2 Im z and omega^2 := det Hess_perp psi are CONSTANT on an axis
   (first integrals), and M32's axis lemma (b), (c), (e), (f) is exactly
       z' = 2 i Im(z) (s1 + i s2)        (hyperbolic velocity of z = 2 x strain),   W' = 0,   (omega^2)' = 0.
   So: second jet at an axis point = (W, omega^2; z, z') in R^2 x T H^2; moving along the axis = the tangent lift of a
   curve in H^2 at fixed constants. Symmetric type = {Re z = 0, Im z' = 0} (z on the geodesic fixed by the half-turn,
   velocity orthogonal to it): Cor. 4 of M32 is "a curve with velocity normal to a geodesic cannot stay on it".
2. (h) The same holds at all orders: in the chart (f, G, chi) = (F - F0, G, chi) (regular at an axis point iff W != 0),
   u = d_chi, B = G d_f + H(f,G) d_G + F d_chi, and the axis is the zero (0,0) of the planar field (G, H). All Taylor
   coefficients of psi(f,G) (equivalently of H, W) at (0,0) are first integrals of the motion along the axis: n of them
   in degree n (psi has no term f^(n-1) G).  W constant on every axis is the first of them.
3. M36's real stage-9 samples (runs/samp_A.npz, 224 points): 100 pass |W0|, S, (P,u11) guards; of these 33 have
   det Q > 0 (ELLIPTIC second jets; all of start 6), 67 hyperbolic. So Y' meets the elliptic region: restricting
   (AXG'_9) to elliptic second jets does not save it.  (`a1_invariants.py`, `a2_look.py`)
4. (h) **Special points on a closed axis.** Theorem G needs S = 0 on a CLOSED axis. If S is not identically 0, the
   maximum of |S|^2 (times any positive weight) is attained at a point with S != 0 and D|S|^2 = 0 (D = d/dl along the
   axis, a polynomial condition on the 3-jet). So Theorem G holds with the weaker pointwise hypothesis
   (A*_L): no real stage-L axis-type jet with W != 0, S != 0 AND D(|S|^2/kappa^2) = 0.
   Variant: if S != 0 everywhere on the closed axis, the direction of z' takes every value, so there are axis points
   with s2 = 0, s1 != 0 (never of symmetric type): a 4-parameter statement.

## 1. Plan (of 10:45; R1-R3 done, R4 only as the count in theorem.md Remark C.2)

- R1: machine-check item 1 (and the level-3 constants of item 2) on M36's real jets; implement D (re-centring along
  the axis with re-normalisation) on M36's coefficient layout.
- R2: theorem.md: Lemma H (item 1), Lemma C (item 2), Theorem G* (item 4).
- R3: generalised (TR) on Y': is D(second jet) tangent to the image V'? (necessary for stage 10); sign of D|S|^2 on Y'.
- R4: the intrinsic chart as an exact engine (constants explicit); count of free functions per normal order
  (n+2 functions, 2n+1 ODE conditions at order n: reproduces P2's balance +1, -1, -4, -8).

## 2. Dead ends / cautions

- Direction 1 as literally stated (no invariant proper subvariety of second-jet space) cannot work by dimension: a
  3-fold in the 5-space whose tangent spaces project onto the three known velocity components is unobstructed. The
  obstruction must use the full velocity (ds1/dl, ds2/dl are functions of the level-3 coordinates of the jet).

## 3. Log

(Times are machine time, as on the bulletin; an earlier version of these notes had them up to two hours ahead.)

- 11:01 `tps.py` (truncated power series in x,y,z), `axis.py` (invariants of a jet along the field line through the base
  point; D = t.grad = arclength derivative), `a3_check_axis.py`: on M36's real stage-9 jet (runs/real_jet9_a.json,
  float64) item 1 holds to round-off: D^k F, D^k W, D^k det Q = 0 for k = 1, 2, 3 (<= 1e-14); kappa' + kappa s1,
  x' + 2 s2 y, y' - 2 s1 y (z = x + i y) vanish with their first D-derivative (<= 2e-15); W = -4 kappa^2 (T - tau),
  det Q (computed from grad psi = B x u) = -(T-tau)(T+tau+2 s2) - (P+s1)^2. This jet is HYPERBOLIC (det Q = -0.0042).
- 11:08 `a5_integrals.py` (Lemma C, item 2): on M36's real stage-9 jet the (F,G)-derivatives of H = B.grad G and W
  on the axis, W_F, W_G, H_F, H_FF, H_FG, H_GG (computed by decomposing grad W, grad H in (grad F, grad G)), are constant
  along the axis (D, D^2 <= 4e-13), H_G = 0, H_F = -det Hess_perp psi, harmonicity -G W_F + W H_G - H W_G = 0 (5e-14).
- 11:14 `a4_tr.py` (generalised (TR) at second-jet level, `runs/a4_tr_seed2.txt`): at all 16 real jets of Y' in M36's
  s9_seed2.npz the velocity v = D~(second jet) (from the 3-jet) is NOT in pi_2(ker J) = T_q V': relative distance
  0.11 .. 0.98 (noise 1e-8). Reading: over each (c, z) (c = dilation-invariant constant, z in H^2) Y' has finitely
  many velocities z', i.e. Y' is a multivalued VECTOR FIELD on H^2 depending on c; the three velocity components fixed
  by the axis lemma single out the tangent vector of V' along its integral curve, and the jet's own (D~s1, D~s2)
  differs from it by O(1) ("acceleration defect"). So none of the 16 extends to stage 10 (agrees with M36's rho_10,
  by an independent and scale-free criterion that uses stage-9 data only).
- 11:20 `theorem.md` written: Lemma H (invariant form of the axis lemma; Mercier formula as hyperbolic area), Lemma C
  (first integrals of all orders; the regular chart (F,G,chi); naive count n+2 functions / 2n+1 conditions per order =
  P2's balance +1,-1,-4,-8), Proposition T (generalised (TR): v(y) in pi_2(T_y N_L), with proof), Theorem G* (closed
  axis: (A*_L) = no real jet with strain and A := 2 S:d_zS + 2 s1 S:S = 0 suffices). `a6_check_A.py`: formula for A
  agrees with the series computation on 17 jets; A has both signs on Y' (7 +, 9 -), so (A*_9) is presumably false too
  (zero set of A on Y' is a real surface) and matters only from stage 10 on.
- 11:24 `a7_fi.py` (Proposition F, theorem.md Sec. 3a; `runs/a7_fi_seed2.txt`): on the 16 jets of Y' the four lowest
  dilation-invariant first integrals (d, W_G, H_FF)/|W|^(2/3), H_GG have a differential of rank 3 on ker J: they
  determine the 6-jet locally, so no axis with strain passes through these jets (stage-9 data only; no stage 10).
  `a4_tr.py` on M36's symtype.npz (`runs/a4_tr_symtype.txt`): at 8 real invariant stage-9 jets v is orthogonal to
  pi_2(ker J) (relative distance 1.000) = M32's (TR_9) reproduced in float by an independent engine (elliptic and
  hyperbolic second jets); at the 4 jets of Y' over symmetric-type second jets: 0.41 .. 0.88.
- 11:28 `result.md` written. Suggestion to M36 / ORCH (result.md Sec. 4, item 1): slice by the BASE point
  (x, y, t) = (P + u11, T + u12, T + u21), x != 0, with the velocity (u11, T) free: no invariant jet lies over it.

## 4. Next (if the session continues)

1. Experiment: real fibre of the stage-9 variety over a base point (c, z) (M36's Solver with three linear rows).
2. Cross-check of M23's second-order near-axis equation Q2 (theorem.md of M23, Thm 2) on an elliptic stage-9 jet
   (nu = sqrt(det Q), eta from W): would tie the jet engines to the near-axis engine beyond first order.
3. Certified (interval) version of Proposition T / F at M36's certified jet.

- 11:32 `a8_q2.py`: M23's second-order near-axis equation Q2 (M23 theorem.md Thm 2, 44 terms, three constants
  b20, b02, b11) holds on M36's certified ELLIPTIC real stage-9 jet (`real_jet9_ell.json`): dictionary eta^4 =
  y^2 kappa^4 / d, nu = y kappa^2 (constant along the axis to 1e-16), P, T as in M32; solving D^k Q2 = 0, k = 0, 1, 2,
  for the constants gives (b20, b02, b11) = (1.84825, 1.65728, 0.02762) and the k = 3 equation then holds to 4e-13
  (terms of size 2e2). Three independent engines agree at second near-axis order (X28/M23 Boozer recurrence, M36's
  Cartesian jets, this lane's invariant series). Level bookkeeping: z, z' are level 2, z^(k) level k+1 for k >= 2... Q2
  (contains z''') is one of the three level-5 conditions; near-axis level n <-> Cartesian level n + 3.
- 11:38 Lemma H (vii) added and checked (`a9_check_vii.py`, both certified jets, 1e-15):
  P + iT = i (z' - z^2 - d)/(2y), i.e. z' = R_d(z) + 2y(T - iP): shear of the field lines = strain + rotation of the
  cross-section by the reduced flow (u = (B - V)/F). Zero quadrupole <=> uniform rotation of z about z_*.
  Corollary F' (first-integral form of Theorem G) added to theorem.md.
- 11:41 M36 has ended. `b2_rebuild.py`: 28 further real stage-9 jets of Y' (rebuilt from M36's elliptic samples;
  the Gauss-Newton completion moves them: 17 elliptic, 11 hyperbolic), `runs/ell_jets.npz`. Proposition T on them
  (`runs/a4_tr_ell.txt`): relative distance of v from pi_2(ker J) between 0.064 and 0.785: none tangent.
  Running: Proposition F on the same jets; then `c1_trcurve.py` (the curve C = {acceleration defect = 0} in Y' and the
  angle between the velocity and C along it: second step of the invariant-core iteration, stage-9 data only).
- 11:50 Proposition F on the 28 rebuilt jets (`runs/a7_fi_ell.txt`): rank 3 everywhere (third singular value
  2e-6 .. 1e-3, fourth = finite-difference noise 3e-9 .. 1e-7; the column 'rank' of the script counts the noise at
  badly scaled points). M36 ran my base-point slice numerically before ending (M36/e8_base.py): 3 more real jets
  with strain over the base point of its certified jet, none extends.
  Remark (hand): tau + s2 = -sgn(y) omega cosh(rho) on an elliptic axis (rho = hyperbolic distance of z from z_*):
  the axial vorticity of the witness never vanishes, |tau + s2| >= omega. (From Lemma H (vi) and x' = -2 s2 y.)
  CAUTION for whoever continues: `pgrep -f name` in a waiting loop matches the loop's own command line; use
  run_in_background instead.
- 11:55 `c1_trcurve.py` (`runs/c1_ell3.txt`): from the elliptic jet closest to tangency, Newton reaches the curve C
  (acceleration defect 1.5e-10) at q = (0.2652, -0.1493, -0.8229, 0.5310, -1.0823), det Q = +0.159: so the second-jet
  tangency of Prop. T alone does NOT empty Y' (the universal statement "(TR2_9)" is false, as the count predicts). Along
  C (6 points, steps of 0.05 in second-jet space): angle between the velocity and C 76.8, 72.3, 70.2, 68.0, 63.2,
  45.1 degrees, d^3/W^2 varies monotonically (1.7e-3 .. 2.4e-3 on the first four), rho_10 = 1.1e-4 .. 1.5e-4: no arc
  along C, no stage-10 extension on C. Stopped after C+5 (the next Newton step was slow; the Jacobian of the defect
  grows there: 44, 8.7).
- 12:00 ORCH: cluster job I10 of M32 (fixed symmetric-type second jet (1,6,1), general jets, stage 10) = [1] in 110 s,
  2 GB. So exact stage-10 jobs are cheap when the second jet is numeric. To reach Y' two second-jet parameters must
  be symbolic. `gb1_export_base.py` (modified copy of M32's gx7; --slice base: (x,y,t) fixed, (u11,T) symbolic;
  --slice triple: (T,u12,u21) fixed, (P,u11) symbolic), `gb2_reduce.py` (constant-pivot elimination, msolve file).
  Sizes: base slice (1,2,-3), stage 9: model 65 variables / 56 equations / degree <= 8 (10 s); after elimination 30
  equations in 32 variables, degree <= 16, <= 18541 terms (the symbolic T destroys most constant pivots).
  Triple slice (2,3,-1), stage 10: model 79 variables / 84 equations / degree <= 9 (23 s, validation True); on this
  slice W0 = -20 and 2 s2 = 2 are fixed, so NO saturation is needed and the expected stage-10 answer is [1].
  Reduction running.
- 12:15 Reduction and msolve tests (triple slice (2,3,-1), stage 10, p = 65521): fully reduced form 37 generators
  in 25 variables, degrees 7..23, <= 113516 terms, 35 MB (4 min to generate): too big; partial elimination is worse
  (degrees grow at once); RAW model (84 generators, 76 variables, degree <= 9, 3.7 MB): msolve -g 2 above 3 GB after
  180 s, no output. So this is a cluster job: `cluster/README.md` (TS10e: triple (1,1,-3), elliptic second jets on
  the slice; TS10h: (2,3,-1); TS9e; BS10), ASK posted. `gb3_check_linear.py`: in the model the 36 kernel coordinates
  of levels 7-9 that occur enter only linearly (maximal degree of a monomial in them: 1).
  Large files in runs/ (*.json > 2 MB, *.ms) are not committed; regenerate with the commands of cluster/README.md.
- 12:28 `runs/a7_fi_symtype.txt`: Proposition F at M36's symmetric-type jets: at the 8 real invariant jets W_G = 0
  (odd) and the three even invariants have rank 3 (third singular value 2e-6 .. 1.5e-3, fourth 1e-13): the invariant
  jet is determined by its constants: (AX)(i) at these jets by a third route. Rank 3 also at the 4 jets of Y' over
  symmetric-type second jets.
