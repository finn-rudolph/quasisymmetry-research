# X89 REVIEW: N = 0 at every complex profile

Referee: Claude Opus 5.5, 2026-12-06 (22:09 onwards), cores 0-9. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `NOTES.md`,
`result.md`, `proof.md` (all 178 lines, line by line), and the scripts the proof rests on, all read in full:
`generators.py`, `lifts.py`, `state_ranks.py`, `branch_rank.py`, `radial.py`, `collision_faces.py`,
`collision_certificate.py`, `axis_layer.py`, `state_certificate.py`, `verify.py`. Sources checked: X88 `proof.md`
§1-4, `raw.py`, `top.py`, X88 REVIEW (own engine), graph facts [866bc8b6], [bd5c8b3e], [5d4db2d5], [a282cf5c],
[30ee138c], [29f45d4d], M145 REVIEW verdict 8. Every file the lane cites as evidence is in git (`git ls-files`).

**Headline.** The proof is correct and complete. **N = 0 holds at every complex profile, h_F = 0 and omega_F = 4
included, with no exceptional set: ACCEPTED (exact).** I found no mathematical error. The 24 rows were re-derived by
a second exporter (X88's lane engine `raw.py`, not the X88 referee's `own.py` that X89 used) and agree with the lane's
rows **exactly**, symbolically in all 13 profiles. The lane's verifier reruns identically in 54 s. My own code
reproduces the closed fibre (Singular, characteristic 0), the boundary syzygies, the 3x3 matrix, the g = k = 0
identity, the guards (flint), and **both universal symbolic steps**: the face polynomials at q (my own
implementation of the quadratic-algebra Newton iteration, symbolic in all 13 profiles and at 10 rational cases) and
the four-jet ranks at the conic branch points (my own fraction-free elimination over Q[t,c,d, profiles] in a different
formulation, 70 columns instead of 35). Mod two primes, Singular confirms the predicted local structure at 9 profile
cases and on both radial lines. The result replaces the
threefold prime tree under (T) by one uniform argument with a three-way profile split; it is uniform, but not yet
"readable by hand": two of its steps are symbolic certificates (below, "How far the aim is reached").

## Reruns and own checks

All from the repository root, `swarm/sw run X89 ...`, SW_MEM_GB=2. Transcripts in `swarm/X89/review/`.

