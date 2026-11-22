Last updated 2026-11-22 00:52 by M65 (Claude Fable 5.2)

# M65 result: (AX)(i) over the reals. Does reality play a role?

Exploration lane. Evidence words as in `rules/COMMON.md`. Nothing here has been read by a referee: every item is a
CLAIM until then; "certified" means an interval (Krawczyk) certificate in ball arithmetic on the named model, which
is exact for that model. Hand arguments are marked as such.

## 0. Answer

**Reality restricts the scope of (i) and does nothing else.** Over R, and inside the region Theorem 1 uses, the
statement has the same structure and the same margin as over C; no mechanism was found, and every level at which a
real shortcut could sit is now occupied by certified real points.

1. **Scope (brief item 1): the reduction holds.** Theorem 1 needs (AX)(i) only on
   D_ell = {g s != 0, g (g - 4h + 4s) > 0} and (AX)(ii) only on {g (g - 4h) > 0} (`scope.md`, Proposition S, case
   table; formulas exact). D_ell is exactly the image of REAL first-order near-axis data (nu, etabar^2, tau); modulo
   (h, g, s) -> -(h, g, s) it is two open convex wedges. The reduction removes the hyperbolic region and the
   parabolic plane v = 0 (which contains p0 = (1, -2, 3/2), the one point where (i) is exact over Q), and no other
   known special locus: every guard and drop plane meets D_ell.
2. **Mechanism (item 2): none, with reasons.** (a) No sign: each of the five stage-10 functions has real zeros on
   the real stage-9 cover inside D_ell (certified for four of the five rows, by a parity argument for all five); so
   do pairs; so do TRIPLES (two certified real jets in D_ell where
   three of the five vanish and the other two do not). A real argument on D_ell must use at least four of the five
   functions together, exactly as the complex count says (margin 2). (b) Isotropy audit: among all mechanisms and
   degeneracy loci of (i) there is one positive definite form, kappa^2 + 4h^2 (the planes h = +-i/2), and (i) shows
   no exception on it; every other locus is a real plane, or a real subset of the cover with certified real points
   in D_ell. A structural reason: at a half-turn-invariant jet every weight-2 quantity of the normal plane (strain,
   quadrupole, trace-free part of the flux Hessian) has a single real component, so the norm forms that carry the
   project's known complex exceptions (K8) restrict to squares of real linear forms. (c) Ellipticity of X39's mixed
   operator and of R_d: descriptive only; the sign of g v enters no rank, pivot, count or zero set tested.
3. **U4 (item 3): answered.** E_T(R) is not empty: on M56's Q-model there is a certified real invariant stage-9 jet
   over (h, g, s) = (1, 2.98762817159572731809..., 1.15386001185080222168...), inside D_ell (g v = 10.76), with
   v = (-4.388, 7.836) != 0 and v in Pi. So (R_A) fails over R, on a real curve through this point, in the elliptic
   region; M40's stage-9 mechanism is silent there over R exactly as over C. A second engine (JetSys, 2400 bits)
   confirms v in Pi at the transported jet to 645 digits. The same real jet was found in CORE10
   (nr2 = q/2, ni2 = -r/2 to 20 digits, unique among 57 real fibre points) and all five stage-10 rows are certified
   non-zero at it: stage 10 excludes it. Meaning of (R_A): Sec. 4.4.
4. **Real picture (item 4).** Real points are 10-20 % of the 536 at every point tested, with no difference between
   the regions (prior art); single functions, pairs, triples, H_R, E_T(R) all have real points in D_ell (this lane).

So the question that came back four times (K8, the guide, M56 / K66, R10 I10) has this answer: **over R the statement
(i) is no easier than over C, at every level tested (single functions, pairs, triples, H, E_T); the scope reduction
to D_ell is a free gain for real or certified-numerical methods and has no proof power of its own.**

## 1. The real scope

`scope.md` (statement with implication directions, proof, case table, tests). In one line: (AX) => (AX)_ell =>
Theorem 1; (AX)_ell does not give Theorem A. Evidence: hand argument from refereed statements; formulas exact
(`s1_scope_check.py`). Not refereed.

## 2. Mechanism leads

### 2.1 Ellipticity (lead 1 of the brief): negative

- What is true: on D_ell the flux Hessian Q = diag(-v/2, -g/2) is definite, X39's mixed operator
  g d_xx + v d_yy = -2 cof(Q) : Hess_perp is elliptic, and M37's Killing field R_d is a rotation (d = g v/4 > 0).
