Last updated 2026-11-22 16:03 by the dossier writer of the round-10 panel (Claude Opus 5.5)

# Panel dossier (round 10): a proof of (AX)(i), the bottleneck of Theorem 1

You are one of three independent advisers (Fable, Astra, Opus) asked the same question; you do not see the others'
answers. Repository: the one named in your prompt, branch `swarm`; paths are relative to its root. Facts are cited
by 8-hex id: `swarm/sw facts show <id>` prints statement, evidence and verdicts ("M70 v4" = verdict 4 of
`swarm/M70/REVIEW.md`).
Evidence words (`rules/COMMON.md`): **proved** (written proof read by a referee: ACCEPTED, accepted in outline),
**exact** (computation over Q or in exact arithmetic), **CLAIM** (not independently checked; unit ideals mod p,
results on slices, lines, planes, censuses), **numerical**, **heuristic**. "Unrefereed" marks prior-art checks and
running lanes.

## 1. Where this sits

- **Goal** [8ecf4f4c]: B and p on a solid torus with exact force balance, nested flux tori about one closed axis,
  Boozer quasisymmetry with |B| varying on the tori, no continuous Euclidean symmetry; or a proof that none exists
  (`PROBLEM_STATEMENT.md`).
- **Theorem 1** [c288533e] (vacuum, stellarator-symmetric, elliptic axis): (AX) at finite stages [71997388] on its scope
  [6394de0d] implies that the quasisymmetry witness is Killing, so no such field exists. **ACCEPTED as an implication,
  no "in outline" left** (M71 v11-14: M25's line system where Theorem 1 uses it [0daabb1d] and qexp's Fact E
  [8da8c3b8] proved). Argument (`reports/guide.tex` Sec. 5; `swarm/M27/theorem.md`): for B = grad chi, Lap chi = 0,
  quasisymmetry with nested tori gives a witness u with div u = 0, [u, B] = 0, u.B = 1 (guide eq. (7)); symmetric =
  u Killing. The axis crosses a symmetry line l (the x-axis; half-turn sigma(x,y,z) = (x,-y,-z)) at x0, where
  W = (grad F x grad G).B != 0 (F = |B|^2, G = B.grad F); (AX) gives s = s' = 0, U = U' = 0 at x0 for the jet there;
  Lemma F (a regular singular point of the line ODEs with universal indicial exponents, guide Sec. 5.6) propagates
  this along l; then u is Killing and contradicts the nested tori (guide Sec. 5.4-5.5).
- **(AX)** [1ca0e753] (guide Finite statement 15, Sec. 6.1): at an axis-type point of l in normal form (B(0) = e_z,
  u(0) = e_z, i.e. a = 0; k = d_x log|B| = 1 by scaling) the second jet is (a, h, k, r, t) = (0, h, 1, h - g/2,
  2s - h + g/2); parameters (h0, g0, s0) = (h, g, s): h the turning rate of B's direction along l, W(0) = 2g != 0, s
  the strain at x0 (the only component parity allows). (i): no invariant stage-10 jet with s0 != 0. (ii-a): s0 = 0
  => n2 = 0 (u0''(0) = 0; first target nr2 = 0, second target nr2 = 0 => ni2 = 0). (ii-b): s0 = n2 = 0 => s1 = n3 = 0.
- **Status.** (ii-b) exact over Q for all complex (h0, g0), g0 != 0 [cefabb8d]. (ii-a) second target exact over Q
  [dc3f3ff7]. (ii-a) first target [f55883cb]: CLAIM mod 65521 on the whole (h0, g0)-plane, unrefereed (M61's weighted
  chart AN `[1]`, 23 h, 111 GB, `rounds/R10/JOBS.md` OUT 11-22 13:49; chart B [ae723db4] and the lines h0 = 0
  [dc3541db], 8h0 + g0 = 0 [c4655d1a], h0 = 1 [621bd608] at two or three primes); 65519 for chart AN still running.
  (i) [73f54d5f]: open; Sec. 2-4.