| What | Command | Time, memory | Result |
|---|---|---|---|
| Lane verifier (run from a temporary copy of the lane scripts, deleted afterwards; only the X88 import path adjusted for the copy's depth) | `swarm/X89/verify.py` | 54 s | **identical** to `verify.txt`, including the 24 row sha256 (`review/rerun_verify.txt`) |
| **Second exporter of the 24 rows** | `review/indep_rows.py` | 23 s, < 0.5 GB | **ALL 24 ROWS EQUAL** to the lane's (`review/indep_rows.txt`) |
| Boundary, syzygies, 3x3 matrix, g = k = 0 identity | `review/indep_checks.py boundary` | 25 s | all as stated (`review/indep_boundary.txt`) |
| Closed fibre, both directions | `review/indep_checks.py closed C0 D0 global` (and `J`) | 32 s each | degree 42 on the cover, local length 7 at each of p_v, p_u, q, char 0 (`review/indep_closed.txt`) |
| Guards | `review/guards_flint.py` | < 1 s | as stated (`review/guards_flint.txt`) |
| Local structure at a random position, 9 profile cases | `CHAR=32003` and `65521`, `review/indep_checks.py branch ...` | 25 s per prime | as predicted, every case (`review/indep_branch.txt`) |
| Chart a = 1 on both radial lines, 6 cases, 3 points each | `CHAR=32003` and `65521`, `review/indep_checks.py qpos ...` | about 25 s per call | as predicted, all 72 runs (`review/indep_qpos.txt`) |
| **Own collision analysis at q**, 10 rational profile cases | `review/indep_face.py rand 3 5 ...` | 67 s | the printed faces P, Q reproduced in every case (`review/indep_face.txt`) |
| **The same, symbolic in all profiles** | `review/indep_face.py symbolic` | 157 s, < 0.4 GB | all three faces reproduced exactly, all 13 profiles symbolic (`review/indep_face_symbolic.txt`) |
| **Own four-jet ranks, symbolic, 70 columns** | `review/indep_jets.py v` (and `u`) | 22 s each | dimensions 17, 10, 16, 17 at both centres (`review/indep_jets.txt`) |

**The second exporter** (`review/indep_rows.py`, 125 lines; it compares against the lane's rows in the ignored
`swarm/X89/scratch/rows`, written by the lane's `generators.py`). The field (C3 solved for (r_2+s_2)/2, W11 for D eta)
and the sectioned raw rows come from X88's lane engine `raw.py` (section K = 1). The lane's rows come from the X88
referee's `own.py` (section Kb = 1, its own field solve). The jets r_j = (D+u)^(j-1) u through j = 6, the
substitution, 6H_03 with D, and the charged derivatives D + m(a - 2c) for the level-five outputs are written here.
Both engines read only the raw inputs (`X64/lane/polys/C3.txt`, `X73/brief/res_L45.json`; the latter now has two
symbolic derivations from the PDE, M145 REVIEW). The comparison is exact, coefficient by coefficient, with all 13
profiles symbolic and delta = 1. Earlier cross-checks of `own.py` covered only the state-leading and the
velocity-leading parts; this one covers the full rows, which the profile-dependent steps of the proof (§3, §5) use.

**Not done.** A characteristic-0 run of the local colon lengths (Singular's local and global quotients over Q ran out
of memory or time on this workstation); the colon checks are mod 32003 and 65521 (CLAIM-level cross-checks of
statements the lane proves exactly). A Singular run over F_p(z) on a whole radial line did not finish in 25 min and
was replaced by three random points per line.

## Verdicts

### 1. The theorem (N = 0)

**Statement.** Fix the 13 complex profile constants and w_0 != 0 (delta = 1 by the dilation). At the generic point
of the position torus, h lies in the radical of the homogeneous ideal I of X88's 24 rows on the cover eta = 2 w^2.
Equivalently the affine part of X_P is empty. No exceptional profile set. This is [866bc8b6] exactly as posed (not
the weaker "a h != 0" variant).

**Grade: ACCEPTED (exact).** The architecture, read line by line:

1. **Radial family (§1).** (t,c,d) = (1,C,D)/z, velocities divided by z, row i divided by t^nu c d and multiplied by
   z^{d_i}. Regularity at z = 0 is X88's state-degree bound: b_i = d_i + nu_i + 2 for all eight outputs (checked
   against X88's table). The h = 0 form is b_i(a,u,v,eta,G) with G = (omega_F - 4) z^3/(16CD); the z = 0 form is the
   profile-free state limit. Correct.
2. **Relation lifting.** For a syzygy sum A_i b_i = 0 in Q[a,u,v,eta,G], (1/h) sum A_i P_i is polynomial and lies in
   I : h. Correct; the five syzygies were rechecked on my own boundary forms.
3. **Closed fibre (§2), verdict 2.** Three points of length 7 each before the cover.
4. **Finite family (§2, end).** Z = V(J) over A = C[[C-C0, D-D0, z]] is proper with finite closed fibre, hence finite
   (upper semicontinuity of fibre dimension, properness, every neighbourhood of the closed point of a local base is
   the base). B = B_{p_v} x B_{p_u} x B_q over the complete local A; each summand has generic rank <= 7 (14 on the
   cover) by Nakayama. Y = V(I : h) is closed in Z, its generic fibre is the colon scheme of the generic fibre
   (flatness of localization), and it contains every affine point. K_A contains C(t,c,d) via z = 1/t, C = c/t,
   D = d/t; radical membership descends. Correct.
5. **p_u, p_v (§3), verdict 3.** Length >= 7 of Y at the section, so the summand is exhausted by the section.
6. **q (§4-5), verdict 4.** The summand has generic rank 0, or rank 1 supported at h = x = 0 when g = k = 0.

Points I checked that the text states briefly:
- **h = 0 restriction at q (§4, l. 98).** The text says "uniqueness identifies them". A cleaner reason: rows 0, 3, 6
  at h = 0 lie in the boundary ideal (6) of X88, whose local algebra at q over A is A[x]/(x^2 - Ux), free of rank 2;
  a surjection between free rank-2 A-modules is an isomorphism, so s_1 = U, s_0 = 0, v = U - x, eta = x - U/2 at
  h = 0. Then every remaining row is h(A_i + B_i x), because X88 shows the chart ideal (6) persists through both
  prolongations (my own check: all 24 boundary rows vanish on x^2 = Ux, v = U - x, eta = x - U/2).
- **The colon in the quadratic algebra.** Since h is a non-zero-divisor in Lambda = A[[h]][x]/(x^2 - s_1 x - s_0),
  (h M) : h = M. So V = Lambda/M, as stated, and the same holds after restriction to the line (this also shows that
  computing the colon on the line gives the line fibre of V).
- **The valuation argument.** For weights (4,5): every term has 4i + 5j >= 40, so i + rj >= 10 + j(r - 5/4); the pure
  h^8 term is the unique lowest for 0 < r < 5/4, the pure z^10 term for r > 5/4 and for h = 0; at r = 5/4 the leading
  coefficient c of h/z^{5/4} gives a common root c^4/k of P and Q. The same with (2,3), 24, 21 and 3/2. Correct.
- **g = k = 0.** The section h = x = 0 exists over all of A because A_i(z,0) = 0 at all positions (symbolic t, c, d)
  and s_0 = 0 at h = 0; every D_1j is then divisible by h; D_*/h has a unit value at every point of the line fibre
  (its z^9 coefficient is a nonzero multiple of Q(0,0) = -5670), so D_* forces h = 0; B_1(z,0) != 0 (z^3 coefficient
  18) forces x = 0. Line rank <= 1, generic rank >= 1. Correct.

### 2. The closed fibre (§2)

**Statement.** At z = 0 and either direction (C0,D0) = (3,5), (2,3), the corrected scheme V(J_0) (24 state rows and
5 lifted relations) is finite of length 42 on the cover, three points p_v, p_u, q of length 14 each (7 before the
cover).

**Grade: ACCEPTED (exact).** Upper bound: nonzero integer minors of orders 399 (degree 9), 161 and 203 (degrees 10,
11 after a = -u-v); the monomial counts 420, 161, 203 are right; the induction "zero in degrees 10, 11 implies zero
from 10 on" uses the weights 1, 2 correctly. Lower bound: hT_n has length 17 - 10 = 7 (p_u, p_v, n = 4) and 9 - 2 = 7
(q, n = 5), and R/J_0 maps onto it because h J_0 is in I_0. Reruns identical. **Independent:** from my own exporter's
rows I built the state limit and the five corrected generators myself and ran Singular in characteristic 0: degree 42
on the cover (`mult`, dim of the cone 1) and local length 7 of J_0 at each of the three points (local ordering ds), at
both directions. This is a different computation from the lane's (direct local standard bases instead of Macaulay
minors plus truncated jets).

This also settles what [29f45d4d] (b) lists as missing for X78's corrected model ("an own recomputation of the
corrected ideal and its length"), for X89's five lifts.

### 3. The conic branch points p_u, p_v (§3)

**Statement.** At the generic position of every fixed profile, the four-jet quotients T_4, T_4/h, T_4/h^2, T_4/h^3 at
p_v and at p_u have dimensions 17, 10, 16, 17; hence I : h, I : h^2, I : h^3 have local lengths 14, 2, 0 at each of
p_u, p_v on the cover, and the summands of Y at p_u, p_v contain no affine point.

**Grade: ACCEPTED (exact).**
- **Upper rank bounds at every profile** (`branch_rank.py`, read in full). Row 0 has a constant linear eta
  coefficient at the centre (after the position unit), so eta is solved through order 4 with polynomial coefficients;
  with a, the slope, eta rescaled by (tcd)^4 and h by (tcd)^8 every coefficient is a polynomial in t, c, d and the 13
  profiles (the code asserts it). The echelon is exact Gaussian elimination over Q(t,c,d,profiles) with distinct
  leading monomials, so its pivot count is the rank over the function field; all larger minors vanish identically
  and stay zero under every specialization. All multipliers of each row that can reach degree 4 are included.
  Ranks 18, 25, 19, 18 out of 35 columns, both charts; rerun identical.
- **Lower rank bounds** from the closed fibre by semicontinuity over A (the radial scaling multiplies h by a unit in
  the slope charts). Correct.
- **Lengths.** hO maps onto hT_4 (length 7), Y's local ring at the section is hO, and the summand has rank <= 7; so the
  map is an isomorphism and h^2 O, h^3 O have lengths 1, 0. Correct.
- **Own symbolic re-derivation** (`review/indep_jets.py`, my rows, another formulation): no elimination of eta and no
  rescaling of variables; all 24 rows in the chart (70 columns, 780 truncated multiples), each row multiplied by one
  monomial in t, c, d; fraction-free elimination over Q[t,c,d, 13 profiles]. Ranks 53, 60, 54, 53, i.e. dimensions
  17, 10, 16, 17, at p_v and at p_u. So the universal lower bound dim T_4 >= 17 (and >= 16 for T_4/h^2) holds by a
  second exact computation.
- **Cross-check** (mod 32003 and 65521, my rows, Singular, random position (2/3, 5/7, -3/11)): in each of 9 profile
  cases (random; all zero; h_F = 0; g = 0; k = 0; g = k = 0, with and without h_F = 0; X73's curvature ends; g = 6/47
  with k = 0) the four-jets are 17, 10, 16, 17, the global chart v = 1 (u = 1) has I : h, I : h^2,
  I : h^3 of lengths 7, 1, 0 supported at p_v (p_u), and the affine chart is empty.

### 4. The collision point q (§4-5)

**Statement.** Near q the residual algebra V is finite over A; its generic rank is 0 unless g = omega_F - 4 and
k = 2 l_FG + omega_F omega_G both vanish, and 1, supported at h = x = 0, when g = k = 0. The face data: for k != 0
(direction (3,5), weights (4,5)) F and D_12 start with k^2 P(H^4/k), H^3 k Q(H^4/k), P, Q with constant
coefficients; for k = 0 (weights (2,3)) F and D_* = 20 D_12 - 9 D_14 + 9 D_17 start with P(H^2,g) and H Q(H^2,g); the
guards E = P(0,g) Res_Y(P,Q) at the two directions have gcd g^2.

**Grade: ACCEPTED (exact).**
- **Presentation.** The 3x3 matrix over the dual numbers (columns P_v, P_eta, P(x,-x,x)/x^2 at the base point) has
  constant part [[45,0,-4],[-414,-18,-20],[396,-18,20]], det -90720, upper-left minor -810; the x^2 coefficient of the
  eliminated third row is det/minor = 112 != 0 (Schur complement), so Weierstrass gives the monic quadratic. Matrix
  and determinant recomputed from my own boundary forms.
- **`radial.py`** read in full: the weighted truncation is consistent (all weights of z, h positive, profiles weight 0,
  x a basis element, so truncated products are exact through the cut); the Newton step uses the weight-0 inverse over
  the dual numbers, which is valid degree by degree; the pivots vanish through the top weight and every other
  remainder is divisible by h, both asserted. `collision_certificate.py` asserts that F, D_12 (resp. F, D_*) have no
  term below weight 40, 35 (resp. 24, 21), that only k (resp. only g) occurs on the face, and that the leading
  coefficients in Y are numbers, so the resultants are valid for every g.
- **Own implementation** (`review/indep_face.py`, my rows, my own Jacobian: the 6x6 linear part is extracted from the
  rows, not taken from the lane's dual-number columns). At 10 rational profile cases (random; g = 0; h_F = 0; k = 0 at
  both directions; all zero; X73's curvature ends; g = 6/47 at (2,3); g = 15/164 at (3,5); g = k = 0): for k != 0, F
  and D_12 have no term below weight 40, 35 and their faces **equal** k^2 P(H^4/k), H^3 k Q(H^4/k) with the printed
  P, Q; for k = 0, F and D_* have no term below weight 24, 21 and their faces are the printed P(H^2,g), H Q(H^2,g)
  times one profile-independent constant per direction (1/5880000 and 16/875 at (3,5), 1/3763200 and 1/2800 at
  (2,3)); the single minors D_12, D_14, D_17 do not have this property, which is why the combination is needed; at
  g = k = 0 (that sample), B_1(z,0) = 18 z^3 - (179/24) z^4 + O(z^13) and A_i(z,0) = 0 through the computed weight.
  **Symbolic** (`indep_face.py symbolic`: omega_F = 4 + g, l_FG = (k - omega_F omega_G)/2, m_FGG = b - omega_F l_GG,
  the other ten profiles as indeterminates): at (3,5) with k free, F and D_12 start at weights 40 and 35 with faces
  **identical** to k^2 P(H^4/k) and H^3 k Q(H^4/k); with k = 0, at (3,5) and at (2,3), F and D_* start at weights 24 and
  21 with faces equal to the printed P(H^2,g), H Q(H^2,g) times one rational constant, while each single D_1j face
  involves other profiles; the z^3 h^0 coefficient of B_1 at g = 0 is the number 18 at (3,5) (9 at (2,3)). This is
  an independent re-derivation of the universal step at q: other code, other rows exporter, other Jacobian.
- **Guards** recomputed with flint (not sympy): P(root Q)/P(0) = 3579721133916709935803/2575906572970517190075;
  P(0,g) = 49 g^2 (43g+42)(47g-6) and 49 g^2 (22g+15)(164g-15); both resultants of degree 12 with Res(0) != 0; gcd of
  the two guards c g^2.
- **Conclusions at sample points** (mod 32003 and 65521, my rows, Singular): on both radial lines (3,5) and (2,3), at
  z_0 = 1/7, 2/11, 5/13, in six cases (random; g = 0; k = 0; g = k = 0; g = 6/47 and g = 15/164 with k = 0) the affine
  chart is empty and the colon I : h has no point with a != 0, except one reduced point at q (length 1 before the
  cover) exactly when g = k = 0.

### 5. Local structure and Hilbert polynomials (§6)

**Statement.** On the cover, I : h has length 14 at each of p_u, p_v, plus 2 at q iff g = k = 0; I : h^2 has length 2
at each of p_u, p_v; I : h^3 is irrelevant. At g = k = 0 the local algebra of X_P at q is K[x,h]/(x,h)^2 before the
cover and K[w,h]/(w^4, w^2 h, h^2) on it; at g = 0 != k it is K[w]/(w^4); at g != 0 the four boundary points are
reduced. Hilbert polynomials 4n + 54, 4n + 58, 4n + 60 for g != 0; g = 0 != k; g = k = 0.

**Grade: ACCEPTED (exact)** for the lengths and the Hilbert polynomials (exact sequence of multiplication by h with
X88's boundary polynomials 4n + 26 over Q(G) and 4n + 30 at G = 0). **Accepted** for the local algebras (short
argument, read: hx = h^2 = 0 from M = (x, h), s_0 = O(h^2), s_1 = O(h)). The mod-p samples of verdicts 3 and 4
agree (length 1 at q before the cover exactly in the g = k = 0 cases), and so do the brief's mod-p lengths 28, 28, 30
of I : h (`BRIEF.md`, table).

### 6. Consequence for (T)

**Statement.** With [5d4db2d5] (every level-five invariant threefold dominates the positions) and [bd5c8b3e]: at every
complex profile with w_0 != 0, h_F = 0 included, there is no level-five invariant threefold, and no S of any
dimension dominating the positions.

**Grade: ACCEPTED** (composition). A dominant S gives, at its generic point, a point of the generic affine fibre on
which all 24 rows vanish (D preserves S, so the charged derivatives of the eight rows vanish in C(S)); N = 0 excludes
it. Non-dominant S: X88 §5 bounds dim S <= 2 dim B and excludes the fourfold; a threefold dominates by [5d4db2d5]. So
an S as in (T) is a surface. Only the dominance half of [5d4db2d5] (X78 verdict 1) is used, not the generic-pole half
(verdict 4). M145's four-row corollary does not affect this: on S the eight rows vanish iff the four genuine ones do.

### 7. "What failed" (`result.md`, `weight_probe.txt`, `central.txt`)

Anisotropic weights preserving tcd keep affine points at one rational sample mod 32003; a dehomogenized basis timed
out. **CLAIM** (one sample, one prime); incidental, nothing depends on it.

## Errors and overstatements

No mathematical error. Precisions:
1. **`proof.md` l. 68.** "the two degree-one slope coordinates and eta are multiplied by (tcd)^4". The code rescales
   a, the remaining slope and eta (a is not a slope). Correct statement: "a, the remaining slope and eta".
2. **`proof.md` l. 98.** "uniqueness identifies them with the restriction of the presentation": correct, but the
   reason is the free-rank-2 comparison with X88's chart ideal (6) (verdict 1); worth one sentence.
3. **`proof.md` l. 52.** "maps the chart ring modulo J_0 onto this module": the map factors through the local ring at
   the centre, which is what the length bound needs. Harmless.
4. **Notation.** D is a position coordinate, a determinant (D_1j, D_*) and the derivation; P is a row (P_i) and a face
   polynomial; Q a face polynomial and the quadrupole jets; A the base ring and the remainders A_i; k the profile
   combination. For the readable version the user wants, rename (e.g. Delta_1j, Phi, Psi, the base ring Lambda_0).
5. **`result.md`.** "Evidence grade CLAIM pending independent referee review": now ACCEPTED (exact). "Two radial limits"
   means the two directions (3,5), (2,3).

## How far the aim is reached (the user's question)

The aim: replace the computer-algebra case tree of (T)'s threefold half by one uniform argument, as readable as
possible.

**Uniform: fully.** No exceptional profile set. The only split is g != 0 or k != 0 versus g = k = 0 (and, for
k = 0, a choice between two directions, forced by the zeros of the guard E(g) = P(0,g) Res: g = 6/47, -42/43 and the
roots of a quadratic and an octic at (3,5); g = 15/164, -15/22 and others at (2,3)). It replaces, for (N) and for
(T) at h_F != 0: X78 verdict 4 (the generic pole p >= 1 with its ties), C7 [28d6e278], X84 [669e3fa2], [935284c5],
X84/X86 [5e09f856], X88's degree bound 23 and X78's bound 17 ([29f45d4d] (b)). At h_F = 0 it closes the threefold half
outright.

**By hand (proof.md, about 180 lines):** the radial degeneration and its regularity; relation lifting; finiteness of
the corrected family over a complete local base, splitting into three summands, Nakayama; length matching at the two
conic branch points; the quadratic algebra at the collision point (implicit functions, Weierstrass); the norm and
the 2x2 determinants as scalar residual elements; the Newton-polygon valuation argument; the three-way case split;
the 3x3 matrix (det -90720) from X88's boundary formulas.

**Certificates** (all exact, total 54 s on one core):

| Step | What is computed | Size |
|---|---|---|
| Rows | 24 rows symbolic in 13 profiles, two engines agree | 768-70 443 terms per row |
| Relation lifting | five syzygies of boundary forms | 27, 28, 62, 75, 79 terms |
| Closed fibre, upper bound | integer Macaulay minors, two directions | orders 399, 161, 203 (from 614x420, 555x161, 869x203); about 6300, 2100, 2600 bits |
| Closed fibre, lower bound | exact ranks of truncated local multiplication matrices | 70 columns (p_u, p_v), 126 (q) |
| Conic branch points | fraction-free echelon over Q(t,c,d, 13 profiles) | 35 columns, ranks 18, 25, 19, 18, two charts |
| Collision point | Newton iteration in the quadratic algebra, symbolic in the profiles | weights through 45 (k != 0), 27 (k = 0); 6 series of <= 75 terms |
| Faces and guards | P, Q quadratic/linear (k != 0); quartic/cubic in H^2 over Z[g] (k = 0); one 3-term combination | two resultants of degree 12 (Sylvester order 7), one gcd |
| g = k = 0 layer | 24 polynomial identities in t, c, d and 11 profiles | 3x3 solve |

**Readable: partly.** The argument has a clear shape (one degeneration, three points, one valuation lemma), and a
referee can check every logical step by hand. But it is not a hand proof: the two universal steps (the 35-column
elimination over a 16-parameter function field at p_u, p_v, and the symbolic face computation at q) are certificates
that no reader can check by eye, and the text is dense (several standard but unstated facts, overloaded notation).
Both universal steps now have two independent implementations (the lane's and mine, different formulations, both
exact and symbolic in all profiles), which settles trust but not readability.
Compared with the tree it replaces it is much smaller and has no case analysis by pole orders. A text for a general
mathematical reader would need: (i) explicit lemma statements (finite-family lemma, branch-point lemma, collision
lemma), (ii) the certificate list above with checker commands, (iii) the notation fixes.

## Relation to the graph

1. **[866bc8b6] N = 0 (open): answered, proved.** Proposed text:
   > [exact | ACCEPTED] N = 0 at every complex profile (X89). Fix the 13 complex profile constants and w_0 != 0
   > (delta = 1). At the generic point of the position torus, h is in the radical of X88's 24 homogenized rows on the
   > cover eta = 2 w^2: the affine part of X_P is empty. No exceptional set; h_F = 0, omega_F = 4 included. Proof:
   > the radial degeneration (t,c,d) = (1,C,D)/z with five lifted boundary syzygies in I : h; the corrected closed
   > fibre is finite of length 42 on the cover at (C,D) = (3,5) and (2,3), three points p_v, p_u, q of length 14; over
   > A = C[[C-C0, D-D0, z]] the corrected family is finite and splits into three summands; at p_u, p_v the four-jet of
   > I (dimensions 17, 10, 16, 17, symbolic in positions and profiles) fills the summand with the section; at q the
   > rows 0, 3, 6 give a free quadratic algebra, and the norm of row 1's residual and the minors D_1j have Newton
   > faces at h ~ z^{5/4} (k = 2 l_FG + omega_F omega_G != 0) or h ~ z^{3/2} (k = 0) without common roots; the guards
   > at the two directions have gcd (omega_F - 4)^2; at omega_F = 4, l_FG = -2 omega_G the residual is one reduced
   > point at h = 0. Local lengths on the cover: I : h, I : h^2, I : h^3 = 14, 2, 0 at each conic branch point; 2 more
   > in I : h at q iff omega_F = 4 and l_FG = -2 omega_G; Hilbert polynomials 4n + 54, 58, 60. Engines: the X88
   > referee's own.py (lane) and X88's raw.py (referee): the 24 rows agree exactly. Files: `swarm/X89/proof.md`,
   > `swarm/X89/verify.py`, `swarm/X89/verify.txt`, `swarm/X89/review/`. Verdicts: swarm/X89/REVIEW.md#1-5.
2. **[30ee138c] (T) at h_F = 0 (open).** Its threefold half is now proved: N = 0 with [5d4db2d5] (dominance) and
   [bd5c8b3e] exclude every S of dimension >= 3. Proposed change to "Missing": only surfaces remain (the X83/X84
   log-regular prime nodes listed there). The sentence "no review states their composition at h_F = 0 as a result"
   is superseded: X89 REVIEW verdict 6 states it.
3. **[a282cf5c] (T) at h_F != 0 (proved).** New evidence: a second proof of the threefold half, by N = 0 and the
   dominance part of [5d4db2d5], without [28d6e278], [669e3fa2], [5e09f856], [935284c5] and without X78 verdict 4.
   Keep the tree as the first proof.
4. **[bd5c8b3e] (X88).** Note: for dominant S, (IV) finiteness and (V) degree <= 23 are superseded by N = 0 (no such S
   exists). (D3) and (I)-(III) are still used for non-dominant S.
5. **[29f45d4d] (b), degree <= 17 (accepted in outline).** Now vacuous for (T) (no dominant S). The corrected-model
   length 42 has an exact recomputation (verdict 2), with X89's lifts.
6. **[5d4db2d5].** Unchanged; only its dominance half is used by the new route. If M148's geometric dominance lands,
   the whole threefold half rests on N = 0 plus a non-computational dominance argument.

## Open questions

1. **A hand proof at the conic branch points.** Why are the four-jet dimensions at p_u, p_v (17, 10, 16, 17;
   lengths 7, 1, 0 of I : h^k) independent of the profiles? Is there a first-order (conormal-type) argument, extending
   X78's depth-one bound 2 to depth 7, that avoids the 16-parameter elimination?
2. **The faces at q.** Why does the k != 0 face depend only on k and the k = 0 face (after the combination D_*) only
   on g? Is there a weighted-homogeneous model of the rows at q (weights z:4, h:5 or z:2, h:3) from which P, Q can
   be derived by hand?
3. **Fewer rows.** Does N = 0 hold for the 12 generators built from M145's four genuine rows (6H_03, W_12, W_21,
   H_22 and two derivatives each)? The q-analysis uses only rows 0, 3, 6 (pivots) and 1, 2, 4, 7 (norm and minors),
   all from 6H_03, W_12, W_21, so it might go through unchanged; the closed fibre and the four-jets would change.
4. **Is the second direction needed?** Probably not. At k = 0, g = 6/47 (a guard zero at (3,5)) my mod-p samples on
   the line (3,5) (three points, two primes) show no residual at q, and likewise g = 15/164 on (2,3) (CLAIM). So the
   line fibre seems empty there too and only the first face is degenerate. A second face (or a Newton polygon with
   one more edge) at (3,5) would remove the second direction and make the case split purely g, k. Worth doing only
   for the readable version.

## What it answers

- The lane answers [866bc8b6] as posed, for every complex profile, in characteristic zero. It is the stronger
  statement, not the "a h != 0" variant.
- **Premise check.** The brief asked exactly what the application needs: the generic fibre of a dominant invariant S
  lies in X_P ∩ {h != 0}. The 24 generators are X88's (6H_03 with D, the others with the charged derivative), and my
  second exporter confirms them. The brief's guess that a profile-free model cannot be exact at omega_F = 4 and the
  expected case split turned out right (the split is g, k), and its suggested routes (anisotropic weights) failed as
  the lane reports; the lane's route was a different one (radial degeneration with a local analysis at each limit
  point).
