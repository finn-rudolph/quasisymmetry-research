Last updated 2026-11-23 09:57 by S1 (Claude Opus 5.5)

# S1 result: is there physics behind the structure of the (AX) systems?

Exploration lane (brief `swarm/S1/MISSION.md`, the user's question of 11-23). Evidence words of `rules/COMMON.md`.
"Derived" below means: a hand derivation from the project's definitions whose algebra is checked by an exact sympy
script in this directory; nothing here has been refereed, so every new statement is at most CLAIM in the graph's
sense, and the physical readings layered on top are marked heuristic where they go beyond the formulas.

Files: `dictionary_check.py`, `helical_check.py`, `helical_line_check.py`, `loci_physical.py`, `ls_qa_point.py`,
`involution_planes.py` (each with its `.txt` output), `NOTES.md`.
No cluster job was submitted (none was needed); none is running.

## 0. The answer in one paragraph

The coordinates of (AX) are physics; its content is not (as far as anyone can see). The three parameters of (AX) are
exactly the first-order near-axis data of Garren-Boozer / Landreman-Sengupta theory at a stellarator-symmetric point,
in units of the axis curvature: torsion tau = g0/2 - h0 (exact), the transverse quadrupole h0, and the ellipse rotation
rate sigma' through s0 (s0 = -sigma'/(2 A) per unit arclength); the elliptic region D_ell is "real rotational transform
off the helicity", g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2, and the elongation is A^2 = g0/v0. In this language
(AX)(i) says: at the crossing the symmetry field carries the Frenet frame of the axis rigidly (sigma' = 0, a local
Mercier balance (iota - N/M)(1 + A^2) 2 pi / L = 2 A tau), which is what a helically symmetric field does. Several
loci acquire a meaning (D_ell, its two boundary faces, s0 = 0, h0 = s0, g0 = 2h0, the sign symmetry K55, the
symmetric family, the re-centring field), and the final contradiction of Theorem 1 is Ampere's law, visible already at
the jet level (axisymmetric vacuum jets at an axis point are hyperbolic). But the reason why there are no jets with s0
!= 0 at stage 10 is a counting/elimination fact with no physical mechanism behind it that I could find: it is blind to
the physically decisive distinction between elliptic and hyperbolic axes (it holds over C, generic validity
[fc3ae9bc], and in every F_p census), and none of the finer regularities of the ledger (pivots, the ratios -16, -8, -6,
8, conics, Galois orbits, S_536 monodromy, resonance sets) has a physical reading. Physics would help most not by
explaining the ledger but by supplying information that the reduction to one point throws away: periodicity along the
closed axis (Section 4, proposal P1). One physical statement does carry the mechanism: the overdetermination is the
compatibility of quasisymmetry with the current-free Maxwell equations (every genuine condition comes from the vacuum
identity Lap(B^2/2) = |grad B|^2; without force balance near-axis QS is solvable to all orders, Rodriguez-Sengupta-
Bhattacharjee 2021). The parameters, and two independent project lanes (M23's near-axis variables, M40's jet
variables), are tied together exactly by the dictionary (D7).

## 1. The dictionary

Setting (guide Sec. 5-6, M71 Lemma 3): l is the x-axis, sigma the half-turn about it, x0 = 0 the crossing of the
magnetic axis with l, normal form B(0) = e_y, u(0) = e_y, k0 = 1, a0 = 0, Hess chi(0) has only chi_xy = k0,
chi_xz = -h0, and Hess_perp psi(0) = diag(2h - 2s - g/2, -g/2) with v = g - 4h + 4s.