- **Scope of (i)** (what Theorem 1 needs): only real (h0, g0, s0) in **D_ell = {g s != 0, g (g - 4h + 4s) > 0}**, two
  open convex wedges up to (h, g, s) -> -(h, g, s) [6394de0d, ACCEPTED]; not g v < 0, not v = g - 4h + 4s = 0 (where the
  only exact point (1, -2, 3/2) lies); h0 = 0 meets D_ell where g (g + 4s) > 0 [344bb284]. **Any finite stage per
  point**: for each point some nominal stage L may be chosen, and regions decided at different stages combine
  [71997388, f785685f; X40 v13]. Real jets suffice (all evidence is over C). **Analytic version** (X40 v11, v13):
  "no real-analytic invariant solution germ at an axis-type point (B, F', W != 0) has s != 0" may replace (i), but only
  together with (ii-a), (ii-b) (finite or analytic); finite (i) implies it; excluding the crossing jet from the closure
  of the TOTAL family of stage-L jets at nearby points of l with a != 0 (parameters moving) would give it (a definite
  transverse Hessian forces a'(0) != 0), a frozen-(h, g, s) closure would not.
- **Definitions** (guide Definition 5, Sec. 4.3, 6.1; glossary App. A). A stage-L jet is (chi, u), chi harmonic of
  degree <= L, u of degree <= L - 1, satisfying (E) in the degrees that involve only levels <= L (chi_n, u_(n-1) have
  level n); level-n equations are linear in level-n unknowns, and their cokernel gives the genuine conditions
  [Lap(u.grad F)]_(n-4) = 0 (guide Proposition 6). Invariant: chi o sigma = -chi, sigma_* u = -u. Line variables (M31
  `theorem.md` 1.1): Taylor coefficients along l of the slope a(x) (a_n), the strain s(x) (s0, s_j) and
  m(x) = 1 + p x + n2 x^2 + ... (n_n = nr_n + i ni_n; U(x0) = 2 n2); symmetric jets: s0 = s_j = n_j = 0, a_n free.
  Stage 10 of (i): 55 raw conditions (<= 12305 terms) in 24 unknowns and 3 parameters (qexp, M31 1.2); in jet
  coordinates 48 unknowns and 40 genuine conditions, overdetermined only after elimination (guide Sec. 6.1).
- **The stage-9 cover.** CORE10 [73a41666] is that export reduced by fraction-free elimination with 18 pivots, each a
  constant times a monomial in (h0, g0, s0): 19 polynomials f0..f18 in x = (s1v, s2v, nr2, nr3, ni2) (s6v free); exact,
  and equal polynomial by polynomial to an independent exporter's core (M62). X9 = V(f0..f4) in {h0 g0 s0 != 0} x C^5
  is a 3-fold, finite of degree 536 over parameter space (M31; f0..f4 of weighted degrees 7, 9, 6, 8, 10 for weights
  (2, 4, 1, 3, 2) on x, M42; mixed volume 628; 55 real sheets over (1, 6, 1), 66 over (1, 6, 3/5)). The invariant
  stage-9 jets over a point of X9 form an affine family (five fibre directions of levels 7-8, plus level-9
  coordinates) on which nothing below depends where h g s != 0 (K45; [176699ef, f306189d]).

## 2. Statement (i) in its sharpest current form

- **Five functionals** [f306189d, exact, ACCEPTED]. At every invariant stage-9 jet y with h g s != 0 the 12 invariant
  stage-10 conditions are affine in the 5 fibre and 7 level-9 coordinates with a matrix of rank 7 (block-triangular in
  the z-exponent [584ee5f0]; pivot minor (2240 h s)(6720 h)(336 . 13440 g s), prime factors <= 7). Its left kernel is
  l1 = [x z^5], l2 = [x y z^4], l3 = 3[x^3 z^3] + [x y^2 z^3], l4 = [x^3 y z^2] + [x y^3 z^2] - 12(h+2s)[x^3 z^3],
  l5 = [x^3 y^2 z] + 2[x y^4 z] - 2(h+2s)([x^3 y z^2] - [x y^3 z^2]) - Omega(y)/(2240 h s) [x^3 z^3]
  (brackets: coefficients of Phi_6 = [Lap(u.grad F)]_6 of y, M40's frame: x along l, z along the axis; Omega affine in
  the 3-jet, `swarm/M63/result.md` Sec. 5). An invariant stage-10 jet with the levels <= 6 of y exists **iff
  F_i := l_i(Phi_6)(y) = 0 for i = 1..5** (F5 := 2240 h s l5(Phi_6)). l1..l4 have coefficients in (h, s) only; l5
  depends on the jet through Omega. In CORE10: core[8] = c F1, core[5] = c F2, span(core[5, 6, 8, 9]) = span(F1..F4);
  the fifth informative row core[17] (40 435 terms) is F5 + c Omega F3 [c6e4bc52, CLAIM at three points]; 7 of the 14
  stage-10 rows lie in the stage-9 ideal (M51). Informative rows core[8], [5], [9], [6], [17]: z-exponents 5..1, total
  degrees 7-11. Code: `swarm/M63/e4_functions.py` (M40's engine), CORE10 in
  `rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`, loader `swarm/M46/m46lib.py`.
- **(i) on the chart h0 g0 s0 != 0**: **V(f0..f4, F1..F5) has no real point over D_ell** (no point over C is what all
  evidence tests). Five functions on a 3-fold: empty in the expected dimension (M64's count, margin 2), not proved; no
  single F_i is a unit on X9 (M63 v11). A Nullstellensatz certificate lives in 8 variables (3 parameters, 5 unknowns).
  Variants: F1..F4 alone may suffice ([09dced9c], census); h0 = 0 needs its own chart [344bb284, 841e645a].
  **Pivots**: CORE10's 18 [cf78fbd6], M70's odd core (22, integer x h^a s^b) and even core (23, integer x h^a g^b s^c),
  M63's block minor: all integers times monomials (bad primes 2, 3, 5, 7), so the chart is all of (i) except h0 = 0,
  the one guard inside D_ell (its chart: 17 even, 16 odd pivots, integer x g^a s^b [841e645a]).
- **The container** [dd5bb762, proved, ACCEPTED] (M40 Theorem 2 [ae63ff29]; M70). With v(y) = (q + 4hs, -q + (g - 4h)s),
  q = 2 nr2, and Pi(y) = the (P, u11)-components of the odd tangent vectors of the stage-9 variety at y (M40
  `theorem.md` Sec. 0), put E_T = {y : g s != 0, v(y) in Pi(y)}. The stage-9 truncation of every invariant stage-10 jet
  lies in E_T (h0 = 0 included), so (i) can fail only over pi(E_T). Exact structure on M56's Q-model of M40's engine:
  rank C <= 26 identically [bcdabf6c]; a 6 x 6 odd core N with Pi = (dP, du11)(ker N) on h s != 0 [e5f61417]; an even
  core EC9, 5 equations in (e3_1, e3_2, e3_3, e4_2, e4_4) with nr2 = -e3_3 - 2hs, ni2 = -e3_1 [176699ef]. So E_T is two
  rank conditions on X9, a curve; E_T lies in H = {det S = 0} (non-rigid jets). Size: through its two known F_p-points
  E_T is smooth, transversal to h = const, on components whose image in (h, g, s) has **degree >= 126** (exact mod 43,
  53; CLAIM over C) [29d8475f]. All three known E_T points (a certified real one in D_ell [45dd7b17]; (1, 3, 39) mod 53;
  (23, 26, 11) mod 43) are excluded by stage 10 [13aaadad, c9108d5f]. Heuristic (R10 IDEAS I28): on H one combination
  of F1..F5 vanishes identically, so three conditions remain on the curve E_T. On the cluster, pending: E_T on two lines
  and two planes (h = 23 mod 43; h = 1 mod 2^31 - 1, then stage 10 at each point) and ET0, E_T at h = 0 (24 equations
  in 23 unknowns; `[1]` would give (i) on h0 = 0) (`swarm/M70/cluster/README.md`). Code: `swarm/M70/qmodel.py`,
  `oddcore_q.py`, `evencore_q.py`, `et_newton.py`; M40's pointwise stage-9/10 test `swarm/M40/m40_slice.py`.
- **Loci of the cover** (M68; `swarm/M68/REVIEW.md`, being committed): monodromy S_536 over Q(h0, g0, s0), arithmetic
  and geometric: primitive, no intermediate cover, no rational sheet, no deck transformation [13abce5a, exact mod p,
  accepted in outline; round 8's Fable answer had it too]. CLAIM (census level): the degree drops on an escape cone D
  (about 14/p of F_p-points, degree about 184 on a line inside h0 g0 s0 != 0; planes h0 = s0, 4h0 + 5g0 = 0,
  g0 = 2h0, 2h0 + s0 = 0, 5g0 = 12h0, 5g0 = 12s0), the fibre is non-reduced on a branch locus B (about 0.8/p, not a
  cone); H is not in the ramification locus (17 of 18 H-points mod 53 reduced). The exports are odd-even symmetric in
  (h0, g0, s0) (K55).

## 3. What is known

- **Generic validity** [fc3ae9bc, exact, ACCEPTED]: (i) at stage 10 holds off a proper Zariski-closed Z over Q,
  Z ⊃ {h0 g0 s0 = 0}, not explicit (exact slice at (1, -2, 3/2), M43; all of infinity over it cleared, M46, M49; K53).
- **Re-centring = prolongation** [d23b8cb5, c437be02, proved]: at every axis-type jet y, stage L+1 over y is the
  linearised stage-L system applied to the re-centring vector xi(y) = (d_z + rho) y; y extends one stage (after
  changing its top stream coordinates) iff xi(y) is tangent to the stage-L variety; at invariant stage 9 iff
  M(y) xi(y) = 0, M = [C | c_P | c_u] M40's 28 x 32 odd Jacobian. M40's v in Pi is its 2-jet part (K28). Fibre image
  explicit at every stage L >= 9 [eaaacfba]; at general axis jets 14 functionals with complex constants [eed8cb38].
- **The X39 tower** [7ba570a5, 97381efd, exact, ACCEPTED]: F1..F4 are d_x-lifts of stage-9 functionals, F5 only on
  (5h + 4s)(g - 4h + 4s) = 0; off h = s the frozen tower is finitely generated over k[q, r, w] (q = g xi^2 +
  (g - 4h + 4s) eta^2, r = (xi^2 + eta^2)^2, w = zeta^2; generators by stage 14); on h = s (scalar transverse flux
  Hessian; a stage-9 degree-drop plane, U10) over no constant-coefficient operator algebra. Counts bound no stage (v9).
- **M64** [d3987f71, 892a2711, cf78fbd6]: the line model is the jet model in the gauge u = N/W (N = grad F x grad G);
  its residuals obey the syzygy A'.grad(T/W^2) = B.grad(D/W^2) (half the raw rows redundant); a parameter-free
  dictionary maps line unknowns to fibre directions; each pivot is one 2-jet block entry (s, g, h, h s) times earlier
  pivots; the block is inhomogeneous in every weighting, no group action known (no parameter reduction, v10). **Count
  model** (heuristic, v11): levels 1, 3 fix the line functions and leave five low unknowns, stage 9 adds five equations
  (square), stage 10 is the first stage with excess (five functions on a 3-fold); k of them fail in dimension 3 - k.
- **Reality** (M56, M65; K66): no sign mechanism in D_ell. det S takes both signs [773c608c, 1c454826]; (R), (R_A)
  refuted over R at a certified jet in D_ell [accd84a5, 45dd7b17] that stage 10 excludes [13aaadad]; two triples of
  informative rows have certified real common zeros in D_ell [d3459ac5]; no row or constant combination has a sign on
  a real fibre (12 points, CLAIM). Along E_T(R) (h in [0.405, 1.807], numerical) the rows are tiny (U14).
- **Census** (evidence, never proof; K20, K54): full stage 10 has no point over any F_p-point with g0 s0 != 0 at the 11
  primes 31-73 (M41); F1..F4 with f0..f4 have no common zero over any F_p-point with h0 g0 s0 != 0 at the 21 primes
  29-113 (5.2 M points of the half; Singular at every triple hit) [09dced9c, CLAIM]. Controls: pairs about p/2 hits per
  prime (a curve), triples 17 isolated hits, each triple at 7 of 21 primes, like one generic Galois orbit; a generic
  orbit of quadruple zeros would be missed with probability about 3e-5 to 2e-4 (heuristic); blind to orbits rarely fixed
  by Frobenius. No exceptional F_p-point at any prime (U5) [ca81d136, heuristic: no component over Q]. Census script:
  `swarm/M67/prior/i24_census.py` (0.1 s per point).
- **Mod-p decisions** (CLAIM): mod 65521, 65519 the lines (1, -2, t) [0ffe66e9] and (t, -7, 2), (3, t, 2), (3, -7, t),
  (3 + 5t, -7 + 2t, 2 + 11t) [1de2d8ff]; mod 2147483647, 2147483629 the lines (3, 6, t), (3, -12, t) [7773d0ac] and
  the plane h0 = 3 at stage 11 [97c10cc1] (X38: line certificates interpolated to plane certificates [72c2e645], a
  fibre bound [91e6b7a5], the residual on a conic closed by weighted F4). Stage 10 `[1]` at 150 + 34 slices (M31; M25,
  M27). Over Q: the point (1, -2, 3/2).
- **First tests of round 10** (unrefereed). X41's check (`swarm/X41/PRIOR_ART.md`): along the symmetric family the
  linearisation J is injective without the s0-column (a nearby non-symmetric jet has s0 != 0 at first order); its
  degeneracy set lies over every (h0, g0) at stage 9 (a degree-7 curve of backgrounds) and stage 10 (nine resonant
  backgrounds; the four F_p-rational ones over (1, 6) obstructed at second order), and is empty at stage 11 on all of
  F_31^2 (one sign pair at F_37^2): local only. X41's running lane claims at (1, 6) the nine resonances exactly
  (irreducible degree 9, one real), excluded at stage 11 by two level-7 rows, and that F5 has zero linearisation along
  the symmetric family (`swarm/X41/NOTES.md`). M73 (`swarm/M73/PRIOR_ART.md`; its referee is running): F1..F5 are all
  non-zero at both known F_p-points of E_T (two engines), so their valuations along E_T's branches are 0 (generic; no
  F_i vanishes on those components); all 17 triple-hit jets of M67's census are rigid (dim Pi = 0): none on H or E_T.

## 4. What was tried, and where it stopped (ledger: `knowledge/attempts.md`, (AX)(i); K63, K66, K71, K65, K67, K70)

| system | form | outcome |
|---|---|---|
| a line, stages 10-11 | Kummer-weighted F4 (K70; `swarm/M60/wsearch60.py`) | `[1]` in 5-71 s, about 0.2 GB |
| a plane, stages 10-12 | charts, subsets, partial elimination, LP rescaling, 8 stage-11 forms | never in 3 GB (K63) |
| 3 parameters, cluster | M25 AX, M27 AXP1 | no answer in 22-24 h at 380 GB; F4 degree 21, 1.07e6 x 3.66e6 |
| 3 parameters, cluster | (AX0)(i)'s analogous chart AN (M48, calibration) | no answer at 84000 s, 46 GB |
| E_T on a line, a plane | kernel and chart forms (M70) | F4 degree 13-14, dead at 3 GB; cluster pending |

- **Direct F4**: the cost is the second parameter, not the order (the in-plane generic line closes at the same
  weighted degree in 9 s, M60). Not tried: CORE10's split charts or the weighted order on the cluster.
- **Certificates**: K65 (one parameter over Q), K67 (two parameters over Q) closed (ii-b), (ii-a)'s second target and
  (AX0_2). For (i): X38's plane h0 = 3 mod p only (stage 11, about 100 core-h); its stage-11 line certificates have
  denominators of degree about 1600 (1595-1603 in h alone; M69 v5, CLAIM), so certificates over F_p(h0) would need
  about 1600 planes' worth of samples (heuristic); over Q at that size not tried; three parameters: no method (K67).
  Norms of stage-10 functions over the cover (round 8, Opus 4): t-degree about 6000 on the cheapest line (stage 9 +
  core[5] on (1, -2, t) has 6024 points), dropped (`swarm/M60/PRIOR_ART.md`).
- **Stage-9 criteria**: (TR_9) (M32) and M40's (R) imply (i) but fail at exceptional parameters and over R on a real
  curve in D_ell where stage 10 holds [accd84a5, 45dd7b17, c9108d5f]: filters (K28); nothing lighter than F1..F5 was
  found (R9 I5).
- **Frozen tower** (X39): explicit and finitely generated, but lifts at a frozen jet omit the affine source and moving
  image; no identity excludes the common zeros (K71).
- **Closure off the crossing** (X40): at smooth crossing fibres every sheet is a bounded limit of jets with a0 != 0
  [e6dbe69f]: closure excludes nothing (K72); singular fibres (s0 = 0, h0 = 0, non-reduced) untested (R10 I27).
- **Reality** (M56, M65): no sign, rigidity or (R_A) statement, no criterion from the certified triples (K66).
- **Geometry of the cover** (M68): S_536, no splitting; D and B do not carry the failure set (H, which contains E_T,
  is not in the ramification locus). **E_T** (M70): exact cores, but components of degree >= 126 and F4 dead on a
  line. **I41** (M73): valuations generic. **Tangent cone** (X41's check): local; at stage 10 the first order lies
  over every (h0, g0). **Generic validity**: Z not explicit. **Homotopy continuation** (M31: 396 of 535 points),
  numerical searches (K25), slices and Krull counts (K20): incomplete or blind to exceptional components.

## 5. Since round 8's panel (`rounds/R8/panel/`, 18 Nov)

Its census proposals (Fable 1, Opus 1) were run (M41; M67 for F1..F4 at 21 primes): no hit, evidence only. Its
rigidity proposals (Fable 2, 5; Astra 2; Opus 3) became M40's re-centring theorem and the container E_T, while (R) and
transversal rigidity were refuted over R (M56, M65). Generic validity (Fable 3) was proved. Stage 11 and graded
coordinates (Opus 2) made lines cheap (K70), not planes; X38 decided one plane at stage 11 by certificates. The finite
stage-9 algebra and differentiation along l (Astra 3, 4) became M63's five functionals and X39's tower: meaning, no
decision (K71). F4SAT (Fable 4) does not saturate in msolve 0.11 (K44). The tangent cone (Opus 5) is X41 (local).
Norm interpolation over the cover (Opus 4) was dropped before a run (t-degree about 6000 on the cheapest line, M60's
prior-art check); for (ii-a) the generic-fibre RUR was set aside at t-degree >= 675 on a line (M61). New since then:
Theorem 1's trust base (M71) and its scope D_ell (M65); the explicit obstruction F1..F5; the container E_T, its exact
cores and its size; the F1..F4 census; S_536 (M68, as Fable had).

## 6. The question

Propose **two or three genuinely different routes** to prove (i) on D_ell (Sec. 1, scope), or to reduce it to
statements the existing methods decide: one parameter over Q (K65) or mod p in seconds (K70), at most two parameters
over Q (K67; mod p a plane costs about 100 core-h, X38), finite checks (pointwise stage 10 in seconds, census points in
0.1 s, Krawczyk at real points K21/K46, Newton branches mod p K73). A route may choose the stage per point, split
D_ell into regions, or aim at the analytic version. For each route give, ranked:
1. the idea;
2. why it could work, citing the facts of Sec. 2-3;
3. how it differs from each attempt of Sec. 4 it resembles (do not re-propose one without saying what is different);
4. the cheapest decisive first test, at most about an hour and 3 GB, with existing code where possible (name it);
5. the result that would kill it.

Also: (a) which ledger observation (`rounds/R10/IDEAS.md`) looks most informative for (i), and why. Short forms:
U2 (stage-9 criteria fail on exceptional points and curves, stage 10 repairs every case decided; the count explains
which stage has excess, not why stage 10 is empty); U5 (no exceptional F_p-point at any prime while controls hit);
U10 (h = s: degree drop with escape to a cusp, scalar transverse flux Hessian, no finite generation of the tower);
U11 (off the crossing the obstruction quotient tends to the zero-strain one: F5 invisible in that limit); U12 (five
low unknowns against five level-5 equations; the odd sector square too); U14 (stage-10 rows tiny, 1e-7.5 to 1e-11
relative, at non-rigid real jets near folds); U18 (homogeneous loci of a core without scaling symmetry; M68: the top
forms at infinity are quasi-homogeneous with weights (3, 1, 4, 2, 3) on x and 5 on each parameter); U19 (the triple
core[8, 5, 6] vanishes mostly over the escape cone D: 5 of 6 hits); U20 (E_T is two conditions on a 536-sheeted cover
yet of degree >= 126; at h = 0 the odd staircase halves). (b) A well-argued case that (i) might fail somewhere, with
where to look (which locus, which stage, which test would show it), is as welcome as a proof route. (c) In a few
lines, what you would not do.

## 7. Rules for the panelists

- Read anything in the repository. Run only light checks: minutes each, at most 2 GB per process, on the cores named
  in your prompt (`taskset -c`); no heavy computation, no cluster; kill only your own processes, by PID. Python:
  `.venv/bin/python` from the repository root; Singular and msolve are installed; lint every msolve input (K39).
- Write only `rounds/R10/panel/answer_<model>.md` (fable, astra or opus); its first line is `Last updated <YYYY-MM-DD
  HH:MM> by <model>`, the time from `date`. No other file, no git writes. Never write user names, cluster home paths or
  e-mail addresses.
- Label every claim with the evidence words above; cite facts by id and files by path. "[checked]" marks a claim you
  measured for this answer (say with what and how long).
- About three pages. Be concrete and critical; do not pad.
