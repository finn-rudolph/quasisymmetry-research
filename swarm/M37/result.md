# M37 result: the pointwise statement of Theorem G, by structure

Status (17 Nov 2026, 12:25 machine time): **(AXG'_L) is not proved for any L, and by M36 it is false at L = 9.** What this
lane adds is structure and a route to exact evidence: (1) the exact invariant form of the second jet at an axis point
(a tangent vector of the hyperbolic plane and two constants), with first integrals of all orders; (2) necessary
conditions, formulated at stage L alone, that every jet on an axis with strain must satisfy (Propositions T and F and
their iteration), and the finding that M36's new component Y' and M32's invariant family violate them at all sampled
real points; (3) a weaker pointwise hypothesis that suffices for closed axes (Theorem G*); (4) the reason why the
orchestrator's direction 1 cannot work as stated, and what replaces it; (5) an exact (mod p) stage-10 model with two
second-jet parameters symbolic, which is what is needed to test (AXG_10) on Y' (cluster job posted; not decidable
locally). No field was constructed or excluded. Jets are not fields.
Statements and proofs: `theorem.md`. Log: `NOTES.md`.

## 1. Proved (LEMMA level: hand proofs in theorem.md from refereed statements; identities machine-checked)

| Statement | Where | Check |
|---|---|---|
| **Lemma H.** On an axis (F0 = 1), with z = (P + s1) + i (T - tau): grad F = 2 kappa n, grad G = -2 kappa (Re z n + Im z b); z is the conformal structure of the normal plane in the coordinates (F, G); M32's axis lemma (b), (c), (e), (f) is equivalent to z' = 2 i Im z (s1 + i s2), W' = 0, (det Hess_perp psi)' = 0. The second jet at an axis point is (W, d; z, z') in R^2 x T H^2 (bijection, explicit inverse); along an axis it is the tangent lift of a curve in H^2 at fixed constants; the strain is half the hyperbolic velocity. Symmetric type = {Re z = 0, Im z' = 0}. Torsion: tau = (x' - d - \|z\|^2)/(2y); on a closed elliptic axis the total torsion is half the hyperbolic area enclosed by z(l) minus omega times the integral of cosh(dist(z, z_*)) (Mercier's formula). | Sec. 1 | `a3_check_axis.py`: on M36's real stage-9 jet all relations and D^k F, D^k W, D^k det Q = 0 (k <= 3) to 1e-14 |
| **Lemma C.** Where W != 0, (F, G, chi) is a chart regular AT the axis, u = d_chi, B = G d_F + H d_G + F d_chi, d psi = (H dF - G dG)/W; the axis is a zero of the planar field (G, H). All (F,G)-derivatives of H, W, psi at the axis are first integrals of the motion along the axis (n independent ones in each degree n >= 2 of psi; "W constant on an axis" is the first). H_G = 0, H_F = -det Hess_perp psi. The whole problem is a map X(F, G, chi) with G X_F + H X_G + F X_chi = W X_F x X_G, det DX = 1/W. | Sec. 2 | `a5_integrals.py`: W_F, W_G, H_F, H_FF, H_FG, H_GG constant along the axis (D, D^2 <= 5e-13), harmonicity identity, on the same jet |
| **Proposition T (generalised (TR), second-jet form).** If a normal-form stage-L jet y extends to stage L+1, the velocity v(y) of its normalised second jet along the axis (a polynomial in the 3-jet; three of its five components are functions of the second jet alone) lies in pi_2 of the Zariski tangent space of the stage-L variety at y. | Sec. 3 | proof by hand (M32's Lemma 5 + normal form) |
| **Proposition F.** If y is the stage-L jet at an axis point with strain of a solution, then T_y N_L contains a vector with non-zero second-jet part on which all dilation-invariant first integrals have zero differential. So a jet that is locally determined by its first integrals is not on any axis with strain. Uses stage L only. | Sec. 3a | proof by hand |
| **Theorem G\*.** For CLOSED axes the pointwise hypothesis of M32's Theorem G can be weakened to (A\*_L): no real stage-L axis-type jet with W != 0, S != 0 and A := 2 S:d_zS + 2 s1 S:S = 0 (the condition D(\|S\|^2/kappa^2) = 0 at the maximum of the normalised strain over the axis); for elliptic axes only jets with det Hess_perp psi > 0 matter. Any positive scaling-invariant weight may replace 1/kappa^2. | Sec. 4 | proof by hand; `a6_check_A.py` (formula for A) |

## 2. Numerical findings (CLAIM level; float64 on M36's jets, tangent spaces from M36's `jetlib`)

| Statement | Result | Files |
|---|---|---|
| Proposition T on Y' | at 44 real stage-9 jets of Y' (the 16 of M36's `s9_seed2.npz`; 28 rebuilt from M36's samples, 17 of them elliptic) the velocity of the second jet misses pi_2(ker J) = T V' by 6% to 98% of its length (noise 1e-8): none extends to stage 10. Agrees with M36's rho_10, by a scale-free test that uses stage-9 data only | `a4_tr.py`, `b2_rebuild.py`, `runs/a4_tr_seed2.txt`, `runs/a4_tr_ell.txt` |
| Proposition T on the invariant family | at 8 real invariant stage-9 jets (random real second jets of symmetric type, elliptic and hyperbolic) v is orthogonal to pi_2(ker J) to round-off: M32's (TR_9), which was exact mod p on rational slices, reproduced at real jets by an independent floating-point engine. At the 4 jets where Y' crosses P = u11 = 0: 41% to 88% | `runs/a4_tr_symtype.txt` |
| Proposition F on Y' | the four lowest invariant first integrals (d, W_G, H_FF)/\|W\|^(2/3), H_GG have a differential of rank 3 on ker J at all 44 jets (third singular value 1e-6 .. 5e-3, noise 1e-9 .. 1e-6): the constants determine the 6-jet locally; no axis with strain through these jets | `a7_fi.py`, `runs/a7_fi_seed2.txt`, `runs/a7_fi_ell.txt` |
| Proposition F on the invariant family | at the 8 real invariant stage-9 jets the odd integral W_G vanishes and the three even ones (d, H_FF)/\|W\|^(2/3), H_GG have rank 3 on ker J: the invariant jet is determined by its constants, so it is not on an axis with strain: (AX)(i) at these real jets by a third route (after M36's rho_10 and Proposition T). Rank 3 also at the 4 jets where Y' crosses P = u11 = 0 | `runs/a7_fi_symtype.txt` |
| The tangency curve (invariant core, second step) | the second-jet tangency of Proposition T is NOT violated everywhere: Newton from an elliptic jet of Y' reaches the curve C where the acceleration defect vanishes (1.5e-10), at (P,T,u11,u12,u21) = (0.2652, -0.1493, -0.8229, 0.5310, -1.0823), det Q = +0.159. Along C (6 points): the angle between the velocity and C is 77, 72, 70, 68, 63, 45 degrees, the invariant constant d^3/W^2 varies along C, and M36's stage-10 defect is 1.1e-4 .. 1.5e-4: no axis arc along C, no stage-10 jet on C | `c1_trcurve.py`, `runs/c1_ell3.txt` |
| Ellipticity | M36's samples of Y' contain second jets with det Hess_perp psi > 0 (33 of 100 guarded samples; one whole random start): restricting to elliptic axes does not remove Y' | `a1_invariants.py`, `a2_look.py` |
| Near-axis theory on jets | M23's second-order near-axis equation Q2 (Theorem 2 of M23: one ODE along the axis with three constants b20, b02, b11) holds on M36's certified elliptic real stage-9 jet: the constants fitted from Q2, DQ2, D^2 Q2 satisfy D^3 Q2 = 0 to 4e-13 (terms 2e2). Dictionary: eta^4 = y^2 kappa^4 / det Q, nu = y kappa^2. So the formal Boozer expansion (X28, M23), the Cartesian jets (M36) and the invariant series of this lane agree beyond first order | `a8_q2.py` |
| (A\*) at stage 9 | A takes both signs on the 16 jets of Y' (7 positive, 9 negative): the strain-maximum condition does not by itself empty Y'; (A\*) matters from stage 10 on | `a6_check_A.py` |

## 3. Answers to the brief

1. *Invariance under the motion along the axis.* Done in exact form (Lemma H, Proposition T). The statement suggested in
   the brief ("no proper subvariety of second-jet space is invariant under the known velocities except inside
   P = u11 = 0") is FALSE for dimensional reasons: second jets are (c; z, z') with c the invariant constant and z in
   H^2, the known velocities say only "tangent lift at constant c", and any 3-fold that is a graph z' = V_c(z) (a
   vector field on H^2 for each c) is invariant: it is the union of the lifts of its integral curves. M36's Y' is
   exactly such a multivalued vector field. What obstructs it is the next datum: the acceleration (s1', s2') read from
   the 3-jet must be the acceleration of the integral curve (Proposition T), equivalently the higher first integrals
   must be constant along the integral curves (Proposition F). Numerically both fail by O(1) on Y'.
2. *Local, then global.* The local statement near invariant jets is Proposition T, T.1 (= M32's Prop. 6 with the
   referee's corrections); H (the image of det M = 0) was not computed: a hypersurface whose equation in s on a line
   (h, g fixed) has degree of the order 536 x 34, so it certainly has real points; over H the conditions are again
   overdetermined (the kernel vector of M must be the re-centring vector, and by Proposition F all odd first integrals
   must have zero differential on it). Not decided.
3. *Along the axis to higher order.* The first-order structure is complete (Lemma H): no ODE for z(l) at this order.
   The higher orders are organised by Lemma C: constants (Taylor coefficients of psi(F,G)) and the regular system (*)
   for X(F, G, chi); the naive count per normal order n (n + 2 functions, 2n + 1 ODE conditions) reproduces P2's
   balance +1, -1, -4, -8. This does not lower M28's estimate for the PURE third-order tower (one condition per
   derivative order on 15 numbers: order about 15); the decision at stage 10 comes from the higher normal orders,
   which the jets contain. No closed form that forces S = 0 was found.
4. *Reality.* Not needed so far: Y' has real points at stage 9, and nothing (real or complex) was found at stage 10.

## 4. What remains (in order of promise)

1. (AXG_10) or (A\*_10): only numerical evidence (M36's rho_10 and searches; Propositions T, F here). **Exact
   evidence needs two second-jet parameters symbolic** (a fixed rational second jet is not on the image of Y'; the
   cluster's I10 = [1] does not concern Y'). Prepared here: `gb1_export_base.py` (modified copy of M32's gx7; internal
   validation True) and `gb2_reduce.py`; cluster jobs TS10e / TS10h in `cluster/README.md` (ASK posted 12:20):
   (T, u12, u21) fixed, (P, u11) variables, stage 10; on such a slice W0 and s2 are fixed non-zero, so no saturation is
   needed and the expected answer is [1]; the slice contains points of Y' and one symmetric-type second jet. Sizes:
   raw model 84 generators in 76 variables, degree <= 9 (25 s to generate); msolve exceeds 3 GB locally. The 36
   variables of levels 7-9 occur only linearly (`gb3_check_linear.py`). The base-point slice (x, y, t fixed with
   x != 0, velocity free: no invariant jet over it) is the alternative; M36 ran it numerically (3 more real jets of Y'
   over one base point, none extends).
2. A certified version of Proposition T or F at M36's certified jet (interval linear algebra): would make "this real
   stage-9 jet does not extend" a theorem. On compact pieces of Y'(R) the same gives certified non-extension.
3. The curve C where Y' satisfies the second-jet tangency of Proposition T: any stage-10 jet over Y' lies over it.
   `c1_trcurve.py` finds and follows it (6 points so far, Section 2); following all real branches would turn "random
   points of a 3-fold" into a one-dimensional search. The Newton step is slow where the Jacobian of the defect grows.
4. With pressure: Lemma H and Lemma C carry over verbatim for the normalised field wherever (F, G) are coordinates on
   the orbit space near the axis; the conclusion of a Theorem G_p would only be "the axis is a circle".

### The shape a proof could take (suggestion, not carried out)

In the invariant variables the pointwise problem for a closed ELLIPTIC axis lives on (c; z, z') with c = d^3/W^2 > 0,
z in H^2, z' != 0, cut by A = 0 (Theorem G\*): four parameters. The statement to prove is the emptiness of the real
stage-10 (or the failure of the stage-9 criterion of Proposition F) over this set. It splits into a COMPACT part, where
certified numerics is possible in principle (the stage-9 fibre over a base point (c, z) is finite and contains no
invariant jet when Re z != 0; the tests of Propositions T, F and M36's rho_10 are linear algebra at stage-9 jets), and
four ends where an analytic argument is needed: (i) z' -> 0 (small strain: local rigidity of the helical jets; M23's
Lemma 4 is the third-order version at generic helices), (ii) z -> boundary of H^2 (W -> 0 in the normal form: the
family with W = 0 and strain, where jets do extend; M36: rho_10 -> 0 there), (iii) |z'| -> infinity, (iv) c -> 0 and
c -> infinity. The exact (mod p) alternative is the base-point slice of item 1.

## 5. Files (swarm/M37/)

`theorem.md`, `result.md`, `NOTES.md`, `cluster/README.md`; exact model: `gb1_export_base.py`, `gb2_reduce.py`,
`gb3_check_linear.py`; invariant core: `c1_trcurve.py`, `b2_rebuild.py`; near-axis cross-check: `a8_q2.py`,
`a9_check_vii.py`; tools: `tps.py` (truncated power series in x, y, z), `axis.py` (invariants of a
jet along the field line through the base point: kappa, tau, P, T, u_ij, s1, s2, W, det Q, H, as series; D = arclength
derivative); checks: `a3_check_axis.py` (Lemma H), `a5_integrals.py` (Lemma C), `a6_check_A.py` (formula for A),
`a4_tr.py` (Proposition T on M36's jets), `a7_fi.py` (Proposition F), `a1_invariants.py`, `a2_look.py` (ellipticity of
M36's samples); logs in `runs/`. M36's engine (`swarm/M36/jetsys.py`, `jetlib.py`) is imported by path, read-only.

Reproduce (repository root):

    swarm/sw run M37 swarm/M37/a3_check_axis.py                                   # Lemma H on M36's certified jet
    swarm/sw run M37 swarm/M37/a5_integrals.py                                    # Lemma C: first integrals
    swarm/sw run M37 swarm/M37/a4_tr.py swarm/M36/runs/s9_seed2.npz               # Proposition T on Y' (1 min)
    swarm/sw run M37 swarm/M37/a4_tr.py swarm/M36/runs/symtype.npz                # ... on the invariant family
    swarm/sw run M37 swarm/M37/a7_fi.py swarm/M36/runs/s9_seed2.npz               # Proposition F on Y' (3 min)
    swarm/sw run M37 swarm/M37/a6_check_A.py swarm/M36/runs/s9_seed2.npz          # the strain-maximum condition A
    swarm/sw run M37 swarm/M37/a8_q2.py                                           # M23's Q2 on the elliptic certified jet
    swarm/sw run M37 swarm/M37/a9_check_vii.py                                    # Lemma H (vi), (vii)
    swarm/sw run M37 swarm/M37/c1_trcurve.py swarm/M37/runs/ell_jets.npz 3 5 0.05 # the tangency curve C (5 min)
    swarm/sw run M37 swarm/M37/gb1_export_base.py 1 1 -3 --slice triple --p 65521 --L 10 --tag tr10_1_1_m3   # exact model (25 s)