Derived facts behind the table (all in `dictionary_check.txt`, sympy exact, h, g, s and the free third-order data
k1, h1 symbolic):
- (D1) The field line through x0 (the axis) has curvature 1 along e_x = l and torsion **tau = g/2 - h**, independent of
  k1, h1 (exact). So g = 2(tau + h). (U22 quotes the same formula from M40's frame; this is an independent derivation.)
- (D2) In the Frenet frame (t, n, b) = (e_y, e_x, -e_z) the transverse linearisations at x0 are
  M_B = [[0, tau + h], [h - tau, 0]] = h K + tau J for B (quadrupole K plus frame rotation J), and
  **M_u = [[0, 0], [2s, 0]]** for u: the symmetry field's transverse flow, seen in the Frenet frame, is a pure shear of
  rate 2s; s = 0 iff the flow of u carries the Frenet frame rigidly, as a screw motion does (exact).
- (D3) D = M_u - M_B is the transverse part of u - B/B^2 = (grad psi x B)/B^2, the Hamiltonian flow of psi; it
  preserves Hess_perp psi and **det D = g v / 4** (exact). With psi = (iota - N/M) psi_tor / G (M26 Prop. 13; vacuum
  I = 0, G = B0 L/(2 pi) on the axis) its rotation frequency is mu = 2 pi (iota - N/M)/L (hand derivation, CLAIM).
- (D4) The flux ellipse has aspect A = a_n/a_b with A^2 = g/v; g = 2 mu A, v = 2 mu / A, s = h + (mu/2)(1/A - A)
  (exact algebra). LS19's first-order sigma equation (`refs/near_axis_quasisymmetry.tex` l. 253, vacuum) at
  sigma(phi0) = 0 then reads sigma'_l = -2 A s (exact algebra; the torsion sign convention is the one for which the
  Killing jets s = 0 have sigma' = 0, as helical symmetry requires; independently, transporting Hess_perp psi by M_u
  gives |sigma'_l| = 2 A |s| by hand).
- (D5) On s = 0: h = mu sinh(eta), tau = mu cosh(eta), A = e^eta, **mu^2 = tau^2 - h^2**, and g (g - 4h) = 4 (tau^2 -
  h^2) (exact): the classical statement that the transverse linear field-line flow h K + tau J is elliptic iff torsion
  dominates the quadrupole.
- (D6) Independent check on explicit fields (`helical_check.txt`; numerical, float64): straight-helically symmetric
  vacuum fields chi = z + (b1/k) I1(k rho) sin(th - kz) + (b2/2k) I2(2k rho) sin(2(th - kz)) (stellarator-symmetric
  about the x-axis, u = d_z + k d_th exactly, u.B = 1). At five helical magnetic axes (three elliptic, two hyperbolic,
  found as the helices through (rho0, 0, 0) on which B is parallel to u): kappa from grad F = 2 F kappa equals the
  helix curvature to 1e-10; s = 0 to 1e-16; **g/2 - h equals the helix torsion over kappa to 1e-10 (sign included)**;
  g v / 4 = tau^2 - h^2; and the field-line Poincare map over one helical period has **tr P / 2 = cos(sqrt(g v) kappa
  L / 2)** to 1e-10 on the elliptic axes (cosh on the hyperbolic ones, to 1e-6 where the integration keeps det P = 1
  to 6 digits). So sqrt(g v)/2 is, dynamically, the rotation rate of the field lines about the axis relative to the
  symmetry flow, and the sign of g v separates O-type from X-type helical axes in one and the same field. The
  identification with 2 pi (iota - N/M)/L for a toroidal QS field is then Boozer bookkeeping (M26 Prop. 13).
- (D7) Bridge to the project's own near-axis lane M23 (`swarm/M23/theorem.md` Sec. 0-1, Lemma 1, exact there; it
  uses nu = (iota0 - N) 2 pi / L, Hess Phi on the axis = [[-P, -T, kappa], [-T, P, 0], [kappa, 0, 0]] with
  P = kappa'/kappa - nu sigma, T = tau + nu A) and to M40's Lemma 1 (P'(0) = q + 4hs, kappa''/kappa = q - (g - 4h) s):
  at the crossing, M23's T = -h holds iff nu = -mu (same quantity, opposite orientation), M23's Riccati gives
  sigma'_M23 = 2 A s, and M23's P' = kappa''/kappa - nu sigma' equals M40's P'(0) identically (exact, section (6) of
  `dictionary_check.txt`). So the (AX) normal form and M23's near-axis variables are the same objects at a symmetric
  point, and two independent lanes agree through this dictionary. Credit: tau = g/2 - h is already in M40 Sec. 0
  (and M32), kappa' = -kappa s1 in M32 Lemma 2 (b), kappa''/kappa in M40 Remark 1.2; new here are A, mu (D_ell),
  sigma' <-> s, the helical family, the explicit-field checks and the bridge.

| (AX) object | physical meaning | derivation | evidence |
|---|---|---|---|
| symmetry line l | the line through the axis point along the principal normal in a stellarator-symmetric plane (phi = 0 or pi/N_fp, Z = 0: the major-radius line of the "bean"/"triangle" planes); its half-turn is stellarator symmetry | guide Sec. 5.1; grad F = 2F kappa along l | proved (project) |
| crossing x0 | a point of the magnetic axis in a symmetric plane, where the flux ellipse is aligned with (n, b) (LS19 sigma(phi0) = 0) | M26 Lemma 7; D2 | proved / derived |
| k0 = 1 | k = F'/(2F) = kappa at x0 (vacuum force balance on the axis: grad B^2/2 = B^2 kappa, i.e. B ~ 1 + kappa x, the 1/R effect); normal form = length unit is the axis curvature radius | guide Sec. 5.2 | proved (project) |
| h0 | transverse vacuum quadrupole at x0, -chi_xz: a strain field at 45 deg to the Frenet axes (the only quadrupole stellarator symmetry allows there; it rotates rather than elongates the ellipse); along l, the rate at which the direction of B turns | M71 L3; D2 | exact |
| g0 | 2 (tau + h0), tau = axis torsion at x0; also g0 = 2 mu A = -2 psi_bb, and W(x0) = 2 g0 | D1, D4, D6 | exact; numerical check on helical fields |
| v = g - 4h + 4s | 2 mu / A = -2 psi_nn | D4 | exact |
| g0 v | 4 mu^2, mu = 2 pi (iota - N/M)/(kappa L): squared relative rotational transform per curvature radius | D3, D6 | exact algebra; numerical (1e-10) on helical fields; identification with iota by Boozer bookkeeping (hand) |
| D_ell = {g s != 0, g v > 0} | elliptic axis with real iota != N/M (O-line); g v < 0 is a hyperbolic closed field line (X-line, imaginary mu); over C the two are one algebraic object | D3 | exact / CLAIM |
| g0 / v0 | A^2 = (a_n / a_b)^2, squared elongation of the flux ellipse at x0 (LS19: etabar^2/kappa^2, so the B-modulation etabar = kappa sqrt(A)) | D4 | exact |
| face g = 0 of D_ell | A -> 0: ellipse degenerate along the binormal (psi_bb = 0, W(x0) = 0: Theorem A0's case), not iota = N/M | D4 | exact |
| face v = 0 | A -> infinity: degenerate along the normal; g = v = 0 is mu = 0, iota = N/M on the axis | D4 | exact |
| s0 (strain at x0) | rate of the shear of u in the Frenet frame (M_u = [[0,0],[2s,0]]); equivalently s0 = -sigma'(phi0)/(2A) per unit length: the rotation rate of the flux ellipse relative to the Frenet frame | D2, D4 | exact algebra + LS19 |
| s0 = 0 ((AX)(i)) | u moves the Frenet frame rigidly at x0; local Mercier balance (iota - N/M)(1 + A^2) 2 pi/L = 2 A tau; locally the first-order data of a helically symmetric field | D4 | exact / CLAIM |
| strain S_u in general | S_u = (1/2) L_u g restricted to B-perp (S B = 0, tr S = 0): the rate at which the symmetry flow deforms the metric of the plane perpendicular to B, i.e. turns Larmor circles into ellipses; first-order guiding-centre motion does not see it, finite-Larmor-radius terms would | guide eq. (VB) | definition exact; GC reading heuristic |
| s0 = 0 plane: symmetric (Killing) jets | jets of straight-helically symmetric vacuum fields with a helical axis (screw Killing field; tau != 0); elliptic iff \|tau\| > \|h\| (D5) | D5; M27 Fact 1 | exact (algebra) |
| g0 = 2h0 | tau = 0 at x0 (planar crossing). On s0 = 0 these are the rotation (axisymmetric) jets, and there mu^2 = -h^2 <= 0: an axisymmetric vacuum field's closed field line is never elliptic, the jet-level form of Lemma K (Ampere: no toroidal current, no poloidal circulation) | D5 | exact |
| h0 = s0 (U10) | A = 1: circular flux surfaces at x0 (Hess_perp psi scalar) | D4 | exact |
| h0 = 0 | no quadrupole at x0; on s = 0 also A = 1 and tau = +-mu (iota from torsion alone) | D5 | exact |
| g0 = 4h0 (M78's corner) | on s = 0: tau = h, mu = 0: the parabolic boundary iota = N/M of the helical family | D5 | exact |
| sign symmetry (h,g,s) -> -(h,g,s) (K55) | mirror reflection z -> -z through the osculating plane: commutes with sigma, keeps the normal form, flips h, tau, s, mu (handedness); E is O(3)-invariant | by hand | derived (not script-checked) |
| genuine conditions [Phi]_(n-4), Phi = Lap(u.grad F) | the vacuum identity Lap(B^2/2) = \|grad B\|^2 (B^2 is subharmonic where there is no current: the identity behind the theorem that \|B\| has no interior maximum in vacuum, Earnshaw/Wing) carried along the symmetry flow, which preserves B, \|B\| and volume but not the metric; the strain enters because the identity uses the metric | guide Sec. 4.2 (Bochner, M21 Lemma A') | proved (project); physics naming standard |
| re-centring field xi = (d_z + rho) y [d23b8cb5] | moving the base point along the axis (B direction) with the frame rotation that keeps the normal form: the near-axis phi-derivative in the Frenet frame. "Stage L+1 = prolongation along xi" is the point form of near-axis evolution | M63; guide Sec. 4 | heuristic reading of a proved fact |
| stages / levels | Taylor order at a point; a near-axis order-m function of phi contributes its j-th derivative at level about m + j (Sec. 3.1) | - | heuristic |
| strain on the axis, Frenet-diagonal part s1 = n.S n | s1 = -kappa'/kappa: the logarithmic derivative of the axis curvature (zero at x0 by symmetry) | M32 Lemma 2 (b), M40 Remark 1.2 | proved (project) |
| (ii-a) first target: s0 = 0 => nr2 = 0 (q = d_x^2 u_par = 2 nr2) | on s = 0, q = kappa''/kappa: **the axis curvature is stationary to second order at the crossing** (as on a helix); in general q - (g - 4h) s = kappa''/kappa, and q + 4hs = P'(0), the rate at which the Frenet-aligned (elongating) quadrupole appears along the axis | M40 Lemma 1, Remark 1.2 | proved (project; "Fable's identification") |
| (ii-a) second target: ni2 = 0 (r = d_x^2 u_b = -2 ni2) | second radial derivative of the binormal component of u along l; no axis-geometric reading derived here (candidates: tau'' or A'' at x0) | M40 Sec. 0 | definition |
| (ii-a) as a whole, U(x0) = 2 n2 = 0, in line functions | from guide eq. (E0) with a' = v/2: Re U(x0) = 1 - h^2 - h v - k'(x0), Im U(x0) = -a''(x0) + v + 2h - h'(x0) (curvature units). So (ii-a) says: the radial curvature of ln\|B\| along the midplane line, k' = (ln b)'', and the third radial derivative of the flux there, a'' = -psi''', are fixed by first-order data, as on a helical field | E0; `helical_line_check.txt` | algebra exact; checked at 30 digits on five explicit helical axes (residuals 1e-30, terms of order 1) |
| (ii-b): s'(x0) = 0, u_0''' = 0 | second/third-order near-axis data of u along the radial line l | guide Prop. base | definition |
| line functions k, h, a, g on l | \|B\| profile along the midplane radial line, turning rate of B's direction along it, a = -dpsi/dx = tan(angle(u, B)) (relative pitch of symmetry lines and field lines), g = W/(2 k b^6) | M26 Def. linefn | definitions |
| Lemma F's singular point a = 0 | the axis, where flux coordinates are singular; indicial factors j(j-1)... are the analogue of the r^m regularity of near-axis harmonics | - | heuristic |
| helicoid fields (R*, Lemma S) | vacuum field of a straight line current plus a uniform axial field (screw-pinch-type sheared vacuum field): two commuting Killing fields, hence a function's worth of QS witnesses, and no closed axis | guide Sec. 5.6 | exact (form) |
| complex locus 4h^2 + k^2 = 0 | none found (isotropic: Lambda = k + i h with \|h\| = k/2 imaginary) | - | - |
| parameters (h,g,s) vs global quantities | iota, N/M and L enter only through mu = 2 pi (iota - N/M)/L; N/M, L, periodicity and the closedness of the axis are invisible at x0 | D3 | exact |

First test (numerical, `ls_qa_point.txt`): Landreman-Sengupta's vacuum QA design (LS19 Sec. 5.1, 2 field periods):
solving its sigma equation gives iota0 = 0.4205 (paper: 0.420), and its two symmetric crossings sit at
(h0, g0, s0) = (0.342, 0.145, 0.951) (A = 0.237, mu = 0.305) and (-2.330, 2.672, -2.754) (A = 1.655, mu = 0.807),
up to the sign symmetry; both in D_ell, with |s0| of order |h0|, far from s0 = 0. A real optimised design is
nowhere near the locus (AX)(i) allows; (AX)(i) is a statement about exact QS that approximate QS violates at O(1).

## 2. Which structural findings have a physical explanation

Explained (the formulas, Section 1): the region D_ell and its faces; s0 = 0; the plane h = s (one of U10's three
roles: circular section); g = 2h (zero torsion); the sign symmetry K55 (parity); why symmetric jets with an elliptic
axis are helical, never axisymmetric (Ampere at the jet level); the scope g (g - 4h) > 0 of (ii) (|tau| > |h| on the
helical family); the re-centring field as near-axis transport; the endgame of Theorem 1 (Lemma K is Ampere's law plus
the fact that a screw motion has no closed orbits).

Might have one (heuristic leads, untested):
- U10 (h = s three times): at A = 1 the flux form is Euclidean-isotropic, so the flux rotation D is a Euclidean
  rotation and commutes with the transverse Laplacian and with every constant-coefficient operator in the transverse
  plane; a second grading coincides with the first, which is the kind of coincidence that breaks finite generation
  (X39) and drops degrees (M31). Test in Section 4, P4.
- U22: v_s1 + v_ni2 = 1 + h^2 - 2hg + g^2/2 = kappa^2 - h^2 + 2 tau^2 = kappa^2 + tau^2 + mu^2 on the symmetric
  family: a sum of squared rotation rates (curvature, torsion, relative transform). Also v_nr2 = (g - 4h)/2 = tau - h.
  Suggestive; no derivation.
- U2 / "why stage 10": the Garren-Boozer count and the point count have the same slope (Section 3.1): a per-order
  deficit growing by one per order. This restates M64's count in physical terms; it does not say why stage 10 is
  empty (K7, K71).
- U15: the two real non-rigid curves on h = 1 end at s -> 0 at g = 20.16 (tau = 9.1, deep in the elliptic sector) and
  g = 3.91, just inside the parabolic line g = 4h (mu -> 0, iota -> N/M); the curve that crosses v = 0 into g v < 0
  "without change" is one more sign that the structure ignores ellipticity.
- U10 and U13/U18, M75: M23's first-order system in the Bishop frame (Lemma 1 (iii): K' = -Gamma conj(K) - i nu M,
  M' = Gamma conj(M) - i nu K, Re(K conj M) = 1, K the curvature vector, M the flux-ellipse vector x1c) has the
  involution K <-> M, Gamma -> -Gamma. At the crossing (by hand from D4 and D7: kappa -> 1/kappa in M23's units
  etabar = 1, so A -> 1/A, T -> -T, nu fixed) it acts as iota_1: (h, g, s) -> (1/A) (-h, v, -s), v = g - 4h + 4s,
  1/A = sqrt(v/g): projectively (h : g : s) -> (-h : v : -s). So it can only be compared with homogeneous loci: it
  swaps the two faces g = 0 and v = 0 of D_ell, keeps D_ell, s = 0 and every plane through 0 in (h, s) alone (h = s
  of U10, h = 0, M31's 2h + s, X39's transfer plane 5h + 4s, the guard h + 2s), and on s = 0 maps g/h = c to 4 - c
  (eta -> -eta in D5).
  It is a symmetry of first-order near-axis data only (curvature enters |B| at first order and breaks it at higher
  orders). The loci that involve g mostly do not respect it: it pairs g = 8h (on the U13 cone) with g = -4h (M75's
  cylinder r + 4 = 0), but the partners of -16, -8, -6 (20, 12, 10) appear nowhere in the records I searched.
  Heuristic lead for U10: at A = 1 the first-order data are self-dual (curvature vector and flux-ellipse vector
  interchangeable, flux rotation Euclidean), a natural place for degree drops and for a failure of finite generation
  over Euclidean constant-coefficient operators.
  **Test run (`involution_planes.py`, `.txt`; CLAIM, 6 random points per plane mod 65521, M68's tool and protocol):
  iota_1 is not a symmetry of the stage-9 escape locus D.** The iota_1-images of D's four planes that involve g
  (4h + 5g -> -24h + 5g + 20s, g = 2h -> -2h + g + 4s, 5g = 12h -> -8h + 5g + 20s, 5g = 12s -> -20h + 5g + 32s) have
  vdim 536 at 6 of 6 points (not in D), while the invariant control h = s gives 535 at 6 of 6. So the first-order
  involution does not organise D; it remains at most a symmetry of the first-order data. One coincidence: iota_1's
  projective fixed plane g = 2h - 2s (tau = -s; there A^2 = -1) is M46's boundary minor 2h - g - 2s (not in D, vdim 536).

No physical explanation found (`loci_physical.txt` maps each locus into (tau, h, s) and, on s = 0, into (mu, A)):
- the ratios g0/h0 = -16, -8, -6, 8 (tau/h = -9, -5, -4, 3; on s = 0 elongations A^2 = 4/5, 2/3, 3/5, 2, all in the
  elliptic sector): they are pivots and guards of particular eliminations (M64: pivots are 2-jet block entries), with
  no physical role I can find; 4h + 5g = 0, 5g = 12h, 5g = 12s, 2h + s, 5h + 4s, h + 2s likewise;
- the conics U13 (an artefact, M69) and U24 (72 tau^2 + 84 tau h + 28 h^2 = kappa^2; on s = 0
  mu^2 (46 A^4 + 22 A^2 + 4) = A^2): nothing;
- U3, U5, U8, U11, U12, U14, U16, U17 (lambda = eta + 2 sigma is the symmetric part of M_B + 2 M_u, a combination with
  no meaning I know), U19-U21, U23: algebraic structure of eliminations and covers;
- the stage-10 "resonances" of X41/M77 (first-order strain-carrying deformations of the helical family): they cannot be
  physical rational-surface resonances, because at one point iota is a free real number mu with no periodicity; the
  1612-point Galois orbit and the S_536 monodromy say there is no hidden algebraic structure, and (heuristically) no
  hidden conserved quantity that would split the covers;
- E_T (the container of (i)'s failures): by M40 Lemma 1, v(y) = (P'(0), s1'(0)) = (rate of the elongating quadrupole
  along the axis, -kappa''/kappa); E_T is where this physical velocity along the axis is tangent to the odd part of the
  stage-9 variety ("the crossing jet can be slid along the axis to first order"). That is a reading of the definition,
  not an explanation; nothing physical singles out E_T's points (the certified real point (1, 2.988, 1.154) has
  A = 0.91, mu = 1.64, tau = 0.49: unremarkable).

Physical quantities: torsion, elongation, relative rotational transform and the ellipse rotation sigma' are singled out
(Section 1). The mirror ratio is not: |B| is constant along the axis for QS, and at first order the |B| modulation on
the surfaces is fixed by curvature and elongation (etabar = kappa sqrt(A)). Global quantities (iota itself, the
helicity N/M, the axis length) cannot be functions of the jet; they appear only in the one combination mu, which is
why a reading like "(AX)(i) fails at rational iota" cannot even be formulated at one point.

## 3. Mechanisms, counts, and sub-question 3 ("just mathematics?")

### 3.1 The Garren-Boozer count and the point count (heuristic)
P2 measured the near-axis QS cokernel with the axis free (with pressure, axisymmetric seeds): cumulative function
balances +1, -1, -4, -8 at near-axis orders 2..5, per-order net 1 - m for m >= 3 (`swarm/P2/near_axis2.md` Sec. 1).
The point count (guide Sec. 4.2): p(n) = (n + 5) - C(n-2, 2) new coordinates minus conditions at level n, with
p(n) - p(n-1) = 4 - n. A function of phi at near-axis order m contributes one coordinate per level from about m on, so
the second differences of the point count should be the per-order function balances: 4 - n against 1 - m, the same
slope (one more net equation per order), with level n matching near-axis order n - 3 (p(n) = F(n-3) + 6 for n = 5..9,
F extrapolated linearly beyond order 5). The offset is not derived (vacuum vs pressure, gauge, chi vs position
vector). Reading: the stage-10 overdetermination is Garren-Boozer's third-order overdetermination seen at one point,
where it needs about seven more orders because a point carries no periodicity and the free data of the low orders
(axis shape, Cauchy data) must first be used up. This explains why the deciding stage is high, not why it is empty.

### 3.2 Physics arguments and where they act
- Ampere's law / Grad-Shafranov maximum principle: acts in Lemma K (the end of Theorem 1) and, at the jet level, on
  the plane tau = 0 of the symmetric family (D5). For an elliptic axis Lemma K is even pointwise: a Killing witness
  with a closed orbit is a rotation, so tau = 0 and s = 0 at x0, hence g v = -4 h^2 <= 0 (exact by D5), contradicting
  g v > 0; this is Lap* psi = 0 at a critical point (psi_RR + psi_ZZ = 0, a saddle). The maximum principle is needed
  only for degenerate (strict-extremum) axes. It says nothing about non-symmetric jets.
- Subharmonicity of B^2 in vacuum (Lap B^2/2 = |grad B|^2, Earnshaw/Wing): this is where every genuine condition comes
  from (dictionary). It is also the positivity that kills the complex exceptions of the degenerate statements (R*),
  (S0) (isotropic points, guide Sec. 6.2, Example ex:complex: B.B = 1 with Hess chi != 0 over C). Physics therefore
  supplies a positivity exactly where the counts are balanced (W = 0 strata); (AX)(i) has excess and does not seem to
  need it (3.3).
- Topology (a screw motion has no closed orbits): Lemma K's helical case. Not visible at a point.
- Garren-Boozer overdetermination: the count behind U2 (3.1); no decision.
- Quasisymmetry as a symmetry of first-order guiding-centre motion (BKM, `refs/quasisymmetry_mathematics.tex` l. 124,
  1182): a QS field is a symmetry of an approximate dynamics, while exact Lorentz dynamics only has isometric
  symmetries; the strain is exactly what an exact symmetry would have to kill (it deforms Larmor circles). This is the
  physicist's reason to expect rigidity (no conservation law protects QS), and Theorem 1 can be read as "a first-order
  guiding-centre symmetry of a stellarator-symmetric vacuum field with an elliptic axis is an isometry". Heuristic; it
  does not act on any specific ledger entry.
- Hidden symmetry of every equilibrium (`refs/generalized_grad_shafranov.tex` l. 326): in vacuum the circle action
  exists for every nested-torus field; QS asks that it also preserve |B|; no leverage on (AX) found.
- Where the overdetermination comes from (literature, CLAIM from the abstract only): Rodriguez, Sengupta and
  Bhattacharjee, "Weakly quasisymmetric near-axis solutions to all orders" (arXiv:2110.13703, not in `refs/`) solve
  the near-axis QS equations to every order when force balance is dropped. In the project's terms the genuine
  conditions come from Bochner's identity, which uses curl B = 0 (dictionary). Both say: the overdetermination is the
  compatibility of quasisymmetry with the current-free Maxwell equations (with pressure, with force balance). This is
  the one place where "governed by Maxwell's equations" is literally the mechanism: drop it and the obstruction goes.
  The same paper suggests the near-axis series diverges beyond low order (via Rodriguez 2022); that concerns
  existence, not the necessary conditions P1 would use.
- Grad's conjecture and near-symmetry rigidity (X15, X18): the symmetric family at axis points in D_ell is the helical
  family; X15's rigidity is the statement that helically symmetric vacuum jets admit no QS deformation with strain.
  I know no physical argument for that; Plunk-Helander's weakly non-axisymmetric expansion (not in `refs/`) is the
  physics analogue and would be the place to look.

### 3.3 Sub-question 3: where physics is kept and where it is lost
Chain field -> Theorem 1 -> (AX) -> polynomial systems:
- Kept, exactly: the field equations (the systems are the Taylor coefficients of div, curl, [u, B], u.B = 1); the first
  order near-axis data as the parameters (Section 1); the elliptic/hyperbolic distinction as the sign of g v; parity
  (stellarator symmetry and the mirror K55); the near-axis transport as the re-centring field.
- Lost at the reduction to one point: periodicity along the axis (the sigma equation's periodic solution that fixes
  iota; the Fredholm conditions behind Garren-Boozer's third order); the integers N, M and the length L (only mu
  survives); nested tori beyond "the Hessian at x0 is definite"; the closed axis (used again only in Lemma K).
- Lost at the complexification: the elliptic/hyperbolic distinction (mu^2 of either sign) and every positivity.
  The evidence says (AX)(i) does not need them: generic validity holds for all complex parameters off Z
  [fc3ae9bc], so real hyperbolic points off Z are excluded exactly like elliptic ones; the F_p censuses see no
  exceptional point at all [M41, 09dced9c] (they cannot distinguish the two kinds); E_T(R) and the real non-rigid
  curves cross v = 0 unchanged (K66, U15). The scope D_ell is a physical restriction of the question, not an ingredient of the answer.
- Benign: the normal form (k0 = 1 is the curvature length; the rotation about l; the scaling of u), the choice of
  Cartesian coordinates.
So: (AX) is a physical question in physical coordinates whose answer, as far as it is known, comes from algebraic
overdetermination, not from a physical principle. Equivalent physical formulation of (AX)(i): "at a crossing of an
elliptic axis with a symmetry line, every real stage-10 jet of an exactly QS vacuum field has sigma'(phi0) = 0", i.e.
the local Mercier balance of Section 1, i.e. the symmetry flow carries the Frenet frame rigidly there (exact
equivalence through the dictionary, given LS19's first-order theory). A stronger, physically natural formulation uses
the whole axis (P1).

## 4. Would a physics perspective help? Proposals

- **P1 (most promising; plan, about one day, M23's exact engine or P2's numerical one).** Near-axis form with
  periodicity. M23 already reduced vacuum third order to an explicit flow of y = (kappa, kappa', P, P', P'', T, T') on
  the hypersurface Xi-hat = 0, left open whether it has a periodic orbit, and noted that stellarator-symmetric points
  reduce the state to (kappa, P', T) with 6 constants. Physically, stellarator symmetry makes this flow reversible
  (s -> -s; kappa, P', T even; kappa', P, P'', T' odd), and a stellarator-symmetric axis is a symmetric periodic orbit:
  it meets Fix(R) = {kappa' = P = P'' = T' = 0} twice per field period. That is the classical shooting problem of
  reversible dynamics (from Fix(R) back to Fix(R), plus the closure of the curve in space), with an exact count of
  unknowns against conditions to be done; in M23's variables (AX)(i) and the (ii-a) first target say sigma'(phi0) = 0
  and kappa''(phi0) = 0 on Fix(R) (D7). Original plan text, still valid:
  vacuum, stellarator-symmetric, axis free, Garren-Boozer orders 3-5 with periodic phi-dependence; question: does the
  periodic tower force sigma'(phi0) = 0 (equivalently s = 0) at the symmetric points, and at which order? Theorem 1
  already assumes nested tori around the whole closed axis, so information along the axis is legitimate. If an order
  << 10 suffices, periodicity is the physical resource the point approach discards; if not, the point approach loses
  nothing essential. First step: P2's `nae.py`/`p5ax.py` in vacuum (I2 = p2 = 0) on non-axisymmetric seeds (vacuum
  QS has no axisymmetric seed, D5), rank of the QS cokernel restricted to stellarator-symmetric data, then add
  sigma'(0) as an extra unknown and test whether it lies in the cokernel's annihilator. Related prior work: X30, X35
  (mode-2 deformations obstructed at second order), M23, X31 (with pressure, third order passed, fifth failed).
  Why vacuum is special here: with pressure the axisymmetric family satisfies every order, so overdetermination need
  not mean inconsistency; in vacuum no Killing-symmetric field has a closed elliptic axis (D5: rotation jets are
  hyperbolic, screw orbits do not close), so nothing forces the vacuum tower with a closed axis to stay consistent,
  and it may be outright inconsistent at a low order for every closed axis (stellarator-symmetric or not). That
  would be a near-axis nonexistence theorem for regular elliptic axes (every analytic solution with a regular axis
  solves the tower to all orders, `swarm/P2/nae.py` header). The guide lists this as open ("in vacuum this is open",
  Sec. 2.3).
- **P2 (cheap, done).** Physical coordinates (tau, h, s) or, on D_ell, (mu, A, h) with g = 2 mu A, v = 2 mu / A: a
  2:1 rational parametrisation of D_ell by {mu A != 0} (`loci_physical.py`). Useful for describing loci and for
  choosing physically meaningful slices or boxes (I29), not for Groebner work (it is not a real chart in any useful
  sense: complex (mu, A) cover the hyperbolic region too).
- **P3 (half a day, plan).** The symmetric family in closed form: helically symmetric vacuum fields near a helical
  axis in near-axis form are constant-coefficient in the helix's Frenet frame; their full jets at the crossing (the
  "backgrounds" a2, ..., a7 of X41/M75) as amplitudes of helical harmonics. Then read Gamma11, Sigma10 and U22-U24 in
  those amplitudes. Test: express M75's a2..a5 for one helical vacuum field computed independently (Bessel harmonics)
  and compare with qexp's background parametrisation.
- **P4 (hours, plan; tests the U10 lead; weakened).** At A = 1 the flux rotation is Euclidean and the first-order data
  are fixed by M23's involution up to sign. The cheap half was run: iota_1 does not preserve D (Sec. 2), so U10 is not
  explained by that involution. Still open: whether X39's failure of finite generation on h = s disappears if the
  constant-coefficient operators are replaced by the ones adapted to Q (the A-scaled transverse Laplacian
  x_n -> A^(1/2) x_n). Low priority.
- **P5 (no cost).** Report sigma' alongside s in all future (AX) discussions: "(AX)(i) = sigma'(phi0) = 0" is a
  sentence a near-axis physicist can check against their own codes (pyQSC-type first-order solvers give sigma'(0)
  directly; `ls_qa_point.py` is a 100-line version).
- Not promising: a reduced two-parameter model field that shows the obstruction by hand. The first-order data at the
  crossing are exactly (h, g, s), and the obstruction sits at stage 10; every closed-form model I can think of with a
  physical origin (helical fields) lies on s = 0 and satisfies everything.

## 5. What this says about the structure (heuristic unless marked)

- The parameter space of (AX) is the space of first-order near-axis states at a symmetric point (exact dictionary).
  (AX)(i) is a first-order near-axis statement (sigma' = 0) forced by tenth-order data; (ii-a) and (ii-b) are second
  and third-order statements about the symmetry field along the radial symmetry line.
- The obstruction does not use reality or the elliptic/hyperbolic distinction: it is complex-algebraic (evidence
  cited in 3.3). Physics fixes which question is asked (vacuum, stellarator symmetry, elliptic axis, the scope D_ell),
  not why the answer is "no jet".
- The structure seen by the lanes is mostly the structure of eliminations and covers, not of fields: of all named loci
  only those built from tau, A, mu, sigma' have a meaning; the guard ratios and conics do not.
- The point formulation pays for its finiteness with the loss of periodicity; Garren-Boozer's count suggests that this
  is why the deciding stage is 10 rather than 3.

## 6. New ideas, and observations not explained

Ideas (for the round's IDEAS.md): I-S1a = P1 (near-axis (AX)(i) with periodicity); I-S1b = P3 (helical family in
closed form as the backgrounds); I-S1c = P4 (U10 as a coincidence of gradings at A = 1); I-S1d: report sigma' with s.

Observations not explained:
- O1. U22's combination equals kappa^2 + tau^2 + mu^2 on the symmetric family (sum of squared rotation rates).
- O2. The special guard ratios are, on s = 0, elongations A^2 in {3/5, 2/3, 4/5, 2} (and 1/2 for M75's g = -4h): all
  of the form p A^2 - q with small p, q; no physical meaning found.
- O3. The first-order involution iota_1 (M23's K <-> M) pairs g = 8h with g = -4h (both special in U13/M75); the
  partners of -16, -8, -6 do not appear in the records; all (h, s)-planes of the ledger are iota_1-invariant (trivially);
  its fixed plane g = 2h - 2s is one of M46's boundary minors. It is not a symmetry of D (test above).
- O4. U15's second real non-rigid curve ends near the parabolic line g = 4h (iota -> N/M on the helical family).

## 7. Runs, cluster, what failed

- Local runs: `dictionary_check.py` (seconds), `loci_physical.py` (seconds), `ls_qa_point.py` (seconds); outputs
  committed as `.txt`. A first version of `dictionary_check.py` with symbolic square roots ran > 2 min and was killed
  (my process); the committed version truncates series.
- Cluster: none submitted, none running.
- `helical_line_check.py` (seconds, mpmath 30 digits): a'(x0) = v/2 and the line-function form of U(x0) vanish on
  the five explicit helical axes (elliptic and hyperbolic) to 1e-30; output `helical_line_check.txt`.
- `involution_planes.py` (about a minute, msolve through M68's `m68lib`, 48 stage-9 fibres mod 65521): iota_1 is not
  a symmetry of D (Sec. 2); output `involution_planes.txt`.
- `helical_check.py` (about a minute): the rotation-rate meaning of sqrt(g v)/2 checked by field-line tracing on
  explicit helical vacuum fields (D6). The step from that rate to 2 pi (iota - N/M)/L on a toroidal QS field remains
  a hand derivation (Boozer bookkeeping).
- Not done: a geometric reading of the (ii-a) second target ni2 (a 4-jet computation in the style of M40's
  `x1_velocity_check.py`, about 1 h); the literature on weakly non-symmetric QS expansions (Plunk-Helander; not in
  `refs/`); the prior-art check was limited to one web search (near-axis third order), which found
  arXiv:2110.13703 (Sec. 3.2).

## 8. Next steps

1. Referee check of D1-D7 (the dictionary): rerun `dictionary_check.py` and `helical_check.py`, re-derive D3's
   Boozer normalisation from M26 Prop. 13 and the involution iota_1 from M23 Lemma 1 (iii) (about 30-45 min, Opus).
   Cheap, and it makes the physical vocabulary safe to use in the guide and in briefs.
2. P1 (vacuum near-axis third order with periodicity, as a reversible shooting problem on M23's flow): one
   exploration lane, about one day, local cores, M23's exact engine (`swarm/M23/engine3.py`, `xi.py`) for the flow and
   P2's numerical engine for orders 4-5; first deliverable the exact count for symmetric periodic orbits and whether
   sigma'(phi0) is constrained on Fix(R). It is M23's open question with the symmetry made explicit.
3. The geometric reading of ni2 (1 h, local), only if (ii-a)'s second target matters again.
4. P3 and P4 only if P1 or the ledger work needs them (half a day each).
5. Put the dictionary table (Section 1) into `reports/guide.tex` Sec. 6 next to Statement AX, so that the parameters
   are read physically by every lane (orchestrator's decision).