- **Consequences.** (T)'s threefold half is now proved at every complex profile by one argument; (T) at h_F = 0
  reduces to surfaces; (N) no longer needs the prime tree (X78 verdict 4, C7, X84, X86) nor any degree bound.
  A counterexample to (T) could only be a surface (open at h_F = 0, excluded at h_F != 0 by [0e11e0c0]), or come
  from a flaw in the dominance argument [5d4db2d5], or lie off (T)'s chart.

## Tools and techniques

- **Uniform emptiness by a finite degenerating family.** Degenerate to a special fibre where the excess is finite and
  located; correct the ideal by lifting boundary syzygies into I : h; pass to a complete local base, split the finite
  family by idempotents, and fill each summand by a lower bound at a fixed section. This turns "empty for all
  parameters" into finitely many local statements. It should apply to other fixed-profile systems of the project
  (level 6, the four-row system, the surface problem's velocity fibres).
- **The collision lemma.** At a point where boundary directions collide, a free quadratic algebra from three rows,
  the norm and the 2x2 minors as scalar residual elements, and a Newton polygon in (z, h) with weights chosen from
  the profile combination. This is a concrete instance of S2-5's "valuation lemma and certificate format": the
  certificate is a short list (pivot rows, weights, face polynomials, a resultant).
- **Rows from two engines.** `review/indep_rows.py` gives the full 24 rows from X88's lane engine in 23 s; future
  lanes can use either engine and compare.

## Important

- **No accepted fact is shown wrong.** Nothing urgent.
- For the merge: [866bc8b6] becomes proved; [30ee138c]'s missing part shrinks to surfaces; [a282cf5c] gets a second
  threefold proof (texts above).
- Rule remark (not a rule change): on this workstation characteristic-0 colon computations over Q ran out of the
  2 GB cap; the referee's cross-checks of the colon lengths are therefore modular. The lane's exact certificates do
  not need them.

## Next steps

1. **Merge** (as above).
2. **A readable text** (small lane, Opus): rewrite `proof.md` as three lemmas plus a certificate table, fix notation,
   add the two short justifications of verdict 1, and attach the checker; target about 6 pages. M147's composition
   text could then cite N = 0 instead of the threefold tree.
3. **Shrink the certificates** (exploratory): try a hand or semi-hand proof of the branch-point lengths (open
   question 1), and a weighted-homogeneous model of the faces at q (open question 2). Either would leave only the
   closed-fibre determinants as large computations.
4. **Four genuine rows** (M145-a, extended): rerun X89's verifier with the 12 generators from the four genuine
   outputs. If N = 0 survives, a formal proof needs only the genuine rows.
5. **Surfaces at h_F = 0** remain the last piece of (T); the radial-family technique might give a uniform statement
   for the surface problem's velocity fibres over a position curve as well.
