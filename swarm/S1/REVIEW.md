Last updated 2026-11-23 10:30 by the referee of S1 (Claude Opus 5.5)

# Referee report: S1 (is there physics behind the structure of the (AX) systems?)

Exploration lane (brief `MISSION.md`, the user's question of 11-23; no prior-art check, no bulletin). Read:
`MISSION.md`, `result.md`, `NOTES.md`, all six scripts and logs; against `swarm/M71/theorem.md` Sec. 3 (Lemma 3),
`swarm/M27/theorem.md` Sec. 1-3, `swarm/M40/theorem.md` Sec. 0-1 and its REVIEW, `swarm/M32/theorem.md` Sec. 2 and
`swarm/ORCH/referee_round3.md` (M32, M23), `swarm/M23/theorem.md` Sec. 0-1, 3, 8, `swarm/M26/stellarator_vacuum.tex`
(Prop. boozer, Remark boozer), `refs/near_axis_quasisymmetry.tex` l. 240-262, guide Sec. 4.2, the facts 6394de0d,
73f54d5f, c288533e, `rounds/R10/IDEAS.md` (U2, U10, U13, U15, U22-U25). A read-only search of the near-axis lanes for
P1 (M23, M28, X8, X28, X30, X31, X35, P2, M32, M37) was delegated; its findings that this report uses were checked in
the files named.

Reruns (scratch copies, `taskset -c 12-15`, 3 GB): `dictionary_check.py` 3 s, `loci_physical.py` < 1 s,
`ls_qa_point.py` 9 s, `helical_line_check.py` 3 s, `helical_check.py` 7 s, `involution_planes.py` 15 s (msolve, run
in place because it imports M68's `m68lib`): all six outputs identical to the committed `.txt`.
Independent engine: `review/indep_dictionary.py` (log `review/indep_dictionary.txt`, 4 s). It uses no formula of
M71 Lemma 3 or of S1: the general sigma-odd harmonic cubic chi and the general degree-2 field u of B's parity, normal
form B(0) = u(0) = e_y, chi_xy(0) = 1, the 13 equations of level <= 3 solved (they also fix one cubic coefficient of
chi: a0 = 0 means G_y(0) = 0); h, g, s from their definitions (h = -chi_xz, g = W/(2k b^6), s = b S_u(e_x, e_par x
e_x)); the field line by Picard iteration, its frame from the series (no Frenet-Serret formula); psi by integrating
B x u (curl(B x u) = O(|x|^2) checked); Q(l) along the field line. It reproduces M71 Lemma 3 (c) (r, t) on the way.

## Verdicts

Grades as in `rules/COMMON.md`. "Identity" = holds for every jet (or field) in the stated class; "interpretation" = a
physical reading that needs more than the jet.

1. **D1: k0 = kappa and tau = g0/2 - h0** (curvature and torsion of the field line through the crossing, which is the
   magnetic axis to the jet's order). Identity. **ACCEPTED (exact).** Independent engine: curvature 1, torsion
   (g - 2h)/2 with no free parameter left in it. k0 = kappa is the project's own (guide Sec. 5.2: grad F = 2F kappa n
   on a field line of a vacuum field at a point of l). Not new: tau = g/2 - h is M40 Lemma 1 (ACCEPTED, `swarm/M40/
   REVIEW.md` verdict 1) and M32 Sec. 2; S1 says so for M40. Structural remark (referee): (M_u)_nb = 0 below is
   exactly "u preserves the first-order |B| variation kappa xi_n", which is how M40 derives the torsion.
2. **D2: s0 is the shear of u's transverse flow in the Frenet frame**: M_B = h K + tau J, M_u = [[0, 0], [2s, 0]]
   (moving frame (n, b) = (e_x, -e_z); K, J as in fact 2126543d). Identity. **ACCEPTED (exact)**, reproduced by the
   independent engine (frame rotation from n'(0), b'(0) of the series). "s0 = 0 iff the flow of u carries the Frenet
   frame rigidly to first order" is correct; the reading "the strain deforms Larmor circles" (table row "strain S_u")
   is heuristic, as S1 marks it.
3. **D3/D4 algebra: Q = Hess_perp psi = diag(-v/2, -g/2), D = M_u - M_B = J Q, det Q = g v/4, A^2 = g/v.** Identity.
   **ACCEPTED (exact).** Q is already in M65/M32; D = J Q (the linearisation of grad psi x B/|B|^2 = u - B/|B|^2) is
   the clean form of S1's "D preserves Q". A = a_n/a_b is the ratio of the n- to the b-semi-axis of the flux ellipse
   (an elongation only when A > 1; for A < 1 the elongation is 1/A).
4. **(AX)(i) "is" sigma'(phi0) = 0 (D4).** Statement as S1 gives it: s0 = -sigma'/(2A), so (AX)(i) reads
   sigma'(phi0) = 0. **ACCEPTED as an exact identity, with a corrected sign and a precise scope:**
   - What holds (independent engine, (b), (d)): for every real jet of stage >= 3 at an axis-type crossing that
     satisfies the level <= 3 equations, with Q(l) the transverse Hessian of psi in the Frenet frame along the field
     line through x0, dQ_nb/dl(x0) = g s and Q_nb(x0) = 0. Where g v > 0 put sigma := Q_nb/sqrt(det Q); then
     sigma(x0) = 0 and **sigma'(x0) = 2 A s0** (curvature units, per unit arclength). The same follows from Q's
     transport law Q' = -(M^T Q + Q M) for M = M_B and for M = M_u (both checked), and from M40's ACCEPTED
     (P + s1)'(0) = g s with P + s1 = -nu sigma (M23 Lemma 1, M32 Lemma 2 (b)).
   - Sense of "equivalent": on D_ell (g0 v0 > 0, so 0 < A < infinity) the sets {real stage-L jets with s0 != 0} and
     {real stage-L jets with sigma'(x0) != 0} coincide for every L >= 3. So "(AX)(i) on D_ell" and "every real
     stage-10 jet over D_ell has sigma'(x0) = 0" are the same statement in other coordinates: a renaming of the
     conclusion, not a reformulation with new content or a new handle. Off D_ell (g v <= 0; Theorem A needs those
     too) sigma has no meaning.
   - Order: the identity uses only stage-3 data (chi to degree 3, u to degree 2, level <= 3 equations). In near-axis
     terms the conclusion is first order in r and first order along the axis; the content of (AX)(i) is that the
     conditions of stage 10 force this first-order quantity to vanish. For a field with a first-order near-axis
     expansion, sigma is Landreman-Sengupta's sigma (M32 Sec. 2; M23 Lemma 1); the identity itself needs no
     expansion (S1's "given LS19's first-order theory" is not needed).
   - Sign: sigma' = +2 A s0 in the orientation of M23, M32 and LS19 with s_psi s_G = +1 (S1's own D7 gets
     sigma'_M23 = 2As); S1's -2As0 is the opposite orientation (Errors 2).
   - Not new: M32 `theorem.md` Sec. 2 (round 3; "Near-axis dictionary: accepted in outline", "The intrinsic form ...
     ACCEPTED", `swarm/ORCH/referee_round3.md`, M32) states s = s2 = sigma'/(2 etabar^2) and "(AX)(i): s(x0) = 0 <=>
     sigma'(x0) = 0 <=> tau = -(nu/2)(e + 1/e)" (Errors 1). New in S1: the derivation from the jet alone, which makes
     the identity exact for every jet instead of "for fields that admit the first-order expansion".
5. **mu = 2 pi (iota - N/M)/(kappa L), g0 v0 = 4 mu^2; D_ell = real iota != N/M (D3 physics).**
   - Bare jet (identity): mu := sign(g) sqrt(g v)/2 is the rotation rate of the linearised flow of u - B/|B|^2
     about the field line through x0 (eigenvalues +-i sqrt(det Q) of D = J Q), per curvature length. A jet at one
     point contains no iota, N, M or L; for a bare jet the reading as a rotational transform is an interpretation.
   - Jet of a Boozer-quasisymmetric vacuum field with nested tori around a regular closed axis (fact 5cedd853):
     identity at every crossing, by the referee's hand derivation: M26 Remark boozer (iii) gives Hess_perp psi =
     ((iota(0) M - N)/(M G0)) Hess_perp psi_t for the normalised witness; det Hess_perp psi_t = B0^2 on a regular
     axis (the flux through the ellipse {psi_t <= c} is 2 pi c, its area 2 pi c/sqrt(det)); G0 = B0 L/(2 pi) in vacuum
     (|B| = B0 on the axis, dl/dphi = G0/B0); the normal form sets B0 = 1 and scales Hess psi by 1/kappa. So
     g0 v0 = 4 (2 pi (iota(0) - N/M)/(kappa L))^2. **There is no conflict between "iota is global" and "the jet lives
     at one point"**: the global constants enter the local Hessian, pointwise at every axis point; one consequence is
     that g0 v0 kappa(x0)^2 is the same at every crossing. What the jet cannot do is separate iota, N/M and L, and a
     jet in D_ell need not come from any global field. Cross-checks: M32 Sec. 2 (nu etabar^2 = -g/2, nu/etabar^2 =
     -v/2, so nu^2 = g v/4) and M23 Lemma 1 with T = -h (nu = -mu; S1's D7 and the independent engine (e)).
     **Accepted in outline** (hand derivation; Boozer coordinates regular at the axis are a hypothesis, not part of
     Theorem 1's statement).
   - Further precisions: kappa(x0) != 0 forces M = 1 (the first-order |B| variation is a multiple of kappa cos theta
     and must be a function of M theta - N phi), so N/M = N, as in LS19. Sign: with M23/LS orientation nu =
     2 pi (iota - N)/L = -mu kappa, i.e. S1's mu has the opposite sign (harmless where squared; Errors 2). For such
     fields g0 v0 >= 0 always, g0 v0 > 0 iff iota(0) != N (M26 Remark boozer (iii) says this qualitatively), and
     g0 v0 = 0 forces g0 = v0 = 0 (Q is a multiple of a definite form): g v < 0 and the single faces g = 0, v = 0 are
     never jets of such fields (Errors 3).
6. **"Local Mercier balance".** At a point with sigma = 0 LS19's vacuum sigma equation is, in jet variables, the
   identity mu (1 + A^2) - 2 A tau = 2 A s0 (independent engine (e)): every jet satisfies it, so at one point the
   sigma equation constrains nothing; its content is periodicity. With verdict 5, sigma'(phi0) = 0 reads
   2 pi (iota - N)/(kappa L) = -tau 2A/(1 + A^2) = -tau/cosh(eta) (A = e^eta, LS orientation, s_psi = 1): the
   integrand of Mercier's vacuum on-axis formula for a section that does not rotate against the Frenet frame takes
   its mean value at x0. **ACCEPTED as an identity plus a reading valid for the fields of verdict 5**; S1's sign
   ((iota - N/M)(1 + A^2) 2 pi/L = 2 A tau) is the opposite orientation. Not new: M32 Sec. 2 names it Mercier's formula.
7. **D5 and the symmetric family.** (a) On s = 0: h = mu sinh(eta), tau = mu cosh(eta), mu^2 = tau^2 - h^2,
   g (g - 4h) = 4 (tau^2 - h^2): **ACCEPTED (exact)**. (b) "The symmetric jets in D_ell are jets of helically
   symmetric fields": **ACCEPTED (proved)** with "symmetric" = with a Killing witness (X41's L): the axis is an orbit
   of the Killing field (u parallel to B there, u != 0); a Euclidean Killing field is a rotation, a translation or a
   screw; kappa != 0 excludes the translation, and on a rotation orbit tau = 0, i.e. g = 2h and g v = -4 h^2 < 0
   (g != 0 forces h != 0), so on D_ell the field is a proper screw with |tau| > |h|. Not every jet over s0 = 0 is
   symmetric (Errors 4). (c) "The axisymmetric jets are always hyperbolic": **ACCEPTED (exact)**, g v = -4 h^2 < 0;
   the physical counterpart (a vacuum axisymmetric field has no elliptic magnetic axis, Delta* psi = 0) is standard.
   (d) Sec. 3.2's remark that for an elliptic axis Lemma K follows pointwise (a Killing witness with a closed orbit
   is a rotation, so at x0 tau = s = 0 and g v = -4 h^2 <= 0, against g v > 0): **ACCEPTED (proved)**; a
   simplification of an ACCEPTED lemma, not a new result. Calling it "Ampere's law at the jet level" is a reading.
8. **D6, explicit helical fields (`helical_check.py`), and (ii-a) in line functions (`helical_line_check.py`).**
   Reproduced. Read the code: (h, g, s) from Hess chi and Hess psi of exact Bessel-harmonic fields with the exact
   Killing witness, torsion from the helix, Poincare map over one helical period in the lab frame (the screw over
   one period is a pure translation, so this is the relative map). Torsion g/2 - h agrees to 1e-10 on five axes;
   tr P/2 = cos(sqrt(g v) kappa L/2) to 1e-10 on the three elliptic axes (cosh on the hyperbolic ones, to about 1e-6
   because det P drifts to 0.79 on one). **Numerical (float64), accepted as a consistency check; scope s = 0 only**
   (no explicit field with s != 0 exists, which is why the independent engine works on jets). The line-function
   form of U(x0) (Re U = 1 - h^2 - h v - k', Im U = -a'' + v + 2h - h') follows from M27's U and (E0) with
   a' = v/2 (checked by hand); 30-digit agreement on the same axes: **ACCEPTED (algebra exact; check numerical)**.
   The readings of k' and a'' are restatements of definitions.
9. **D7, bridge to M23 and M40.** T = -h, nu = -mu, sigma'_M23 = 2As, M23's P' = kappa''/kappa - nu sigma' equals
   M40's P'(0) = q + 4hs with M40's kappa''/kappa (Remark 1.2, accepted in outline there). **ACCEPTED (exact)**;
   reproduced by S1's script (6) and the independent engine (e). Content overlaps M32 Sec. 2 (T = -h, nu etabar^2 =
   -g/2); the consistency with M40's P'(0) is S1's.
10. **The loci table and the sign symmetry.** The translations of the loci into (tau, h, s) and, on s = 0, into
    (mu, A) (`loci_physical.txt`) are right: spot-checked by hand (faces, h = s <=> A = 1, g = 2h <=> tau = 0,
    g = 4h on s = 0 <=> mu = 0, the guard ratios g/h = -16, -8, -6, 8, -4 <=> A^2 = 4/5, 2/3, 3/5, 2, 1/2 via
    g/h = 4A^2/(A^2 - 1), U24's conic as 72 tau^2 + 84 tau h + 28 h^2 = 1 and mu^2 (46A^4 + 22A^2 + 4) = A^2 on
    s = 0, U22's 1 + h^2 - 2hg + g^2/2 = 1 + 2 tau^2 - h^2 = kappa^2 + tau^2 + mu^2 on s = 0, the point (1, 2.988,
    1.154) at A = 0.91, mu = 1.64, tau = 0.49). **ACCEPTED (exact algebra)**, except the face g = 0 (Errors 3) and the
    row "s0 = 0 plane" (Errors 4). The sign symmetry K55 (h, g, s) -> -(h, g, s) is the reflection z -> -z through
    the osculating plane at the crossing: **ACCEPTED (exact)**: S1 by hand; the independent engine (f) checks that
    it keeps sigma-oddness, the normal form and the level <= 3 equations and negates (h, g, s); being an isometry it
    maps the conditions of every stage and every engine to themselves. A new explanation of a recorded regularity.
11. **Mechanism: "every genuine condition comes from Delta(B^2/2) = |grad B|^2"**, and "the overdetermination is the
    compatibility of quasisymmetry with the current-free Maxwell equations" (Sec. 3.2). The first is guide Sec. 4.2
    (Prop. counts; M21 Lemma A': "Bochner's formula Delta F = 2|h|^2 ... must survive the infinitesimal change of
    metric generated by u") in physics words: **accepted as a restatement, not new**. The second is **heuristic**.
    Literature: the referee read the arXiv abstract of Rodriguez-Sengupta-Bhattacharjee, arXiv:2110.13703 (DOI
    10.1063/5.0076583); the PDF was not parsed, so the grade stays **CLAIM (abstract only)**. The abstract confirms
    "This demonstration does not consider force balance", solutions to arbitrarily high order "require an
    appropriate choice of parameters, most notably the toroidal current or rotational transform profiles", and "it is
    likely divergent but asymptotic". The free current profile is exactly what a vacuum field lacks, so the parallel
    with the project's curl B = 0 is suggestive only. Whether RSB keep div B = 0 or a field equation of any kind is
    not settled by the abstract.
12. **Sec. 3.1 (Garren-Boozer count vs the point count) and Sec. 3.3 (where physics is lost).** Arithmetic checked:
    p(n) - p(n-1) = 4 - n from guide Prop. counts, per-order balance 1 - m from P2 (X8's count, +1, -1, -4, agrees), the
    same slope with n = m + 3; the offset is not derived. **Heuristic**, a restatement of M64's count (U2) in near-axis
    terms, as S1 says. Sec. 3.3 is a fair summary of recorded facts (generic validity over C [fc3ae9bc], the F_p
    censuses, U15): heuristic, nothing to grade.
13. **The first-order involution iota_1 and the escape locus D.** iota_1: (h, g, s) -> (1/A)(-h, v, -s) from M23
    Lemma 1 (iii) (K <-> M, Gamma -> -Gamma, nu fixed): re-derived by hand (at the crossing kappa -> 1/kappa in
    M23's units, T -> -T, so A -> 1/A, h -> -h/A, mu -> mu/A, then g -> v/A, s -> -s/A): **ACCEPTED (algebra)**. It
    is a symmetry of the first-order system only. "iota_1 is not a symmetry of D": the four images of D's planes
    involving g have stage-9 vdim 536 at 6/6 random points mod 65521, the invariant control h = s 535 (M68's tool and
    protocol), reproduced identically: **CLAIM (one prime, 6 points per plane)**. Enough for its purpose (it removes
    the U10 lead through iota_1); no graph fact.
14. **LS19's vacuum QA design in (h0, g0, s0)** (`ls_qa_point.py`). Reproduced: iota0 = 0.4205 (paper 0.420); the
    crossings at (0.342, 0.145, 0.951) and (-2.330, 2.672, -2.754) up to the sign symmetry, both in D_ell, |s0| =
    O(1). **Numerical, accepted.** The reading is overstated (Errors 6).
15. **"No physical explanation found"** for the guard ratios, the conics U13/U24, the resonance sets, the Galois and
    monodromy data, E_T's points. A negative outcome of a search; heuristic by nature. The translations it rests on
    are right (verdict 10); nothing found to contradict it.
16. **Proposals.** P1-P5 assessed in "Open ends" below; P1 in detail there. Summary: P1 rests on sound entries
    (verdicts 4, 9; M23 Theorem 3 accepted in outline) but is mostly the open question Q8 in new words; its novel
    part (does the periodic tower force sigma'(phi0) = 0?) presupposes non-helical symmetric third-order solutions,
    which nobody has found (X8: none in one basin, CLAIM).

## Errors and overstatements

1. **Novelty (result.md l. 79; Sec. 0 "new here are A, mu, sigma' <-> s").** M32 `theorem.md` Sec. 2 (round 3)
   already has the dictionary: tau = g/2 - h, T = -h, nu etabar^2 = -g/2, nu/etabar^2 = 2h - 2s - g/2, s =
   sigma'/(2 etabar^2), "(AX)(i): s(x0) = 0 <=> sigma'(x0) = 0 <=> tau = -(nu/2)(e + 1/e)" and its Mercier reading;
   A = e, and g v = 4 nu^2 follows by multiplying two of its formulas. S1 cites M32 only for Lemma 2 (b). A
   rediscovery caused by the missing prior-art check (K68). S1's own additions: the jet-intrinsic derivation
   (verdicts 2-4), the explicit-field checks (8), the loci table and the mirror (10), the pointwise Lemma K (7 d),
   iota_1 (13), the LS19 design (14).
2. **Signs (result.md Sec. 0, Sec. 1 D4 and table rows s0, s0 = 0; `dictionary_check.py` (5) comment;
   `ls_qa_point.py` docstring).** In the orientation of M23, M32 and LS19 with s_psi s_G = +1, sigma' = +2 A s0 and
   nu = 2 pi (iota - N)/L = -mu kappa (S1's own D7 says nu = -mu and sigma'_M23 = 2As). S1's "s0 = -sigma'/(2A)",
   "mu = 2 pi (iota - N/M)/(kappa L)" and "(iota - N/M)(1 + A^2) 2 pi/L = 2 A tau" are the opposite orientation
   (s_psi s_G = -1). The comment in `dictionary_check.py` (5) attributes the choice to "the torsion sign convention":
   both torsions are the standard one; what flips is the orientation of the angle theta (s_psi s_G), and with it the
   signs of iota - N and of sigma. `ls_qa_point.py` maps s_psi = +1 to the mirror image (tau_ours = -s_psi tau_LS),
   which is harmless by the sign symmetry. Nothing here changes "s0 = 0 iff sigma'(x0) = 0" or g v = 4 mu^2.
3. **Faces of D_ell (table rows "face g = 0", "face v = 0").** "Face g = 0 ... not iota = N/M" contradicts g v = 4
   mu^2: mu = 0 on both faces (S1's own `loci_physical.txt` prints mu^2/h^2 = 0 on both). Correct: each face is a
   degenerate flux ellipse (A -> 0 resp. infinity) with mu = 0; neither face alone is the jet of a field with Boozer
   coordinates around a regular axis, where g v = 0 forces g = v = 0 (the case iota(0) = N/M, a degenerate axis,
   Theorem B's territory).
4. **"s0 = 0 plane: symmetric (Killing) jets" (table).** The symmetric family L lies over s0 = 0, but that every real
   stage-10 jet over s0 = 0 is symmetric is (AX)(ii) (with Lemma F, for analytic germs); its (ii-a) first target is
   open [f55883cb]. Correct row: "s0 = 0 contains the symmetric (Killing) jets; over D_ell they are helical".
5. **"D_ell means real rotational transform with iota != N/M" (Sec. 0, table).** An identity only for jets of fields
   as in fact 5cedd853 (Boozer coordinates regular at the axis); for bare jets an interpretation. N/M is N (M = 1
   because kappa != 0, verdict 5).
6. **LS19 design (Sec. 1 "First test", Sec. 0).** "A real optimised design is nowhere near the locus (AX)(i) allows;
   (AX)(i) is a statement about exact QS that approximate QS violates at O(1)": the design is a near-axis
   construction whose sigma comes from LS19's first-order equation, and first-order theory leaves sigma'(phi0) free
   (any axis, etabar, sigma(0) = 0). So |s0| = O(1) is expected and says nothing about how close optimised
   stellarators come to exact quasisymmetry.
7. **P1's plan (Sec. 4).** (a) "add sigma'(0) as an extra unknown and test whether it lies in the cokernel's
   annihilator": at a symmetric point sigma = P = kappa' = 0, and M23's Riccati gives sigma'(phi0) = -nu + nu/kappa^4
   - 2T/kappa^2 (eta = 1), a function of the state (kappa, T) and the constant nu. sigma'(phi0) = 0 is the surface
   T = (nu/2)(kappa^-2 - kappa^2) of the symmetric slice, not an independent unknown. (b) Its "first step" (P2's
   engine in vacuum on stellarator-symmetric non-axisymmetric seeds) is X8's setup: X8 found no third-order solution
   in one stellarator-symmetric QA basin (resolved positive residual 4.64e-6, numerical CLAIM; `swarm/X8/result.md`,
   "Third order"). (c) "about one lane-day": M23 put a local decision at Taylor order 15-20, out of reach of the exact
   tools (`swarm/M23/result.md` l. 55-60); symmetry halves the non-trivial xi_k but does not lower that order.
8. **Sec. 3.2, RSB.** "Both say: the overdetermination is the compatibility of quasisymmetry with the current-free
   Maxwell equations": RSB drop force balance and keep a current (or iota) profile as free data; the parallel is
   heuristic (verdict 11).

## Graph changes

- New fact **2126543d** "Jet dictionary at an axis-type crossing: torsion, Frenet shear, flux Hessian, sigma' (S1,
  M32)" (lemma, group Q2; status proved): the identities (a)-(f) of verdicts 1-4, 7, 10 for every jet of stage >= 3.
  Evidence: [proved | ACCEPTED] this review (verdicts 1-4, 7, 10), engine `review/indep_dictionary.py`, checked by
  S1's `dictionary_check.py`; plus M32 Sec. 2's [proved | accepted in outline] entry, covering (a) and (d) for fields
  with a first-order near-axis expansion.
- New fact **5cedd853** "Near-axis reading of D_ell: g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2 (S1, M32)" (lemma, group
  Q2; status proved): verdict 5, [proved | accepted in outline]; depends on 2126543d.
- **73f54d5f (AX)(i)**: a note line: on D_ell, s0 = 0 iff sigma'(x0) = 0 (2126543d); a renaming of the conclusion.
- **6394de0d (scope D_ell)**: a note line pointing to 5cedd853 for the physical value of g v.
`swarm/sw facts check` passes (run after the edits).

## Knowledge changes

- `knowledge/methods.md` **K55** rewritten: the sign symmetry is the mirror z -> -z through the osculating plane at
  the crossing, hence exact for every engine and stage (verdict 10); index line updated.
- `knowledge/attempts.md`:
  - (AX)(i): a line for S1 (physical dictionary, rediscovery of M32 Sec. 2 made jet-intrinsic; no physical reading of
    the guard ratios, conics, resonances; iota_1 not a symmetry of D, CLAIM).
  - Q8: X8's entry corrected ("third-order solutions, fourth-order floor" was X8's brief title; its result is no
    third-order solution in one stellarator-symmetric QA basin, CLAIM); X31 V2 and S1's P1 (I53) added.
- `knowledge/review_log.md`: a section "Review of S1 (23 Nov)".
- No new K entry. The process lesson (a lane without a prior-art check re-derived a refereed round-3 result) is
  K68's ("never skip the check for a new question"); S1 is one more instance, recorded in the review_log row.

## Ideas and unexplained observations

Added to or changed in `rounds/R10/IDEAS.md`:
- **I53** (P1, reworded): near-axis vacuum third order on stellarator-symmetric closed axes as symmetric periodic orbits
  of M23's flow; first test the exact rank of the even xi_k at rational points of Fix(R); the sigma'(phi0) question
  only if non-helical solutions appear. State: open.
- **I54** (P3): the symmetric family's backgrounds a2..a7 as helical (Bessel) amplitudes of explicit helically
  symmetric vacuum fields. State: open, low priority.
- **I55** (P4): U10 as a coincidence of gradings at A = 1. State: partly tried by S1 (iota_1 is not a symmetry of D,
  CLAIM); the A-scaled operators untried.
- **U10, U22, U24**: S1's readings added to their states (A = 1; kappa^2 + tau^2 + mu^2; the conic in (tau, h)):
  still unexplained. **U2**: S1's Garren-Boozer reading of M64's count added (heuristic).
- Not added: S1's O2 (guard ratios as elongations on s = 0) and O3 (iota_1 pairs g = 8h with g = -4h) are
  reparametrisations, not regularities of the data; O4 (U15's curve ends near g = 4h; it ends at g = 3.91 on h = 1,
  i.e. on the hyperbolic side of the parabolic line on s = 0) is a remark on U15, left in `result.md`.

## Open ends (for the orchestrator and the user)

- **P1 (decision needed).** Sound footing, partly new, not ready as a one-day lane.
  - What is new: the question whether near-axis periodicity forces sigma'(phi0) = 0 at symmetric points. If it did,
    then for Boozer-quasisymmetric fields (fact 5cedd853's class) Theorem 1 would need only (AX)(ii) and Lemma F, not
    (AX)(i). That is the strategic value, and it rests on the exact identity of verdict 4.
  - What is not new: the flow and its constraint (M23 Theorem 3), the symmetric-point reduction to (kappa, P', T)
    with 6 constants (`swarm/M23/result.md` l. 78-79), the parity and an exact symmetric-point Taylor elimination on one
    slice (X31 V2; that slice, kappa(0) = nu = 1, T(0) = 0, lies on sigma' = 0 and gives only the helix), closure of
    symmetric curves through two half-turn axes (M23 Sec. 8, X31), the numerical first step (X8).
  - Expected failure mode: vacuum third order on closed axes is Q8 [4b1dee36], open since round 5; the constraint
    Xi-hat = 0 must hold along the whole orbit, so the problem is M23's invariant-set question (overdetermined by a
    function, not a square shooting system). If no non-helical symmetric solution exists, the sigma' question is
    vacuous and the lane is a Q8 lane.
  - Smallest decisive test (half a day, local, exact): Taylor series of M23's flow from rational points of Fix(R)
    (exact Q arithmetic), the even xi_k by series composition, and the rank of their Jacobian in (kappa, P', T, nu,
    constants) as k grows. Full rank at small k means the solutions through Fix(R) are generically isolated (as the
    helices are, Lemma 4); a persistent rank deficit is the signal worth a lane. M28 recommended the unsymmetric
    version and did not run it.
  - Options: (a) brief I53 as a Q8 exploration with that test first and the sigma' question conditional; (b) drop.
    A hypothesis to accept or not: the route assumes Boozer coordinates regular at the axis, which Theorem 1 does not.
- **Dictionary into `reports/guide.tex`** (S1's step 5 and P5). Recommended, cheap: a short table next to Statement
  AX, credited to M32 Sec. 2 (round 3) and S1 (jet-intrinsic form), stating facts 2126543d, 5cedd853 with the
  corrections of Errors 2-5 (orientation signs; mu = 0 on both faces; L only over s0 = 0; D_ell as iota != N only
  for Boozer fields). The guide currently has no sigma', Mercier or near-axis reading of (h, g, s).
- P3 (I54), P4 (I55): low priority, as S1 says.
- No cluster jobs were submitted by S1; none pending.