- Why it gives nothing pointwise (hand reasoning, heuristic as a "no"): energy identities and maximum principles are
  statements about functions on domains (integration by parts, boundary values, compactness of the rotation group
  through an average over the angle). A stage-L jet has none of these: the tower, the five functionals, Theta_y and
  every rank of M63 / X39 / M64 are algebraic over Q(h, g, s), and the sign of g v enters none of them (the pivots are
  s, 2h + s, g, h, h s; CORE10's 18 pivots are monomials in h, g, s; the frozen tower degenerates on h = s, 5h + 4s = 0
  and v = 0, which are real planes). A real mechanism would have to be a sign statement; Sec. 3 and 4 show that the
  available ones fail:
  - a sign of a function or of a constant combination of the five: dead (prior art; LP);
  - a statement from fewer than four of the five functions: false over R in D_ell (certified triple zeros, Sec. 3);
  - definiteness of the 2-dimensional quotient (Theta_y, v, Pi): false over R in D_ell (det S changes sign, M56;
    v in Pi at a certified real jet, Sec. 4);
  - a sign statement with jet-dependent coefficients on all five is a Positivstellensatz certificate of (i) itself
    (not searched, as agreed).
- Where ellipticity does carry real structure: globally on a closed axis (M32 Corollary 3: zero strain on a closed
  axis gives det Q = -(P^2 + T^2) <= 0; Lemma K; Mercier's formula, M37 Lemma H (vi)). That is where Theorem 1 uses
  reality, after (AX), not inside it.

### 2.2 Isotropy audit (lead 2)

The guide's criterion (l. 1415-1460): the known complex exceptions of the project's finite statements lie on zero
sets of positive definite forms (isotropic vectors); a real proof must then use a sum of squares. Applied to every
mechanism and degeneracy locus of (i) on record:

| Locus | Where it arises | Over R | Definite form? |
|---|---|---|---|
| s = 0 | the target; M63 pivot 2688 s (column G) | real plane | trace of s1^2 + s2^2 (strain norm of the general family) on P = s1 = 0: a square |
| h = 0 | guard of CORE10; M63 pivot 1680 h (column K) | real plane | trace of P^2 + T^2 (on-axis quadrupole): a square |
| h + s = 0 | first-generation transfer of kk(k): 8 (u11 - P) k_xx + 8 (h + s) k_xy (M63 Sec. 2) | real plane | trace of (s1 - P)^2 + (s2 - T)^2: a square |
| 2h + s = 0 | M63 pivot (column SH); degree drop to 534 | real plane | a square (weight-2 quantity, single component) |
| h = s | degree drop to 535 (M31, M46); Q scalar; R_d(z) = 0; tower not finitely generated (X39) | real plane, all of it in D_ell | trace of disc Q = (Q_nn - Q_bb)^2 + 4 Q_nb^2 = 4 (h - s)^2: a square |
| 5h + 4s = 0, h + 2s = 0 | transfer plane (X39, U9); coefficient in l4, l5 (U7) | real planes | linear in weight-2 quantities: squares |
| g = 0 | W = 2g; M63 pivot -336 g | real plane | scalar, no norm |
| v = 0 | det Q = g v/4; transfer plane (X39); boundary of D_ell | real plane | det Q is indefinite |
| 4h + 5g = 0, g = 2h (tau = 0) | degree drops (M31) | real planes | mix weights 0 and 2: no norm structure |
| 8h + g, 16h + g, g - 8h, g + 8m(h + s) | pivots of other eliminations, guards of (ii) | real planes | none |
| Omega_0 = 0 (on s = 0) | rank drop of the free block (M63) | a function on the cover | not a form in the parameters |
| H = {det S = 0} | non-rigid jets (M40) | real surface on the cover, real points in D_ell (M56) | det S takes both signs |
| E_T = {v in Pi} | failure of (R_A) | real curve, a certified real point in D_ell (Sec. 4) | sigma = det[v, k] changes sign |
| 4h^2 + kappa^2 = 0, i.e. h = +-i/2 | the helicoid ODE degenerates (M27 Sec. 7); complex exceptions of (R*), (S0) on W = 0 strata (K8) | no real point | **definite**; no exception to (i) there: M41's census covers these planes at the 5 primes = 1 mod 4 (37, 41, 53, 61, 73), M27 `e1_s0_complex.py` |

Reading (heuristic; the list is the record's, completeness is not proved):
- **Why the norm forms collapse.** The half-turn acts on the normal plane at the crossing by b -> -b. A weight-2
  quantity a + i b (a trace-free symmetric 2-tensor: S_perp = (s1, s2), Hess_perp chi = (-P, -T), the trace-free part
  of Q = (h - s, P + s1)) is mapped to a - i b up to the parity sign of the tensor, so at an invariant jet it is real
  or purely imaginary: P = s1 = Q_nb = 0. In the GENERAL family the leading terms of M63's structure act on harmonic
  data by multiplication with such complex numbers (exact for g(f): 8 s f_xxy + 8 u11 f_xxx = Re((u11 + i s) c zeta^(n-3))
  up to constants, and for kk(k) as in the table), so over C they degenerate on isotropic cones and over R only in
  codimension 2: the K8 pattern. On the invariant family the same norms are squares of real linear forms, the complex
  degeneracy locus is the complexification of the real one, and there is no room for the criterion.
- The one definite form of the invariant family comes from the other complex structure (rotations about the
  symmetry line: lambda = kappa + i h = c_1'/c_1). Its zero set has no real point, and (i) shows no exception on it.
- F_p shadow (heuristic, one data point): the only known F_p-point of E_T, (1, 3, 39) mod 53 (M40), has -g v = 12, a
  non-residue: Q is ANISOTROPIC over F_53 ("elliptic class"). An anisotropy mechanism for (R_A) would have forbidden
  it. The census M41 (no F_p-point of E_10 at all, 11 primes) is blind to the distinction.
- Consequence: no complex exception to (i) is known or suggested on any isotropic locus, so reality is not what makes
  (i) true; and no sub-statement that would be true only over R was found (Sec. 3, 4). If positivity matters anywhere
  near (AX), it is in the general family (AXG'_L), (A*_L), where the norm forms are genuine (Sec. 7, N3).

### 2.3 Hyperbolic reading (lead 3)

At an invariant crossing M37's data are z = -i g/2 (on the geodesic gamma = {Re z = 0}), z' = g s (orthogonal to
gamma), d = g v/4, R_d(z) = g (s - h) (exact, `s1_scope_check.py`). By the half-turn the shape curve z(l) is
symmetric under the reflection in gamma. Then (hand computation from Lemma H (ii) and M40 (1.1)):

    v(y) = (P', s1')(0) = (Re z', Im z'') (0) / g,
    geodesic curvature of z(l) at the crossing:  kappa_g = +-(1 - (q - (g - 4h) s) / (2 s^2))   (sign: orientation),

so the direction of v(y) is the pair (hyperbolic speed, geodesic curvature) of the shape curve where it crosses
gamma, and "v in Pi" says that this geodesic curvature takes the value fixed by the direction of Pi(y). D_ell is
where R_d is a rotation (centre z_* = i sqrt(d) sgn on gamma, at hyperbolic distance |log(g/v)|/2 from z; h = s iff
z = z_*); on the hyperbolic side R_d is a translation along a geodesic orthogonal to gamma. This is a dictionary; it
produces no inequality: the certified real point of E_T lies in D_ell (R_d a rotation), the H_R curve of M56's second
zero crosses v = 0 into the hyperbolic region without any change of behaviour (Sec. 4.2), and the real cover is
populated alike on both sides.

## 3. The real picture in D_ell: single functions, pairs, triples

Setting: CORE10 (ACCEPTED engine, fact 73a41666): the stage-9 core core[0..4] in x = (s1v, s2v, nr2, nr3, ni2) with
(h0, g0, s0) symbolic, and the informative stage-10 rows core[8] = c F1, core[5] = c F2, core[9], core[6] (with them
the span of F1..F4) and core[17] (CORE10's fifth; M63 REVIEW verdict 9). A real zero of core[0..4] with h g s != 0 is
a real invariant stage-9 jet.

**3.1 Parity argument (hand; CLAIM given msolve's real boxes).** Let P0, P1 lie in one component of the complement
of the planes h, g, s, h - s, 4h + 5g, g - 2h, 2h + s (guards and degree drops), joined by a path in it. Over the
path the real cover is a compact real curve (degree 536 constant); its arcs join points over the two ends or two
points over one end. If f has no real zero on it, both ends of an arc carry the same sign of f, so the number n_+ of
real fibre points with f > 0 has the same parity at P0 and P1. The prior-art logs give, in the component of (1, 6, 3/5),
(1, 20, 1/3), (1, 6, 1/10) (segments inside D_ell), parities of n_+ for core[8], [5], [9], [6], [17] equal to
(1,0,0,1,1), (1,1,0,0,1), (0,1,1,1,0): **each of the five rows has a real zero on the real cover inside D_ell**
(`s2_parity.py`, `runs/parity.txt`).

**3.2 Certified real zeros (Krawczyk in ball arithmetic, `m65_core.py`; margins about 1e-170 on boxes of relative
radius 2^-600; exact re-evaluation `runs/exact_check.txt`).** All have g s != 0 and g v > 0.

| Rows that vanish | (h, g, s) | g v | Other informative rows (log10 of \|f\| / f_abs) | File |
|---|---|---|---|---|
| core[8] | (1, 6, 0.600961421646) | 26.4 | -4, -5, -5, -5 | `runs/search_L1_r8.txt` |
| core[8] | (1, 6, 0.708751516242) | 29.0 | -6, -7, -7, -7 | same |
| core[8] | (1, 6, 0.412729252158) | 21.9 | -5, -6, -7, -7 | same |
| core[8], core[17] | (1, 6.42297168676, 0.375008308533) | 25.2 | -5, -6, -7 | `runs/chain_L2_from_r8_2.txt` |
| core[8], core[6] | (1, 6.79875546514, 0.337485997536) | 28.2 | -5, -6, -7 | same |
| **core[8], core[6], core[5]** | (1.3421813525, 11.6265047482, 0.265847879138) | 85.1 | core[9]: -6, core[17]: -6 | `runs/chain_L3_from_8-6.txt` |
| **core[8], core[17], core[6]** | (0.624914812888, 4.48604450999, 0.272087943969) | 13.8 | core[5]: -5, core[9]: -6 | `runs/chain_L3_from_8-17.txt` |

(The vanishing rows have relative size 1e-1325 at the polished points and 1e-394 at the stored 1300-bit points; the
others are 1e-4 to 1e-7, the typical size on the real cover.) The jets are well scaled: |x| <= 10 at both triples.

How they were found (the tracker is not certified; only the zeros are): `s3_search.py` (Newton from the real fibre
of (1, 6, 1) for one row, s free); `s4_chain.py` (pseudo-arclength along the real curve {stage 9, core[8] = 0} over
h = 1, watching the signs of the other rows; then along the real curve of a pair zero with h freed). Each located
zero is a regular zero of a square system (Krawczyk gives an invertible Jacobian on the box), so by the implicit
function theorem the single zeros lie on real surfaces, the pair zeros on real curves, and the triple zeros are
isolated real points of the 3-dimensional real cover: **the real zero sets have the expected dimensions 2, 1, 0.**

**3.3 What it says.** In D_ell, over R: F1 alone, a pair, and two different triples of independent combinations of the
five functions have common real zeros. So (i)_ell cannot follow from any three of the five functions; with M64's
count (a criterion from k functions fails on a set of dimension 3 - k) the real picture repeats the complex one
through k = 3, which is as far as existence of zeros can be tested. Quadruples (expected empty, I24) and the full
system (empty iff (i)) cannot be decided by a search; at the two triple zeros the remaining two rows are far from 0.

**3.4 Counts and scaling.** Real points of the 536: 55 (on h = s, of 535), 66, 64, 74, 86, 106, 74 at the seven
elliptic points, 86, 72, 80, 60 at the four hyperbolic ones, 66 at the parabolic one (prior art): no visible
dependence on the region. In CORE10's coordinates the real sheets reached by the tracker have |x| from 1 to 4e5;
in M40's kernel coordinates the jets on the two H_R curves have max |y| from 8e5 to 2e13 (K46); all computations
here are in ball arithmetic at 300 to 4400 bits, none in float64.

## 4. U4: E_T(R), and what (R_A) means over R

**4.1 The certified point.** Model: M40's model lifted to Q by M56 (`swarm/M56/runs/qmodel.pkl`, read only): F = the
28 even conditions in the 28 even kernel coordinates y (free coordinates 0), M_I = [C_I | c_P | c_u] (28 x 28, M56's
26 columns I). System 'ET' (`m65_et.py`): unknowns (y, w, g, s) at h = 1, equations F(y; 1, g, s) = 0 and
M_I(y; 1, g, s) (w; v(y)) = 0 with v = (q + 4hs, -q + (g - 4h) s), q = 2 u2_200: 56 equations in 56 unknowns. A real
zero is a real invariant stage-9 jet y with v(y) in Pi(y) (M40 Sec. 0: Pi = {(a, b): C w + a c_P + b c_u = 0 for some
w}; no rank assumption on C is needed for this direction).

Result (`s9_et_cert.py`, `runs/etcert_ET1_k22.txt`; 3600 bits, box of relative radius 2^-500):

    (h, g, s) = (1, 2.987628171595727318093194120914423948418, 1.153860011850802221684247067700032171478),
    g v = 10.7646 > 0, g s = 3.447:  a point of D_ell;
    q = -9.00373709404669728703, r = 22.533541361268111043, v(y) = (-4.3882970466, 7.8356017241) != 0;
    Krawczyk PASS (largest margin 5.2e-143): exactly one zero of 'ET' in the box, Jacobian invertible on it;
    at the polished point: |S v| / (|S| |v|) = 1e-922, det S / |S|^2 = 1e-923, det C_JI != 0 (S = M56's 2 x 2 Schur
    complement, computed independently of w), exact rational re-evaluation of F at 1200 bits: 1e-354.

So **(R_A)(1, g, s) fails over R at this real jet, which lies in D_ell**; and since the Jacobian of 'ET' in
(y, w, g, s) is invertible there, the implicit function theorem in h gives a real-analytic arc of such jets:
**E_T(R) is a real curve through this point** (expected dimension 1, as over C; M40 Sec. 5).

Evidence: exact (interval certificate) on M56's Q-model, and a second engine (next paragraph); CLAIM overall until
refereed.

**Second engine (`s12_jetsys.py`, `runs/jetsys_ET1_k22.txt`; the recipe of M56 REVIEW verdict 1).** M40's jet map X0
(594 Taylor coefficients, 27943 terms) lifted to Q over 5 primes with a check prime; the polished point written as a
jet of `qslib.engines.jetsys` (JetSys, written from the definition of the witness system) at 2400 bits:
- all JetSys equations of levels <= 8 vanish (1e-697 or smaller; max |X| = 1e5.9); the odd coefficients are 0; the
  Jacobian has 380 odd rows, 385 even rows, none mixed (parity transcription);
- A_odd (380 odd rows x 343 odd unknowns of levels 3..9) has numerical rank 332 (one zero column, 10 dependent
  columns with remainders 1e-652; gap of 648 orders), the count of M56's referee; after elimination 48 rows remain;
- on them the columns c_P = J e_P, c_u = J e_u11 leave (r_P, r_u) = (-0.66493, -0.37239) and (0.69347, 0.38837) on two
  rows and 0 on 46 (rank 1: Pi is a line), and **v_P r_P + v_u r_u = 0 to 645 digits** on all 48 rows (control with
  the swapped vector: O(1)). The kernel direction (r_u, -r_P) is proportional to v = (-4.3883, 7.8356), and
  r_P / r_u = 1.7856 equals S_00 / S_01 of the Q-model.
So in the full system, written by an independent engine, [A_odd | c_P | c_u] has a kernel vector with
(dP, du11)-part v(y): v in Pi(y). (Numerical at 2400 bits, not an interval certificate; X0 is common to both legs but
is checked by the JetSys residuals.)

What ties the first leg to earlier refereed work: the bordered system 'H' (det S = 0 as M_I n = 0) converges quadratically to M56's
certified zero s* = 0.9746379668391487934 (20 digits agree) and reproduces sigma = sin(v, Pi) = 0.200846 and M56's
matrix S there; the E_T point lies on the same real curve of H_R /\ {h = 1}, followed from that zero by
pseudo-arclength (uncertified) down to g = 2.99, where sigma changes sign. A first run of the certificate failed
because my Jacobian missed dq/dg, dq/ds (Newton was linear, rate 0.014, to the same point); after the fix Newton is
quadratic and the test passes.

**4.2 The probe as a whole** (`s5_et_probe.py`, `s7_et_arc.py`; about 50 min of CPU of the 2 h allowed). On h = 1:
- curve of H_R through M56's zero k22: from s -> 0 at g = 20.16 down through (6, 0.9746) to the E_T point at
  g = 2.988: sigma = +0.37 ... +0.20 ... 0; all of it in D_ell (g v >= 10.7);
- curve through M56's zero k34: from s -> 0 at g = 3.91 through (6, 0.8149), up to g = 10.5 and back to
  (3.76, 2.05): sigma in [-1, -0.21], no zero. Towards s -> 0 it crosses v = 0 (g v from 31.6 at M56's zero to -0.7)
  with no change of behaviour.
  At (3.76, 2.05) the tracker shows a sign flip of sigma without passing through 0 (-0.250 to +0.251) and Newton on
  'ET' diverges: a tracker artefact (uncertified path), not a point of E_T.
- Newton on 'ET' directly from M56's zero k22: no convergence (26 iterations, `runs/etn_k22.txt`); the continuation
  was needed.

**4.3 Second model: the same jet in CORE10** (`s11_transport.py`, `runs/transport_ET1_k22.txt`). msolve's real fibre
at (1, 3, 23/20) (72 real points), Newton to (1, g, s) of 4.1: 57 distinct real fibre points; exactly one has

    nr2 = -4.501868547023348643483 = q/2,     ni2 = -11.26677068063405552134 = -r/2

(20 digits; the next candidate is 1.7 away; dictionary of M63 Sec. 6). Krawczyk PASS for it. So the real jet exists
in both models with the same invariants. **All five informative stage-10 rows are certified non-zero there** (signs
+, +, -, +, +; relative sizes 1e-7.5 to 1e-10.9, parameters as the certified ball): stage 10 excludes the jet, as (i)
says, although the stage-9 mechanism is silent. This is U4 in one example: over R as over C, where (R_A) fails the
obstruction sits in the other three dimensions of the cokernel.

**4.4 What (R_A) means** (hand reading of M63 Sec. 3, 5 and M40 Sec. 0; the dimensions are counts, not checked on
the model; heuristic where marked). Work modulo the four odd directions that enter no condition (rank C = 26). Let
X_0 be the odd tangent vectors of the stage-8 scheme at y (9-dimensional if the 19 rows of stages <= 8 are
independent), M_0 the nine stage-9 rows on X_0, pi : X_0 -> k^2 the second-jet part (dP, du11), X_f the fibre
motions (4-dimensional image, pi(X_f) = 0), xi_0 the re-centring vector (pi(xi_0) = v(y), M_0 xi_0 = -b). Then y extends to stage 10 iff
M_0 xi_0 lies in M_0(X_f), i.e.

    y extends   <=>   xi_0 in X_f + ker M_0.

Off H, ker M_0 = 0 and pi(xi_0) = v != 0: no extension (M40's rigid case). On H, ker M_0 = <n> is a line and

    y extends   <=>   [xi_0] is proportional to [n] in the 5-dimensional space X_0 / X_f :

**four collinearity conditions on the surface H** (1 + 4 = 5 = the five functions; one linear combination of
F1..F5, the left null vector of M_0, vanishes identically on H). (R_A) is the pi-component of this collinearity:
v(y) not parallel to pi(n) = Pi(y). In the Z/2-picture of M40 Sec. 6 (heuristic: not checked that the kernel vector
integrates to a branch) H is where non-invariant stage-9 jets branch off the invariant family in the direction n,
and "y extends" says that the axis, which must leave the invariant family at speed (P + s1)' = g s != 0, leaves it
along that branch. In M37's terms (Sec. 2.3) the pi-component compares the geodesic curvature of the shape curve at
its crossing of gamma with the value fixed by the branch direction.
Over R nothing changes: H_R is a real surface, n a real line field on it, sigma = det[v, pi(n)] a real function
with a sign change (4.1); E_T(R) is its zero curve. No sign, parity or definiteness was found in sigma, and by 4.1
there is none on D_ell.

**4.5 A walk along E_T(R)** (`s13_et_curve.py`, `runs/etcurve_ET1.txt`; numerical: continuation in h of the system
'ET' at 400 bits from the certified point, not certified; 110 points). The curve was followed for h from 0.405 (where
it turns back in h) to 1.807: (g, s) runs from (1.48, 0.64) to (6.40, 1.68), g v from 3.2 to 37.7, **all of it in
D_ell**; it crosses the plane h = s near h = 1.42 without incident. At every step the CORE10 jet, continued
independently by Newton on the stage-9 core, has nr2 = q/2 and ni2 = -r/2 (to the 16 digits printed): the two models
stay matched along the curve. The five stage-10 rows keep the signs (+, +, -, +, +) on the whole arc except that
**core[6] changes sign between h = 0.4527 and 0.4431** (near (g, s) = (1.270, 0.764); its relative size drops to
1e-13 there): numerically, a real jet in D_ell with v in Pi at which one more stage-10 function vanishes. The other
four rows stay away from 0 (1e-8 to 1e-12 relative). So on E_T(R), as the count says for a curve, single further
functions vanish at isolated points and nothing more was seen.
(The CORE10 sheet of this jet is very sensitive to the parameters: a step of 5e-3 in h loses Newton, steps of 5e-4
with a secant predictor work.)

## 5. What failed, and dead ends

- Newton from real fibre points for three rows at once (8 x 8 system): no convergence (5 of 5 starts). Replaced by
  the chain single -> pair -> triple.
- Natural-parameter continuation of H_R in g with a relative jump filter: three false "folds" (a coordinate crossing
  zero). Pseudo-arclength with level-wise scales works. The same per-coordinate relative scaling stalls `s4_chain.py`
  after some zeros (the run from the pair (8, 6) stalled after its triple); the located zeros are unaffected.
- No sign statement was looked for beyond the prior art's LP (K66); no Positivstellensatz search, no plane
  elimination, no cluster request.
- The stored E_T point: `runs/etcert_ET1_k22.json` (1200-bit rationals: y in M40's kernel coordinates in the order
  of M56's QModel.U, then w, g, s). The JetSys leg is numerical (2400 bits); an interval version was not written.
- Not done: mapping of H_R or E_T(R) (the brief: interpret, do not map); real zeros of quadruples (not decidable by
  search); the hyperbolic region beyond the prior art's counts.

## 6. What this says about the structure (graded)

1. **(i) is a transversality statement over R exactly as over C** (certified on examples; heuristic as a general
   statement). The incidence structure of M40 / M63 / M64, H a surface, E_T a curve, zero sets of k functions of
   dimension 3 - k, has real points in D_ell at every level k <= 3 and at H and E_T. Nothing in the real picture is
   emptier than the count predicts. So the reason for (i), if it holds, is the margin 2 of an overdetermined system,
   not a positivity; and a proof for all real parameters has to control the same coincidences as a complex one.
2. **Reality enters Theorem 1 after (AX), not inside it** (proved parts: M32 Corollary 3, M24 Lemma K). The pointwise
   statement is blind to the sign of det Q; the global statement (closed axis, nested tori) is where definiteness
   acts. The scope reduction to D_ell is the trace that this leaves on (AX): a smaller domain, no new tool.
3. **Why K8 has no analogue here** (heuristic, structural): the complex exceptions of the project sit on isotropic
   loci of weight-2 quantities; on the fixed locus of the half-turn these quantities have one real component and
   their norms are squares. The invariant family has no isotropic directions to lose.
4. **The two halves of the cokernel behave alike over R** (certified on one example; the walk of Sec. 4.5 is
   numerical): the 2-dimensional quotient seen by re-centring (v, Pi) and the 3-dimensional rest each vanish on real
   jets (E_T(R); triples of rows); at the certified E_T jet all five rows are non-zero, and along E_T(R) one row
   changes sign once on the arc followed.
5. **U5** (no F_p-point of E_10): the real results add one remark. Since E_T(R) is a real curve and each further
   function vanishes at real points of the cover, emptiness of E_10(R) is not forced by any sign; E_10 is "empty by
   count" over R as over C, or non-empty in codimension-2 coincidences that no method of this lane can see.

## 7. New ideas, and observations not explained

Ideas:
- **N1. (i) as four collinearity conditions on H** (Sec. 4.4): y extends iff [xi_0] is proportional to [n] in
  X_0 / X_f. Possible use: on H the five functions satisfy one linear relation (the left null vector of M_0), so a
  plane elimination could add det S (or the bordered null-vector system) and drop one function; or study the
  collinearity on the curve E_T, where only three scalar functions on a curve are left. Not tested for cost.
- **N2. Certified real work on the CORE10 cover is cheap** (`m65_core.py`: 0.2 s per evaluation of an 8 x 8 system
  and its Jacobian, Krawczyk in seconds). Possible uses: (a) a certified exclusion of real stage-10 jets over a
  compact box of D_ell (Krawczyk with parameter intervals on every real sheet; the wedge form of D_ell makes boxes
  natural); it cannot reach the boundary planes and infinity, so it is evidence, not (i)_ell; (b) real points of
  E_10-candidates if a later lane finds a curve where four functions nearly vanish; (c) the same tools on the
  (ii-a) cover (two parameters).
- **N3. Where positivity could matter: the general family.** In (AXG'_L), (A*_L) the pivots of M63's structure are
  complex numbers (strain s1 + i s2, (s1 - P) + i (s2 - T), ...), whose norms are definite forms; complex exceptions on
  their isotropic cones would be invisible to real jets. An isotropy audit of M36's Y' and of (A*_L) (is Y' attached
  to an isotropic cone over C? is Y'(R) only the pitchfork branch through H_R?) is the natural sequel; M56's and this
  lane's real points of H_R are starting points for the pitchfork question (M40 Sec. 6, step 5).
- **N4. The rotating frame.** On D_ell the flux form g x^2 + v y^2 and the Euclidean form x^2 + y^2 define two
  conformal structures on the normal plane (M37's z and z_*, at hyperbolic distance |log(g/v)|/2). All structures on
  record are written in the Euclidean frame. A Hermitian structure (coefficients of zeta_d^a conj(zeta_d)^b related by
  conjugation, positivity of angular averages) exists only in the flux frame and only for d > 0; whether the
  stage-9 cover or the five functions simplify there was not tested. It is the one place where a real identity could
  still hide, and it would have to be a jet-dependent (Positivstellensatz-type) identity by Sec. 3.

Observations not explained:
- **O1.** Both curves of H_R /\ {h = 1} followed here end at s -> 0 with g != 0 (g = 20.16 and g = 3.91): H_R reaches
  the plane s = 0. What these limit jets are on s = 0 (points of E_q? of {Omega_0 = 0}?) was not examined.
- **O2.** On the k34 curve sigma stays in [-1, -0.21] over a long arc and touches -1.0000 (v orthogonal to Pi) near
  (5.13, 0.515); on the k22 curve it is monotone in g. No reading.
- **O3.** The tracker artefact at (g, s) = (3.76, 2.05) on the k34 curve (sign flip of sigma without a zero, step
  sizes collapsing): possibly a crossing of two branches of H_R or a jump of sheets. Not resolved.
- **O4.** The five rows at the certified E_T jet have relative sizes 1e-7.5 to 1e-11, smaller than the median on the
  real cover (1e-5 to 1e-7), and stay so along E_T(R). Whether stage-10 rows are systematically small on H (one
  combination vanishes there, Sec. 4.4) was not examined.
- **O5.** Both non-rigid real jets examined closely sit near folds or on very sensitive sheets of the real cover
  (M56: y* is 0.003 in s from a fold; here: the CORE10 sheet of the E_T jet moves by 10 % for a change of 5e-4 in h).
  H concerns the odd Jacobian, folds the even one; no relation is known. Possibly a coincidence of two sheets.

## 8. Suggested next routes

1. Referee: the E_T point (Sec. 4.1: certificate, JetSys leg, CORE10 transport); then the status of (R_A) over R
   (fact 45dd7b17) can change from "open" to "fails at a certified real jet in D_ell"; and the scope statement of
   `scope.md` (a short read).
2. Record the scope: Theorem 1 needs (AX)_ell only (fact 80cae07b / 73f54d5f could carry the note); any later real
   or certified-numerical method works on the wedge g > 0, v > 0.
3. Do not brief another real-mechanism lane for (i) (K66 stands, now with E_T(R) and the triples); the open real
   question worth a lane is N3 (general jets), and N1 as a formulation test for the plane eliminations.
4. I24 over F_p remains meaningful only for quadruples; triples have zeros (over R: certified here).

## 9. Files and commands (all in `swarm/M65/`; logs are `.txt`)

- `scope.md` (item 1); `s1_scope_check.py`, `runs/s1_scope_check.txt`.
- `s2_parity.py`, `runs/parity.txt` (parity table from the prior-art logs).
- `m65_core.py` (FastPoly, Newton, Krawczyk on CORE10; selftest against exact arithmetic), `s3_search.py`,
  `s4_chain.py`, `s8_exact_check.py`; `runs/search_L1_r8.*`, `runs/chain_L2_from_r8_2.*`, `runs/chain_L3_from_8-6.*`,
  `runs/chain_L3_from_8-17.*`, `runs/exact_check.txt`.
- `m65_et.py` (systems 'H', 'Hg', 'ET' on M56's Q-model), `s5_et_probe.py`, `s6_et_newton.py`, `s7_et_arc.py`,
  `s9_et_cert.py`, `s10_fibre.py`, `s11_transport.py`, `s12_jetsys.py` (second engine; `runs/jetsys_ET1_k22.txt`;
  its cache `work/x0_Q.pkl` is not in git, rebuilt in 95 s); `runs/etarc_*.txt/.json`, `runs/ET1_k22.json`,
  `runs/etcert_ET1_k22.txt/.json`, `runs/fib_1_3_23o20.boxes.txt`, `runs/transport_ET1_k22.txt`; `s13_et_curve.py`,
  `runs/etcurve_ET1.txt` (walk along E_T(R)); first attempts in `runs/old/`.

    swarm/sw run M65 swarm/M65/s1_scope_check.py
    swarm/sw run M65 swarm/M65/s3_search.py 8 s h=1,g=6 swarm/M65/prior/fib_1_6_1_msolve_real_boxes.txt 1,6,1 --only 2,3,5 --tag L1_r8
    swarm/sw run M65 swarm/M65/s4_chain.py swarm/M65/runs/search_L1_r8.json 2 g --steps 300 --tag L2_from_r8_2
    swarm/sw run M65 swarm/M65/s4_chain.py swarm/M65/runs/chain_L2_from_r8_2.json 1 h --steps 100 --tag L3_from_8-6
    swarm/sw run M65 swarm/M65/s4_chain.py swarm/M65/runs/chain_L2_from_r8_2.json 0 h --steps 500 --tag L3_from_8-17
    swarm/sw run M65 swarm/M65/s7_et_arc.py swarm/M56/runs/cert_1_6_1_m2o5_k22.json -1 3000 --tag k22_m    # 2 min
    swarm/sw run M65 swarm/M65/s9_et_cert.py swarm/M65/runs/ET1_k22.json                                   # 10 s
    swarm/sw run M65 swarm/M65/s12_jetsys.py swarm/M65/runs/etcert_ET1_k22.json                            # 3 min
    swarm/sw run M65 swarm/M65/s10_fibre.py 1,3,23/20                                                      # msolve, 3 min
    swarm/sw run M65 swarm/M65/s11_transport.py swarm/M65/runs/etcert_ET1_k22.json swarm/M65/runs/fib_1_3_23o20.boxes.txt -9.0037370940466972870 22.533541361268111043

(`swarm/M56/runs/qmodel.pkl` is not in git: rebuild it with `swarm/sw run M56 swarm/M56/m56_qmodel.py 15`, 2.5 min.)
No cluster request is pending. No process of this lane is running.

## 10. Candidate entries for the knowledge base and the fact graph (for the orchestrator)

- K66 (rewrite): (AX)(i) over R. Besides det S (M56): each stage-10 function, pairs and triples of them have certified
  real zeros in D_ell, and E_T(R) is not empty (certified point in D_ell, second engine JetSys, CORE10 transport). So
  neither transversal rigidity, nor (R_A), nor any criterion from at most three of the five functions holds over R,
  also not on the region Theorem 1 uses. Reopen only with a jet-dependent (Positivstellensatz-type) identity in hand.
- New lesson [real][brief]: Theorem 1 needs (AX) only where the flux Hessian at the crossing is definite:
  g (g - 4h + 4s) > 0 for (i), g (g - 4h) > 0 for (ii). State the scope of a finite statement by the theorem that
  uses it; p0 = (1, -2, 3/2) lies on the boundary v = 0 and is not needed.
- Tool pitfalls [num]: (a) Python `max()` and `<` on overlapping arb balls are not order relations (a maximum over
  balls returned the first element; printed -inf): compare log10 of midpoints or use arb's certain comparisons one
  by one. (b) Trackers with per-coordinate relative scales stall or report false folds when a coordinate crosses
  zero: scale by groups. (c) An inexact Jacobian shows as linear Newton convergence with a fixed rate (0.014 here)
  and a failing Krawczyk test at a correct zero: print the convergence history. (d) Wall-clock limits fire after a
  session pause: limit CPU time.
- Facts: (R_A) over R [45dd7b17]: evidence for "fails over R at a certified real jet in D_ell" (after refereeing);
  (AX)(i) [73f54d5f] and Theorem 1 [80cae07b]: note on the scope D_ell (after refereeing `scope.md`).
