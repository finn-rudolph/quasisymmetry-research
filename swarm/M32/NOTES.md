# M32 NOTES

**Status (17 Nov 09:50, final for this session):** results in `result.md`, proofs in `theorem.md`, cluster jobs in
`cluster/README.md` (ASK posted). (1) axis lemma + near-axis dictionary: proved, machine-checked. (2) Mechanism of
(AX)(i): re-centring along the axis + linearised odd stage-9 system; (TR_9) => (AX)(i) (proved implication);
(invariant stage-9 equations, det M) = [1] on 10 slices mod 32003 (2 also mod 65521), 25 s each, independent engine.
(3) Theorem G: general vacuum case (no stellarator symmetry) from one pointwise statement (AXG'_L); evidence for
(AXG'_9): finite fibre on a general slice, no F_p-point in 26 general fibres against ~1 per fibre on the symmetric
type. NOT proved: (AX)(i), (ii-a) for all parameters; (AXG'). Nothing is running. All scripts are in this directory;
`runs/` keeps only logs and small inputs (large intermediate files were deleted: regenerate with the commands in
result.md).

## 1. Near-axis dictionary and the axis lemma (LEMMA; theorem.md Sec. 1-2; check `x1_axis_check.py`: ALL OK)

On an axis Gamma (u = B/F0 on it), Frenet frame (t, n, b), h_perp = B0 [[-P,-T],[-T,P]], S_perp = [[s1,s2],[s2,-s1]]:
(a) d_b u_n = -tau/B0; (b) kappa' = -B0 kappa s1; (c) (tau + B0 s2)' = 2 B0 (P s2 - T s1);
(d) Hess_perp psi = [[-T-tau-2 B0 s2, P+B0 s1],[P+B0 s1, T-tau]], W = c (T - tau); (e) (P + B0 s1)' = -2 B0 s2 (T - tau);
(f) (T + B0 s2)' = 2 B0 (P s2 - tau s1). Source: (B.grad) grad u = (u.grad) h + [h, grad u] (derivative of [u,B] = 0).
Near-axis (Landreman-Sengupta first order): s1 = -kappa'/kappa, s2 = kappa^2 sigma'/(2 etabar^2), P = kappa'/kappa - nu sigma,
T = tau + nu etabar^2/kappa^2; symmetry of h_perp = Riccati equation. At the stellarator-symmetric crossing (k = 1):
tau = g/2 - h, nu etabar^2 = -g/2, nu/etabar^2 = 2h - 2s - g/2, s = sigma'/(2 etabar^2).
(AX)(i) <=> sigma'(x0) = 0 <=> Hess_perp chi = (|B|/2)[J, Hess_perp psi] at x0 (Mercier value of tau; cross-section not
rotating against the Frenet frame at x0). ORCH's (*) confirmed (no d/dtheta term in the helical angle).
Corollaries: S = 0 on the axis => kappa, tau constant (helix; closed => circle with det Q <= 0);
P = s1 = 0 on an arc with W != 0 => S = 0 on the arc.

## 2. General case: (AXG), (AXG') and Theorem G (theorem.md Sec. 3)

(AXG_L): every real stage-L jet (no symmetry) at an axis-type point (u(0) x B(0) = 0) with W(0) != 0 has S(0) = 0.
(AXG'_L): ... has S(0) = 0, or P = 0 and s1 = 0. Second jet: 5 parameters (P, T, u11, u12, u21), kappa = 1.
Theorem G (proved): (AXG'_L) => a vacuum field with a C^(L-1) normalised witness has no closed elliptic axis; no
stellarator symmetry, no Lemma F, no propagation, no analyticity of u. (AX)(i) = (AXG_L) on invariant jets.

Evidence so far (CLAIM level, mod 32003; `gx1_export.py` = copy of M21's exporter with axis-type 2-jets, model A63;
`gx2_reduce.py` constant-pivot reduction; `gx4_fix.py`; msolve):
- the exporter runs at a = 0: kernel dimensions n + 5 as at generic points, rank T_(n+1) = n - 2, junk 7 per level;
  63 kernel coordinates, 77 equations (1, 3, 6, 10, 15, 21, 21 at stages 4..10), degree <= 4; validation V1 passes.
- general slice (P,T,u11,u12,u21) = (1,2,1,3,-1) (W0 != 0, S != 0): after constant-pivot elimination 9 unknowns
  (6 of level 3, 3 of level 4); stage 8: 3 equations (deg 5, 7, 8); stage 9: 8 more (deg <= 11); stage 10: 14 more (deg <= 13).
  COUNT: 5 parameters + 9 unknowns - 11 equations = 3 = dimension of the invariant family (3 parameters x 535 points):
  the stage-9 jets with strain are expected to be exactly the invariant ones (generic fibre empty).
- stage 9 with ONE unknown fixed at a random value: unit ideal (59 s, 0.5 GB); with two fixed: unit (2 s). So the stage-9
  fibre over this second jet is finite (possibly empty). The full stage-9 system (9 variables) exceeds 2 GB in msolve
  (also with -l 44), stage 10 too: cluster.
- invariant-type slice (0,-1,0,-2,4) = (h,g,s) = (1,6,1): W0 = 12 = 2g as it must; 11 equations in 9 unknowns (47-924
  terms); full run exceeds 2 GB as well.

## 3. Structure of (AX)(i) on a slice (direction 4)

Tools: `ad_gen.py` (M27's adapted variables via M25's engine, mod p), `qad.py` (same over Q via M31's qexp.QEng, with
constant-pivot elimination of adapted variables), `q2_stage9.py`, `msreal.sh`, `msparse.py`.
For s0 != 0 every a_j is slaved (pivot 8 s0 a2 in the stage-5 condition, etc.): through stage 8 NO condition is left on
the 5 unknowns (s1, nr2, ni2, nr3, ni3) (= s'(x0), U(x0), U'(x0): the data of Lemma F), all other adapted variables
are polynomial in them. Stage 9: exactly 5 equations in these 5 unknowns (Q-exact at (h,g,s) = (1,6,1): 64, 43, 135, 94,
190 terms, degrees 6, 5, 8, 7, 9): zero-dimensional, 535 solutions over the algebraic closure (Singular, mod 65521),
55 REAL solutions (msolve over Q, 88 s; `runs/q2_L9.ms.real`). So reality does not decide (i) at stage 9; stage 10
(5 more equations = the level-5 equations at x-order 1) kills them (M25/M27: unit mod p).
Non-symmetric candidates at the crossing = an 8-parameter family (h, g, s; s1, n2, n3) = analytic solutions of M25's
level-1,3 flow through the singular point a = 0 = M23's third-order near-axis family at a symmetric point.

## 4. Dead ends / negative results

- Direction 2 (grading): in the adapted variables no weight vector with weight 0 on the symmetric coordinates makes even
  the stage-5 condition homogeneous (terms s0^3, s0^2, s0 nr2, nr2^2, nr2, ...); a nonlinear normal form was not found.
- Direction 3: at stage 9 the real points do not disappear (55 real solutions on the slice); a positivity can only
  enter at stage 10. On the s-line through (h,g) = (3,5) M25 found no complex exception (unit with s symbolic), so
  complex exceptions to (i), if any, have codimension >= 2 in (h,g,s).
- msolve on the general stage-9 / stage-10 systems (9 variables, degree <= 13): > 2 GB.

## 5. The mechanism of (AX)(i) (theorem.md Sec. 4; added 08:50-09:00)

Parity-adapted exporter `gx7_export_sym.py` (kernel coordinates e<L>_<i> even, o<L>_<i> odd under the half-turn about the
Frenet normal; (P, u11) symbolic; stages <= 9; needs only the 1-jet numerically): kernel of level n = (floor(n/2)+3) even
+ rest odd; conditions at stages 4..9: 0,2,2,6,6,12 even (= the invariant counts) and 1,1,4,4,9,9 odd; validation and
parity checks pass. BUG FIXED: `from gen21 import *` rebinds HERE to swarm/M21 (one output file had landed in
swarm/M21/runs; moved back at once, M21 is unchanged in git).
`gx10_lin.py`: invariant system = 5 equations in 5 even unknowns (3 of level 3, 2 of level 4), 535/536 solutions;
linearised odd system after constant-pivot elimination = SQUARE matrix M(e) in (5 or 4 odd unknowns, dP, du11), 4 odd
top-level coordinates free; det M: ~26300 terms, degree 34; ideal (inv, det M) = [1] on every slice (runs/gx11.txt).
Re-centring (Lemma 5): the translate of a stage-10 jet along the axis is a tangent vector of Z_9 with
d(P+u11) = -2 s2 (T - tau) = g s. So no stage-10 jet over an invariant stage-9 jet with det M != 0.
`gx9_recentre.py`: same at single F_p-rational invariant jets (p = 17, 19): odd Jacobian 28x32, rank 28, kernel = junk.
Stage-10 conditions on the invariant stage-9 variety = M(e) r(e) = 0 (r = re-centring vector, (P+u11)-component g s).

## 6. Next steps

1. Cluster: `cluster/README.md` (G9a-e, I9, I10).
2. Symbolic (T, u12, u21) in gx7 (only X[level <= 2] changes): (TR_9) parametrically = the hypersurface H = image of
   {det M = 0}; then M r = 0 on H. And (AXG'_9) on parameter planes.
3. (ii-a): third-order re-centring (for s = 0 the type is left at order l^3 with rate ~ g * d^2 s2/dl^2); not started.
4. Real structure: sign of det M on the 55 real stage-9 jets (needs gx7 over Q or CRT); not done.
5. Pressure / W = 0 analogues of the axis lemma (for M35 / M34).
