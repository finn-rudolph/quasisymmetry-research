Last updated 2026-11-22 02:17 by M66 (Claude Fable 5.2)

# M66 result: the stage-10 obstruction at general axis-type jets, and what Theorem G / G* really need

Exploration lane. Evidence words as in `rules/COMMON.md`; "exact" = identity over Q with the indicated jet
coordinates symbolic, or interval arithmetic; "hand proof" = written here, not refereed. Nothing here has been read by
a referee. Jets are not fields.

## 0. Summary

- **A. The general obstruction is the invariant one with complex structure constants.** At every axis-type jet with
  W(0) != 0 (no symmetry) the nine fibre directions of stage L are G(c), SH(c), SB, K(c) of level n = L - 2 and X(c) of
  level n - 1 (c complex: the five invariant directions of M63 and their four odd partners), with leading columns

      G(c) -> 8n(n-1)(n-2) Re(sigma c zeta^(n-3)) Z        SH(c) -> 8n(n-1)(n-2) Re(nu c zeta^(n-3)) Z
      SB   -> -(W0/2) n(n-1)(n-2) x^(n-3) Z                K(c)  -> -8(n-1)(n-2)(n-3) Re(eta c zeta^(n-4)) Z^2 + ...
      X(c) -> (8/3)(n-1)(n-2)(n-3)(n-4) Re(-i sigma eta c zeta^(n-5)) Z^3 + ...

  sigma = u11 + i s2 (the strain), eta = -P + i h (Hess_perp chi), nu = -i (sigma + 2 eta), W0 = W(0) real. So the
  pivots are W0, the complex strain, the complex Hess_perp chi and their product (M65's N3 prediction: true). The
  next terms are one shear Z -> Z - 2 Re(conj(lambda) zeta), lambda = eta + 2 sigma; the third-order term carries
  E_C = (eta - sigma)(5 eta + 4 sigma), the axial vorticity u12 - u21 and one 3-jet-dependent complex number (the
  general Omega). The image is X39's canonical form with complex constants at L = 9, 10, 11. The stage-10 cokernel is
  14 explicit functionals: 8 with constant coefficients, 4 with polynomial 2-jet coefficients, 2 with the general
  Omega. Exact (two engines for the columns' span and the 2-jet functionals; one engine for the 3-jet term, checked
  against M63's refereed Omega on invariant jets).
- **The general re-centring identity holds** (hand proof, 3 lines, no symmetry used; exact check): on every stage-9
  jet, c [Phi_6]_(a,b,c) = [D Phi_5(y)[xi(y)]]_(a,b,c-1) for all 21 z-type monomials, and the 7 z-free rows never
  obstruct (first generation, every 2-jet). So **stage L+1 is the first prolongation of stage L along the re-centring
  field xi**, at every axis-type jet; M37's Prop. T is its 2-jet projection, and the z-exponent filtration is the
  order of differentiation along the axis.
- **C. Y'.** At 25 real non-invariant stage-9 jets of M36 every graded piece of the obstruction is non-zero; the
  single polynomial functional [z^6]Phi_6 (the sixth axis derivative of the stage-4 condition; it vanishes
  identically on invariant jets) already excludes all of them (float64 on exact ranks). **Certified (interval
  arithmetic): the 6-jets of M36's two certified real jets (Theorems 4, 4') do not extend to stage 10.** No sign structure: each of the six
  constant functionals takes both signs on the samples.
- **B. The pitchfork is real.** Walking inside the invariant family from M36's real invariant jets, real points of
  H = {det M = 0} are met on 3 of 4 paths (12th odd singular value 3e-15 against 4e-8), and from each real NON-invariant
  stage-9 jets branch off with odd part proportional to the branch parameter, nullity 26 and parameter rank 3:
  the signature of Y'. Conversely 2 of M36's 21 real jets of Y' (one hyperbolic; one elliptic, next to the
  certified jet of Theorem 4' and on the same real sheet as it) are carried by a homotopy to invariant jets on H
  (which do not extend to stage 10: r_1 = 0.15, 0.07); 4 land on M36's curve of
  non-invariant jets over symmetric-type 2-jets, 15 are undecided (folds, float64). So at least part of Y' is the
  symmetry-breaking branch of the invariant family along H (numerical, float64; M40's prediction, never checked
  before). A "(TR_10)" adds nothing to the reduction (closedness).
- **D. Strata.** The cokernel at stage 10 is 14 at every special 2-jet tested (S = 0, W0 = 0, eta = 0, and the loci
  lambda, nu, mu, eta - sigma, 5 eta + 4 sigma = 0); only the fibre grows (10 on W0 = 0, 11 on eta = 0) and the
  filtration changes on S = 0. Over R the rank structure can change only on S = 0, eta = 0, W0 = 0; over C on the
  hypersurfaces u11^2 + s2^2 = 0 and P^2 + h^2 = 0 (guards for any exact run).
- **E. What Theorem G / G* need.** The brief's premise "(AXG_10) and (A*_10) contain (AX)(i), so nothing decides the
  general statements without it" holds for these two statements but not for the theorems: the record already has
  (M32 Remark 2; referee_round3, M32, M36 and M37 (c)) that Theorem G rests on (AXG'_L), whose restriction to
  invariant jets is empty, and that G* with a weight odd under the half-turn has no invariant jet in its hypothesis.
  Sec. 6 states this as a case table (K33) with the directions of the implications: (AXG_10) = (AX)(i) and (a
  statement on non-invariant jets over symmetric-type 2-jets) and (AXG'_10); **Theorem G / G* need only the last
  one (resp. its part on a pencil of surfaces), and (AX)(i) is logically independent of it.** What this lane adds:
  by Corollary R1, M37's tangency formulation (T.2 / T.4) IS the stage tower (the set where xi is tangent to N_L is
  N_(L+1)), so "curves tangent to v" and "stage L+1, L+2, ..." are the same finite statements; for arcs it suffices
  that the real stage-10 jets with strain off the symmetric type contain no curve (Prop. Z). No reduction of the
  non-invariant part to a small statement was found: it is 14 named functions on real 3-folds (2-folds for G*)
  that have no exact description; near the invariant family it is implied by closedness alone.

## 1. Setting and conventions

Vacuum witness system (M18): chi harmonic, B = grad chi, div u = 0, [u, B] = 0, u.B = 1;
Psi = Delta(u.grad|grad chi|^2), Phi_k its degree-k part on stage-(k+3) jets (M18 Lemma 1). Axis-type normal form
(M36): B(0) = u(0) = e_z,

    Hess chi(0) = [[-P, h, 1], [h, P, 0], [1, 0, 0]],   grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]]

(h = -T of M32 / M37). zeta = x + i y; Z = the axis coordinate of the polynomials Phi_k(x, y, Z); p_k = the
coefficient of Z^k. Complex 2-jet quantities (s2 = (u12 + u21)/2):

    sigma = u11 + i s2,   eta = -P + i h,   W0 = 4 (h - u12),
    nu = -i (sigma + 2 eta),   mu = sigma + eta,   lambda = eta + 2 sigma,   E_C = (eta - sigma)(5 eta + 4 sigma).

A real symmetric trace-free 2 x 2 matrix [[a, b], [b, -a]] is written a + i b: sigma is S_perp, eta is Hess_perp chi.
The half-turn about e_x acts by sigma -> -conj(sigma), eta -> -conj(eta); invariant jets have sigma = i s, eta = i h,
W0 = 2 g, lambda = i (h + 2s), E_C = (s - h)(5h + 4s) (X39's E). The reflection y -> -y acts by conjugation and
W0 -> -W0. u12 - u21 = -2 (tau + s2) is minus the axial vorticity of u (M32 Lemma 2 (a)).
Symbol kernel at level n (M63 Sec. 2): s(psi) = (0, rot psi), g(f) = (f, 0), kk(k) = (z k, (z k_x, z k_y, -k)).
Named directions (c in C, n = L - 2):

    G(c) = g(Re(c zeta^n)),   SH(c) = s(Re(c zeta^n)),   SB = s(x^n),
    K(c) = kk(Re(c zeta^(n-1))) + s((x^2+y^2) Re(i mu c zeta^(n-2)))   (or any other stream compensation),
    X(c) = g(Re(nu c zeta^(n-1))) - s(Re(sigma c zeta^(n-1))) + a level-n compensation.

Half-turn-invariant ones: G(-i), SH(1), SB, K(1), X(-i) (M63's G, SH, SB, K, X0); odd partners G(1), SH(i), K(i), X(1).

## 2. Direction A: the general obstruction

### 2.1 The general re-centring identity (hand proof; exact check `a6_recentring.py`, `runs/a6_recentring.txt`)

**Proposition R.** Let y be a stage-(k+4) jet in axis-type normal form, any 2-jet, k >= 0, and xi(y) = d_z y + a(y).y the
re-centring vector (M32 Lemma 5, M37 Prop. T; a(y) the element of the Lie algebra of rotations, dilations and the
scaling (chi, u) -> (chi/mu, mu u) that restores the normal form to first order). Then for every monomial with c >= 1

    c [Phi_(k+1)(y)]_(x^a y^b z^c) = [ D Phi_k(y)[xi(y)] ]_(x^a y^b z^(c-1)).

Proof. (T) Psi is translation covariant, so d_z Psi(Y) = D Psi(Y)[d_z Y] for every polynomial pair Y. Take the
degree-k part with Y = y (levels <= k+4): the left side is d_z Phi_(k+1)(y). On the right, the terms that contain the
level-(k+4) part of y pair it with the 1-jets of y and d_z y and equal
2 Delta[(du0.grad)(B0.grad) + (u0.grad)(dB0.grad)] chi_(k+4) = 0 because chi_(k+4) is harmonic; the rest is
D Phi_k(y)[d_z y]. (E) Psi is equivariant under the group, so D Phi_k(y)[a.y] = a.Phi_k(y) (a acting linearly on
P_k), which vanishes because Phi_k(y) = 0 on a stage-(k+4) jet. Add.  QED

M63's proof of d23b8cb5 is this argument with a = rho; the symmetry was used there only to split rows by parity.
The check verifies (T) and (E) (three rotations, dilation with weight 3, scaling with weight -1) as exact identities
at random rational polynomial pairs that are not solutions (controls: a non-harmonic chi_9 breaks (T); weight 2
breaks (E)).

**Corollary R1 (stage L+1 is the xi-prolongation of stage L).** For L >= 4 and y in N_L: xi(y), truncated to levels
<= L-1, is tangent to N_(L-1) (M32 Lemma 5), and it lifts to a tangent vector of N_L (i.e. D Phi_(L-4)(y)[xi(y)] = 0)
iff all z-type coefficients of Phi_(L-3)(y) vanish. The z-free coefficients are filled by the level-L stream coordinates without
changing the z-type ones (2.2). Hence a 6-jet extends to stage 10 iff for some point y of its stage-9 fibre
xi(y) is tangent to N_9. (AXG_10) reads: on real stage-9 jets with strain and W0 != 0 the re-centring vector is never
tangent to N_9, modulo the fibre.

Reading. Write C_k for the z-free part of Phi_k. Then on N_(k+c+3):
[x^a y^b z^c] Phi_(a+b+c) = (1/c!) xi^c C_(a+b) [x^a y^b]. The formal solutions at an axis-type point are cut out by
the algebraic relations C_k = 0, k >= 0 (each solvable for stream coordinates) and their derivatives along xi; every
obstruction is a failure of some xi^c C_k to vanish. The z-exponent is the order of differentiation along the axis.

### 2.2 First generation (exact, 2-jet symbolic, n = 6..9: `a7_T10.py`, `runs/a7_T10.txt`; hand proof M63 H1)

For every axis-type 2-jet: T_(n+1)(s(psi)) = 2 d_y Lap_2 psi, T_(n+1)(g(f)) = 0,
T_(n+1)(kk(Re(c zeta^(n-1)))) = 8 (n-1)(n-2) Re(mu c zeta^(n-3)). All z-free; the stream part is onto P_(n-3)(x, y).
So the level-(L-1) kernel fills the L-3 z-free rows of stage L and nothing else: the 7 rows that K28 left open never
obstruct. ker T_(n+1) is 7-dimensional: G(c), SH(c), SB, K(c).

### 2.3 The nine columns (exact; engine G1 with (P, h, u11, u12, u21), the 3-jet and the 4-jet symbolic, L = 9, 10, 11)

`a3_structure.py`, `runs/a3_L9.txt`, `a3_L10.txt`, `a3_L11.txt` (17 identities each, three negative controls):
the formulas of Sec. 0 for the leading parts; G, SH, SB have a Z-part only, K nothing above Z^2, X nothing above Z^3;
G, SH, SB depend on the 2-jet only; K's Z-part contains the level-3 kk coordinates; X's Z-part the whole 3-jet;
nothing depends on the 4-jet in the quantities below. **F(c) := G(nu c) - SH(sigma c) is zero on every z-type row**
(the two directions that become X(c) one level down; M63's F8). Ranks: Z^1: {Re((sigma c1 + nu c2) zeta^(n-3))} + W0
x^(n-3), rank 3 iff W0 != 0 and (sigma, nu) != 0; Z^2: rank 2 iff eta != 0; Z^3: rank 2 iff sigma eta != 0 (over R).

Hand proofs. G, SH, SB: M63 NOTES H4 and item 8 are written for general 2-jets and give 8 u11 f_xxx + 8 s2 f_xxy
and 8 (2h + s2) psi_xxx + 8 (2P - u11) psi_xxy for harmonic data, i.e. the two complex formulas. K's pivot (new, short):
d_z kk(k) = g(k) + s(k~), k~ the harmonic conjugate, i.e. d_z K(c) has leading part G(c) + SH(-i c) one level down;
by Prop. R applied to directions, 2 p_2(K(c)) is the Z-part of that second-generation column,
8(n-1)(n-2)(n-3) Re((sigma - i nu) c zeta^(n-4)), and sigma - i nu = -2 eta. X's pivot: engines only.

### 2.4 The shear and the third-order term (exact; `a3_structure.py`, `a5_omega.py`, `a5b_div.py`, `a5c_allL.py`, `a5d_mdep.py`)

Put l = Re(conj(lambda) zeta) = lam_r x + lam_i y with lambda = eta + 2 sigma = (2 u11 - P) + i (h + 2 s2), and for a
column p = sum p_k Z^k let p~_j = sum_(k >= j) binom(k, j) (2l)^(k-j) p_k (the coefficients in Z' = Z - 2l).
- **Shear law** (L = 9, 10, 11): K(c): d_y Lap_2 p~_1 = 0. X(c): Lap_2 p~_2 = 0. So up to the harmonic and x-only
  Z-columns the image is, to the first two orders in Z, the Z-type part of

      Re(c1 zeta^(m+2)) Z',   x^(m+2) Z,   Re(c2 zeta^(m+1)) Z'^2,   Re(c3 zeta^m) Z'^3        (m = L - 7):

  harmonic polynomials in (x, y) with polynomial coefficients in the sheared axial variable. On invariant jets
  l = (h + 2s) y: this is where M63's and X39's factors 2(h+2s), 12(h+2s) (ledger U7) and X39's "-2H z r^2 R_m",
  "-6H z^2 y R_m", "12 H^2 y^2 R_m" come from.
- **Third-order term** (the Z-part of X; m = L - 7 = 2, 3, 4; c'' the Z^3 coordinate, p_3 = Re(c'' zeta^m)):

      d_y Lap_2 p~_1 = Re( m [ (m-3) A1 + A0 ] c'' zeta^(m-1) ) + 24 m (m-1) r^2 Re( i E_C c'' zeta^(m-3) ),
      A1 = -12 (u12 - u21)(5 eta + 4 sigma),      A0 = (a polynomial in the 2-jet and 3-jet, 101 terms)/(-i sigma eta).

  In terms of Q = Hess_perp psi = [[h - u21, P + u11], [P + u11, u12 - h]] (M32 Lemma 2 (d)): eta - sigma = i Q_tf
  (Q_tf = (h - s2) + i (P + u11) the trace-free part), u12 - u21 = tr Q, W0 = -4 Q_bb. So
  i E_C = -Q_tf (5 eta + 4 sigma) and A1 = -12 tr Q (5 eta + 4 sigma): **the third-order term is linear in the flux-
  surface shape Hess_perp psi, with the common factor 5 eta + 4 sigma**; "h = s" of the invariant theory is Q_tf = 0.
  Complex-linear in c'' (at m = 2 the last term is the anti-linear r^2 zeta^(-1) = conj(zeta)); the second difference
  in m vanishes; the r^2 coefficient is a holomorphic polynomial in (sigma, eta). A0 is the general Omega
  (`runs/a5d_A0.txt`). This is X39's (CF) with H -> lambda/i, E -> E_C, 6E - beta -> 3 (5h+4s)(u12 - u21),
  alpha -> A0: on invariant jets it reduces to (CF) term by term, and M63's Omega is reproduced identically
  (`a9_m63check.py`: l1..l4 kill X(-i), [x^3z^3] = 2240 h s, l5o(X(-i)) = Omega with the invariant 3-jet symbolic).
- All-stage statement: not proved. Conjecture: for every L >= 9 the general image is (CF) with these constants
  (three stages here; X39's all-stage proof on the invariant sector).

### 2.5 The 14 functionals of stage 10 (from 2.3, 2.4; the 11 with 2-jet coefficients also in the second engine)

For p in P_6(x, y, Z) with coefficients p_k(x, y), l as above, and c''(p_3) = [x^3]p_3 - (i/3)[x^2 y]p_3:

| level | functionals | number | coefficients | half-turn type (inv + odd) |
|---|---|---|---|---|
| Z^6 | p_6 | 1 | constant | 0 + 1 |
| Z^5 | p_5 | 2 | constant | 1 + 1 |
| Z^4 | p_4 | 3 | constant | 1 + 2 |
| Z^3 | Lap_2 p_3 | 2 | constant | 1 + 1 |
| Z^2 | Lap_2 p_2 + 12 (lam_r d_x + lam_i d_y) p_3 | 3 | linear in lambda | 1 + 2 |
| Z^1 | Lap_2 d_y Lap_2 p~_1 - 576 Re(i E_C c''(p_3)) | 1 | polynomial in the 2-jet | 0 + 1 |
| Z^1 | harmonic part of d_y Lap_2 p~_1, minus Re(3 A0 c''(p_3) zeta^2) | 2 | 3-jet, denominator sigma eta | 1 + 1 |

Total 14 = 5 invariant (M63's l1..l5) + 9 odd. The Z^c-level functional applied to Phi_6 is the c-th xi-derivative of
the essential part of the z-free condition C_(6-c) of stage 10 - c. Of the 14, 8 are xi-derivatives of the 8 functions
of stage 9 and 6 are derivatives of rows that stage 9 absorbed (2 at Z^4, 1 at Z^2, 3 at Z^1). The top one,
[z^6] Phi_6 = xi^6 Phi_0 / 720, is the sixth axis derivative of the stage-4 condition
Phi_0 = 2 Lap_2 u_x(0) + 16 Re(mu c_k) + 16 (u11 - P) Re(conj(eta) sigma) - 8 (u12 - u21) Im(conj(eta) sigma)
(c_k the level-3 kk coordinate; `a8_phi0.py`), an odd function: on invariant jets the whole tower of Phi_0 vanishes
identically, on non-invariant jets it gives one function at each of the stages 8, 9, 10.
General L: cokernel (d-3)(d-2)/2 + 3d - 10 with d = L - 4: 3, 8, 14, 21 at L = 8..11 (pooled engine, `runs/d1_strata.txt`).

### 2.6 Evidence

| Statement | Evidence | Files |
|---|---|---|
| leading columns, F(c) invisible, shear law, L = 9, 10, 11 | exact, engine G1, 2-/3-/4-jet symbolic | `a3_structure.py`, `runs/a3_L*.txt` |
| span of the nine columns = pooled z-type image (rank 7); 11 functionals with 2-jet coefficients kill it | exact at 5 random rational general 4-jets (L = 9, 10, 10, 10, 11), second engine (`prior/general_pooled.py`: no named directions, dict polynomials; shares only python-flint's linear algebra) | `a4_crosscheck.py`, `runs/a4_crosscheck.txt` |
| third-order term (E_C, A1, A0, m-dependence) | exact, engine G1 only; invariant specialisation = M63's refereed Omega | `a5*.py`, `a9_m63check.py`, `runs/a5*.txt`, `runs/a9_m63check.txt` |
| first generation, all 2-jets | exact (G1), hand proof M63 H1 | `a7_T10.py` |
| Prop. R | hand proof; (T), (E) exact at random pairs | `a6_recentring.py` |
| ranks for ALL jets | the columns are identities; "rank exactly 7 where W0 sigma eta != 0" follows from the pivots; K20 does not apply to it | - |

## 3. Direction D: the strata (exact ranks at rational points, pooled engine; `runs/d1_strata.txt`; as statements for all jets CLAIM)

Stage L = 8, 9, 10, 11 at one rational 2-jet per stratum, random 3-/4-jet:

| 2-jet | fibre | z-type rank | filtration (rows z^>=1, 2, 3) | cokernel (L = 8..11) | named reason |
|---|---|---|---|---|---|
| generic | 9 | 7 | 7, 4, 2 | 3, 8, 14, 21 | - |
| eta = 0 (P = h = 0), S != 0, W0 != 0 | 11 | 7 | 7, 4, 2 | 3, 8, 14, 21 | K and X lose their pivots and move down one level; the two new level-(n-1) directions restore Z^2 and Z^3 |
| W0 = 0 | 10 | 7 | 7, 4, 2 | 3, 8, 14, 21 | SB invisible at second generation, visible one level down |
| S = 0 | 9 | 7 (6 at L = 8) | 7, 2, 0 | 4, 8, 14, 21 | G invisible; X = G of level n-1 has only a Z-part |
| eta = 0 and S = 0 | 11 | 7 (6 at L = 8) | 7, 2, 0 | 4, 8, 14, 21 | both |
| lambda = 0; eta = sigma; nu = 0; 5 eta + 4 sigma = 0; mu = 0 | 9 | 7 | 7, 4, 2 | 3, 8, 14, 21 | only higher-order constants vanish |

- The number of new functions at stage 10 is 14 on every stratum tested; a stratum changes the fibre (how many
  unknowns are left unconstrained) and the form of the functionals, not the count. A K9-count of the stage-9 set on
  eta = 0 or W0 = 0 needs the towers at stages 5..7 on the stratum, which the pooled engine (4-jet background) does not
  reach: not done.
- Scope. (AXG'_10) assumes W0 != 0 and S != 0; W is constant on an axis (M37 Lemma H), so W0 = 0 is a different
  problem (Q3), and S = 0 is the allowed case. The only real stratum inside the hypotheses is eta = 0
  (P = T = 0, real codimension 2); on an axis it occurs at isolated points or identically (M23's zero-quadrupole
  class, z' = R_d(z)). The 14 functionals of 2.5 have the denominators sigma eta, so at eta = 0 the last two must be
  replaced; this case is listed separately in the table of Sec. 6.
- Complex loci. As R-linear maps the pivots sigma, eta degenerate over C on the isotropic cones
  N_sigma := u11^2 + s2^2 = 0 and N_eta := P^2 + h^2 = 0 (prior-art test: fibre 10 on N_eta = 0; filtration 7, 3, 1 on
  N_sigma = 0). The Z^1 block drops over C only where sigma and nu are isotropic for the same sign, i.e. in
  codimension 2. **An exact (complex) run on the general system should carry the guards W0, N_sigma, N_eta;**
  their real zero sets are W0 = 0, S = 0, eta = 0, so nothing real is lost except the stratum eta = 0.

## 4. Direction C: Y' away from the invariant family

### 4.1 Graded obstruction at 43 real stage-9 jets of M36 (numerical on exact data; `c1_graded.py`, `runs/c1_cert.txt`, `runs/c1_samples.txt`)

r_c := distance of the rows with z-exponent >= c of b = Phi_6(y) from the projected fibre image, relative to |b|
(r_6 <= ... <= r_1; r_1 is the full residual; exact ranks decide the projections, float64 only measures).

| jets | number | r_6 | r_5 | r_4 | r_3 | r_2 | r_1 |
|---|---|---|---|---|---|---|---|
| S = 0, residual at noise level (extend) | 8 | <= 1e-14 | | | | | <= 2e-10 |
| S = 2e-9 (`symtype[1]`) | 1 | 2e-10 | | | | | 5e-7 |
| S = 0 but no extension (`symtype[4]`) | 1 | 1e-12 | 5e-12 | 1e-9 | 5e-7 | 6e-4 | 1e-2 |
| general with strain (Y') | 21 | 3e-8 .. 1e-3 | 2e-6 .. 1e-2 | 2e-5 .. 3e-2 | 3e-5 .. 8e-2 | 3e-4 .. 1e-1 | 3e-4 .. 3e-1 |
| non-invariant over symmetric-type 2-jets | 4 | 1e-6 .. 3e-5 | 4e-6 .. 1e-3 | | | | 4e-3 .. 1e-1 |
| invariant with strain (Y_inv) | 8 | <= 4e-17 | 1e-7 .. 1e-3 | | | | 3e-6 .. 5e-1 |

- At every non-invariant jet with strain all six graded pieces are non-zero; the lowest-order one, [z^6]Phi_6, already
  is. At invariant jets [z^6] = [y z^5] = [x^2 z^4] = [y^2 z^4] = 0 (odd-type) and [x z^5] != 0 (M63's l1 = core[8]).
- Signs of [z^6], [x z^5], [y z^5], [x^2 z^4], [x y z^4], [y^2 z^4] on the 21 general jets: 9+/12-, 8/13, 13/8, 12/9,
  7/14, 12/9. No functional has a sign; elliptic and hyperbolic 2-jets behave alike. (Heuristic consequence: each
  vanishes on a real surface of Y' if the samples lie on one connected piece.)
- One jet with S(0) = 0 over a symmetric-type 2-jet does not extend (r_1 = 1e-2, the obstruction sits at Z^2 and Z^1):
  a zero-strain, non-symmetric jet of the kind (AX)(ii) is about; outside the scope of (AXG), listed for the record.
- Float64 input was adequate here (values 1e-8 and larger against a noise floor 1e-13), unlike at the badly scaled
  invariant jets of K46.

### 4.2 Certified non-extension at M36's two certified jets (exact, interval arithmetic; `c2_cert10.py`, `runs/c2_cert10_a.txt`, `runs/c2_cert10_ell.txt`)

**Claim.** Let y* be the real stage-9 jet of M36 Theorem 4 (hyperbolic) or 4' (elliptic). Its 6-jet does not extend to
a stage-10 jet.
Argument. (1) The stage-9 jets over the 6-jet of y* are y* + ker B(y*), B the linear block of levels 7-9, and Phi_6 is
affine on it (M36 Lemma 1). (2) For every stage-4 jet, ker B contains the 23 named directions (14 of level 9, 7 of
level 8, 2 of level 7), and their columns have no coefficient with z-exponent >= 4 (Sec. 2.2, 2.3: identities).
dim ker B = 23 on the whole Krawczyk box: a 440 x 440 block M0 of B at an exact rational solution x1 next to the stored
point has ||M0^-1||_inf <= 7.9e4 (3.6e5) in ball arithmetic, and ||M(x) - M0||_inf <= 3268 R1 with R1 = 8.8e-39
(1.6e-36) for every x in the box, so M(x) is invertible there. (3) Hence the coefficients of Phi_6 with z-exponent
>= 4 are constant on y* + ker B, and on the box

    jet a:   [z^6] = -0.0011614248157671..., [x z^5] = -0.013650..., [y z^5] = 0.042438..., [x^2 z^4] = -1.1515..., [x y z^4] = 0.18648..., [y^2 z^4] = -0.48094...
    jet ell: all six enclosures exclude 0 as well (radii <= 1e-23).

Relative to: M36 Theorem 4 / 4' (ACCEPTED), the identities of engine G1 for the named directions, python-flint arb.
This is the first exact stage-10 statement on Y' (K5: "float evidence only"). Unrefereed.
Pitfall: at the stored decimals (not an exact solution of levels <= 3) B has kernel 21, not 23; the block must be
built at an exact solution (levels 3, 4 re-solved), and the box radius enlarged by the distance (3e-62).

### 4.3 How Prop. T sits inside the 14, first integrals, positivity (hand reading; heuristic where marked)

- Let M_0 = D Phi_5(y) on T_y N_8 and X_f the xi-images of fibre motions. At a point of Y' where N_9 is smooth of the
  counted dimension, M_0 is onto and the obstruction space is T_y N_8 / (T_y N_9 + X_f), of dimension 14; the
  obstruction is the class of xi(y). The 2-jet projection Theta : class -> R^5 / pi_2(T_y Y') (2-dimensional) is well
  defined because fibre motions have zero 2-jet part, and Theta[xi] = [v(y)]: **Prop. T is the image of the class in
  a 2-dimensional quotient; the other 12 dimensions are the class of xi minus the lift of v in the tangent
  vectors with zero 2-jet part.** The two conditions are the combinations sum_j m_ij(y) F_j with m_ij the multipliers
  that eliminate the stage-9 equations to the two local equations of the 2-jet image V'; they do not respect the
  z-grading. (Same mechanism as M63's "v in Pi carries 2 of 5"; not computed on Y'.)
- First integrals (M37 Prop. F) use stage 9 only: if xi(y) is tangent to N_9 modulo the fibre (stage 10), then
  dI(xi) = 0 for every first integral I of low jet order, so stage 10 fails wherever the first integrals immerse the
  3-fold; M37 measured rank 3 at 44 jets of Y'. This is consistent with 4.1 and adds no exact statement.
- Positivity: the complex pivots give definite denominators N_sigma, N_eta, hence constant rank over R, and that is
  all. The 14 functions themselves show no sign (4.1); no first-integral or norm identity among them was found.
  Only pointwise (certified) statements are available on Y' as long as Y' has no exact description.
- Not done: the rank of the differentials of the 14 functions along Y'; the functions on M37's curve C; other
  components than Y_inv and Y' (M36 C7 found none from random starts).

## 5. Direction B: the odd sector near the invariant family

### 5.1 The logic (hand reading)

- At an invariant stage-9 jet y0 with det M(y0) != 0 (off H) the stage-9 scheme is the invariant family near y0
  (M32), so there is no non-invariant stage-9 jet, hence none of stage 10, near y0.
- At y0 in H with one-dimensional kernel n, Lyapunov-Schmidt with the Z/2 symmetry gives the branch
  o = t n(e) + O(t^3) over {a(e) + c(e) t^2 + ... = 0}, a 3-fold meeting Y_inv along H. On it the 14 functions are
  F_i(e) + O(t^2) (5 invariant-type) and t (N(e) n(e) + O(t^2)) (9 odd-type, N the nine new odd rows).
- **A "(TR_10)" (injectivity of [M; N] at invariant stage-9 jets) adds nothing to the reduction**: the set of 6-jets
  that extend to stage 10 is closed where the fibre rank is constant (it is 7 for W0 sigma eta != 0), so
  non-invariant stage-10 jets can accumulate only at invariant STAGE-10 jets. Near every invariant stage-9 jet that
  does not extend, (AXG'_10) holds by closedness; (TR_10) would matter only at a counterexample to (AX)(i).
  So "near the invariant family (AXG_10) reduces to (AX)(i)" is true and trivial, and it is not uniform (the
  neighbourhood shrinks towards E_10 if that is not empty). Both (AX)(i) and the part of (AXG'_10) near the
  invariant family are statements on the surface H: invariant stage-10 jets lie on H (off H the odd vector xi is not
  tangent), where "y extends" is M65's four collinearity conditions.

### 5.2 The pitchfork at a real point of H (numerical, float64, M36's tools; `b1_pitchfork.py`, `runs/b1_K5_d1.txt`, `runs/b1_graded_K5_d1.txt`)

"Never checked that Y' is such a branch" (brief). Checked at one real point:
- Continuation inside the invariant family from M36's real invariant jet `symtype[5]` ((T, u12, u21) =
  (-0.7403, 0.1587, -0.4691), s2 = -0.155, W0 = 2.33) along the direction (0.364, 0.864, 0.348) of (T, u12, u21),
  even equations only. The 12th smallest singular value of the dilation-scaled odd block of the full Jacobian
  (380 rows, 351 odd unknowns; 11 odd fibre directions are always null, s_11 ~ 1e-16) has a V-shaped minimum; golden
  section brings it to **3e-15 with the 13th at 4e-8: a real point y_H of H** at
  (T, u12, u21) = (-0.72450, 0.19631, -0.45398), s2 = -0.129, W0 = 2.11, det Q = -0.62, max coefficient 1e3.
  Its kernel vector n has (dP, du11) = (-0.311, 0.177) (so Pi(y_H) is a line, M40).
- From y_H + t n with P pinned at its perturbed value (invariant jets excluded), Gauss-Newton on all stage-9 equations
  converges (residual 9e-13) for t = 3e-3, 1e-2, 3e-2 and -1e-2 to **real non-invariant stage-9 jets**: odd part of the
  6-jet 0.0155, 0.050, 0.225 (proportional to t), (P, u11) = (-0.006, 0.0018), (-0.02, 0.0082), (-0.06, -0.0015),
  nullity 26 with singular-value gap 1e6 and parameter rank 3: M36's signature of Y' (C1). t -> -t gives the
  half-turn image.
- Graded obstruction (Sec. 4.1) there: at y_H the odd-type functionals vanish exactly and the invariant-type ones do
  not ([x z^5] = -8e-7, [x y z^4] = 3e-5 of |b|, r_1 = 1.5e-2: this real invariant jet on H does not extend, (AX)(i)
  at one more real point, float); on the branch [z^6] = 3.4e-7, 1.3e-6, 2.1e-6 at the three t and changes sign
  with t, the invariant-type coefficients stay as at y_H: the O(t) / O(1) pattern of 5.1.
- Control of the tools: from the branch jet at t = 3e-2 the homotopy (P, u11) -> s (P, u11), s -> 0 (`b3_homotopy.py`)
  returns to the invariant family with odd part = 0.069 s down to s = 9e-8, at another point of H
  ((T, u12, u21) = (-0.78181, 0.29518, -0.62105), odd-block s_12/s_13 = 8e-5).
- More starts (`runs/b1_more.txt`, `runs/b1_K10_d1.txt`): of four short paths in the invariant family three meet H(R),
  and at each point the branch is found in the same way:

  | start | (T, u12, u21) at the point of H | s2, W0, det Q | s_12 / s_13 | branch: odd part at t = 3e-3, 1e-2, 3e-2 | residual, nullity, parameter rank |
  |---|---|---|---|---|---|
  | `symtype[5]` | (-0.72450, 0.19631, -0.45398) | -0.129, 2.11, -0.62 | 3e-15 / 4e-8 | 0.0155, 0.050, 0.225 | 9e-13, 26, 3 |
  | `symtype[10]` | (-0.26931, 0.01968, -1.33136) | -0.656, 1.00, -0.40 | 3e-15 / 9e-7 | 0.0073, 0.024, 0.070 | 7e-14, 26, 3 |
  | `symtype[6]` (elliptic) | (-0.09981, -0.86135, 0.36657) | -0.247, 3.84, +0.26 | 4e-15 / 3e-7 | 0.035, 0.117, 0.257 | 1e-12, 26, 3 |

  (`symtype[14]`, one direction: no point of H within the path.) A first run on `symtype[10]` took a non-zero local
  minimum (9e-8 against 1e-6) for a point of H because of an absolute threshold; the criterion is now relative.
So a real 3-fold of the type of Y' is attached to the invariant family along H(R), on the hyperbolic and on the
elliptic side, as M40 Sec. 6 predicted. Evidence: numerical (float64, well-scaled jets, clean gaps); three points of
H. Not certified (K46).

### 5.3 Do M36's samples of Y' lie on such branches? (numerical; undecided)

Homotopy (`b3_homotopy.py`, `b3_batch.sh`, `runs/b3_batch.txt`): from each of M36's 21 real jets of Y' with strain
(16 of `s9_seed2.npz`, 3 of `base_a.npz`, 2 of `ell.npz`) follow real stage-9 jets with (P, u11) = s (P0, u110),
s from 1 down by factors 0.8, Gauss-Newton with (P, u11) pinned at each step.
- **2 of 21 reach the invariant family at a real point of H**: `s9_seed2[7]` (hyperbolic) lands at
  (T, u12, u21) = (0.03744, -1.17954, -0.60565), |S| = 0.89, W0 = 4.57; `ell[1]` (elliptic, next to the certified jet
  of Theorem 4') lands at (-0.64346, 1.85767, -0.10215), |S| = 0.88, W0 = -4.86, det Q = 0.905 > 0. In both the odd
  part of the 6-jet is proportional to s down to s = 1e-3 (2.90 s and 0.320 s) and at the end point the odd block has
  s_12/s_13 = 2e-10 and 8e-9; the two invariant jets reached do not extend to stage 10 (graded residuals
  `runs/b3_graded_ends.txt`: [x z^5] = -6e-4, -2e-3 of |b|, r_1 = 0.15, 0.07; (AX)(i) at two more real points of H,
  float). **So part of M36's Y' is the pitchfork branch of H(R), also on the elliptic side.**
- **The certified elliptic jet of M36's Theorem 4' (`ell[0]`) is on the same real sheet as `ell[1]`**
  (`b5_connect.py`, `runs/b5_ell0_ell1.txt`: continuation over the straight segment between their (T, u12, u21), 20
  steps, arrives at `ell[1]` with 6-jet distance 1e-13). So the certified elliptic jet is connected through real
  stage-9 jets to the invariant family at an elliptic real point of H (numerical).
- 4 of 21 reach s = 1e-3 at a NON-invariant jet over a symmetric-type 2-jet (odd part 3e-4 .. 0.27): M36's curve C6.
- 15 of 21 stop at a turning point of s (between 0.13 and 0.93), among them the two certified jets (jet a at
  s = 0.59; jet ell at s = 0.13 with odd part = 0.293 s, i.e. on its way to H when Gauss-Newton stalls at residual
  1e-8). Undecided for these: the surface {(P, u11) proportional to (P0, u110)} on Y' has folds over s.
- Curve following through folds (`b4_curve.py`: (P, u11) proportional to the start values and W0 fixed, tangent
  continuation; `runs/b4_ell0.txt`, `runs/b4_jeta.txt`) for the two certified jets: stalls at s = 0.26 (jet ell, odd
  part 0.295 s, residual floor 2e-8, coefficients 3e3) and s = 0.62 (jet a, coefficients growing to 4e3). Float64 is
  the limit here (K46); multiprecision continuation was not written.
- Jet a (Theorem 4, hyperbolic): homotopies from 5 neighbours on its real component (M36's random walk, 26 points,
  which drifts to W0 = 0; `b6_walk.py`, `runs/b6_walk_jeta.txt`, `runs/b6_homotopy_jeta.txt`) all stop at turning
  points: undecided.
- M36's walk samples (`samp_A.npz`, 224 points) never come closer to the invariant family than an odd fraction 0.085.
- A descent of the odd part along Y' (`b2_descend.py`) stalls (2 of 2 samples); kept only as a record.
Reading (heuristic): the real non-invariant stage-9 jets seen so far are consistent with ONE picture: Y' is the
symmetry-breaking branch of the invariant family along H, a 3-fold on which the half-turn acts by t -> -t, whose
closure meets the symmetric type in H and in the curve C6. Not shown: that every real point of Y' is connected to
H(R); that there is no other real component.

## 6. Direction E: what this says about (AXG_10) / (A*_10) and Theorem G / G*

### 6.1 Case table for (AXG_10) (K33)

Real stage-10 jets at an axis-type point with W0 != 0 and S(0) != 0, by type of the jet:

| case | jets | statement | needed for | status |
|---|---|---|---|---|
| I | half-turn invariant (then P = u11 = 0) | (AX)(i) | Theorem 1 through Lemma F; NOT for Theorem G / G* | open, walled (K63, K71) |
| II | not invariant, 2-jet of symmetric type (P = u11 = 0) | no name; M36 C6: a real curve of such stage-9 jets on Y' | nothing: allowed by (AXG'_L); excluded from (A^a_L) only where its function vanishes | not examined beyond 4 samples (4.1: they do not extend, float) |
| III | (P, u11) != 0, sigma eta != 0 | 14 functions of Sec. 2.5 have no common real zero on the stage-9 set (Y' and any other component) | this IS (AXG'_10) off eta = 0 | open; certified at 2 jets (4.2), float at 23 more |
| IV | (P, u11) != 0, eta = 0 | same with the fibre 11 and other functionals (Sec. 3) | only for arcs with eta = 0 identically (M23's class) | not examined |

(AXG_10) = I and II and III and IV. (AXG'_10) = III and IV. Directions: Theorem G <= (AXG'_L) (M32, ACCEPTED);
(AXG_L) => (AXG'_L); (AX)(i) and (AXG'_10) are logically independent statements about disjoint sets of jets.

### 6.2 Theorem G does not contain (AX)(i) (from the record; restated because the brief and K5 speak of (AXG_10))

M32 proved Theorem G from (AXG'_L): jets with strain whose 2-jet is of symmetric type are allowed, and Corollary 4
removes them along an arc ("obtained pointwise at every point of an arc where S != 0 and then differentiated",
referee_round3 M32). M36 proposed (AXG_10) as the "natural replacement" after refuting (AXG'_9); the referee of M36
keeps both ("(AXG'_10) and (AXG_10) are open", "M32's Remark 2 ((AXG') replacing (AX)) now needs L >= 10"). So
**the hypothesis Theorem G needs at stage 10 is (AXG'_10), whose restriction to invariant jets is empty**: there are
two independent finite routes to "no closed elliptic axis" in the stellarator-symmetric case, (AX) at the crossing
(three parameters, an exact model, walled: K63) and (AXG'_10) on the non-invariant components (no exact model:
TS10e). The sentence of the brief, "no general-jet structure decides (AXG_10) without (AX)(i)", is true and
beside the point for Theorem G.

### 6.3 Theorem G* with an odd weight (referee_round3 M37, item (c); here with the structure)

The referee of M37: (A*_L) with w = 1 contains (AX)(i) (A = 0 on invariant jets), but G*.1 with the weight
w = exp(a x~), x~ = (P + s1)/kappa (odd under the half-turn), escapes it. In the coordinates of engine G1
(normal form, `runs/a8_phi0.txt`):

    A_a = A + a x~' E,    x~' = s2 W0 / 2 + u11 (P + u11)   (M37 H.5),    E = 2 |sigma|^2,
    A = 8 Re(sigma c_k) + 8 u11 Re(conj(eta) sigma) + 4 u11 |sigma|^2          (c_k = t6 - i t7, the level-3 kk coordinate).

**(A^a_L)**: there is no real stage-L jet at an axis-type point with W0 != 0, S != 0 and A_a = 0. It implies the
conclusion of Theorem G* (M37's proof with w); on a half-turn-invariant jet A = 0 and x~' = g s, so
A_a = 2 a g s^3 != 0: no invariant jet satisfies the hypothesis; in an actual stellarator-symmetric field the maximum
of exp(a x~) E / kappa^2 is never at a crossing. The set concerned is {A_a = 0} in Y': for each 2-jet one affine
condition on the hyperbolic acceleration (c_k); a pencil of 2-folds indexed by a, with the 14 functions on it. The
referee measured a* = -A/(x~' E) between -3.0e3 and 1.8e3 on 44 jets of Y': no a makes the stage-9 statement true;
at stage 10 the count is 14 functions on a 2-fold.

### 6.4 Curves, not points (M37 T.2 made exact by Corollary R1)

**Proposition Z.** Let E_L be the set of real stage-L jets at axis-type points with W0 != 0, S != 0 and
(P, u11) != (0, 0). If E_L contains no real-analytic curve along which the 2-jet moves (for instance if it is
finite, or totally disconnected), the conclusion of Theorem G holds.
Proof. Let S != 0 on an arc I of an axis with W != 0. The normal-form jets y(l) are stage-L jets, real-analytic in
l, with 2-jet velocity v(y(l)) != 0 (M37: v = 0 forces S = 0). If (P, u11) != 0 somewhere on I, an open sub-arc gives
a curve in E_L along which the 2-jet moves: excluded. So P = u11 = 0 on I and M32's Corollary 4 gives S = 0.  QED
This is M37's T.2 with the symmetric-type exception. What Corollary R1 adds: the curve of jets of an actual axis has
velocity xi(y) modulo the fibre, and {y in N_L : xi(y) tangent to N_L} = N_(L+1). So T.4's iteration C_1, C_2, ...
with the whole re-centring vector is the stage tower itself; M37's C_1 (2-jet tangency only, a curve on Y') contains
the stage-10 set, and "no curve in E_L tangent to xi" is the statement "E_(L+1) has no such curve", and so on.
Consequences: an isolated real stage-10 jet with strain is fatal for the crossing statement (AX)(i) but harmless
for the arc statement; the expected dimension of E_10 on a 3-fold is -11.

### 6.5 Answers to the brief's questions

- What survives without the symmetry: everything linear. Count, triangular structure, pivots, shear, canonical form,
  re-centring identity; with complex constants.
- What the odd sector adds: the odd partners (rank 3 of 4), nine functionals, among them the towers of the odd
  z-free conditions, first of all [z^(L-4)] Phi_(L-4) = the axis derivatives of the stage-4 condition; these are
  polynomial, have constant coefficients and are the cheapest exclusions of non-invariant jets (4.1, 4.2).
- Is there a structural reason why stage 10 excludes strain off the invariant family? None beyond the count
  (14 functions on 3-folds, margin 11) was found; no sign, no identity. Near the invariant family it is closedness.
- Which finite statement: for arcs (AXG'_10) in the weak form of Prop. Z; for closed axes (A^a_10) with a != 0. Both
  are free of (AX)(i). The maximum formulation has one more condition (a 2-fold instead of a 3-fold), which matters
  for certified numerics, not for the structure. Neither can be decided exactly while the non-invariant components
  have no description; (AX)(i) stays the only statement with an exact model.

## 7. What failed, what was not done

- No reduction of the non-invariant part to a small explicit statement; no positivity.
- The shear law has no derivation; the third-generation pivot and the third-order term have no hand proof.
- The all-stage general canonical form: three stages only.
- The count of the stage-9 set on eta = 0; Y' on M37's curve C; the rank of the 14 functions along Y': not done.
- Connectivity of Y'(R) to H(R): shown for 2 of 21 samples and, through a same-sheet continuation, for the certified
  elliptic jet; the certified hyperbolic jet a is undecided (turning points; float64 stalls near H at coefficients
  3e3; a descent of the odd part stalls; M36's walks never approach Y_inv and drift to W0 = 0).
- First interval run: B built at the stored decimals has kernel 21 (see 4.2). First controls of two checkers were
  blind (a changed entry on a monomial inside the image; a non-harmonic monomial without z): replaced.
- The six constant functionals were tested for a sign only; combinations (sums of squares over the pivot norms) were
  not searched.

## 8. What this says about the structure (graded)

1. (exact / hand proof) The tower of stages at an axis-type point is a prolongation tower: N_(L+1) = {y in N_L :
   xi(y) tangent to N_L} up to always-solvable rows. This holds with or without symmetry; the invariant theory of
   round 9 is its restriction to a real form.
2. (exact, L = 9..11) The linear structure of the general case is the complexification of the invariant one. The
   half-turn-invariant family is the real form sigma, eta in i R; the reflection-invariant jets (W0 = 0) are the real
   form sigma, eta in R. All special planes of the invariant theory (s = 0, h = 0, h = s, 2h + s = 0, h + 2s = 0,
   5h + 4s = 0, h + s = 0) are the traces of complex-linear conditions on (sigma, eta), which have real codimension 2
   in the general family: there the structure degenerates only in codimension 2 over R.
3. (exact) The z-exponent is the order of the axis derivative; the obstruction space of stage L is graded by it, and
   the odd sector contains the pure towers xi^c C_k with constant coefficients, which do not exist on invariant jets
   below [x z^5].
4. (from the record, restated; Sec. 6) Theorem G and Theorem G* do not depend on the bottleneck of Theorem 1: their
   finite inputs can be stated on non-invariant jets only ((AXG'_10); (A^a_10)), and for arcs it is curves of jets
   that must be excluded, not points. The brief's expectation "the same bottleneck and nothing else" is wrong in the
   other direction: a different statement, on a set without exact description. New here: that statement is the
   prolongation tower of Corollary R1 with 14 explicit functions per step.
5. (numerical + two certified points) On Y' stage 10 fails in every graded piece; nothing vanishes there that the
   count does not force to vanish.
6. (numerical) The non-invariant real jets found so far fit one picture: Y' is the Z/2-symmetry-breaking branch of
   the invariant family along the surface H = {det M = 0} (a pitchfork: odd part ~ t, half-turn t -> -t), on the
   hyperbolic and on the elliptic side. Then H carries both finite statements: (AX)(i) is "four collinearity
   conditions on H" (M65 N1), and the first-order data of Y' along H (the kernel field n) live in the exact
   invariant model. The axis of a hypothetical stellarator-symmetric solution runs in Y' and crosses H at the
   crossing points.
7. (heuristic) The general route is robust against isolated coincidences (Prop. Z) where the crossing route is not;
   its obstacle is geometric (describe the non-invariant real components), not the margin.

## 9. New ideas, and observations not explained

Ideas:
- **J1. Use (AXG'_10) / Prop. Z, not (AXG_10)**, in briefs, K5 and the attempts ledger (the fact graph is right:
  6493f896 rests on 1da07e86); note there that (AXG'_10) is independent of (AX)(i).
- **J2. (A^a_10) as the target of certified numerics** (the referee's odd weight): a 2-fold instead of a 3-fold,
  and a free parameter a; with the second-order condition at the maximum. Stage 9 cannot decide it (the referee's
  range of a*).
- **J3. The Phi_0 tower as a chart-free filter.** t_k = [z^k] Phi_k, k = 4, 5, 6, are polynomial functions of the
  jet that kill the fibre (no pivot enters the functional): every non-invariant stage-10 jet has t_4 = t_5 = t_6 = 0,
  and with [x z^5], [y z^5], [x^a y^b z^4] there are six such functions at stage 10, three at stage 9, one at stage 8.
  Caveat: in a reduced model the levels 5..9 are still eliminated with the pivots W0, sigma, eta, so the natural
  home of this subsystem is the unreduced coefficient system (M36's 706 unknowns, certified numerics) or a filter
  after a solve; as an F4 formulation it is the analogue of I17 and untested.
- **J4. Guards from the pivots**: W0, u11^2 + s2^2, P^2 + h^2 (Sec. 3) for any exact run on general jets; expect
  complex stage-10 jets on the isotropic cones (K8).
- **J5. Certified exclusion on Y' by one functional** (4.2): the method (rank of B on a box + a constant functional)
  works for any certified stage-9 jet and for boxes of jets; with a parametrisation of a compact piece of Y'
  (M36's walks) it gives certified regions.
- **J7. Y' from H, exactly.** If Y' is the pitchfork branch, its germ along H is computable in the invariant
  model: n(e) from M(e) (M40's engine, M56's Q-model), then the second-order coefficients a, c. First test: certify
  one real pitchfork (Krawczyk on the bordered system at M56's / M65's certified points of H, then a Newton-Kantorovich
  ball for a non-invariant jet at small t); then multiprecision continuation from M36's certified jets to H
  (float64 stalls, Sec. 5.3). A positive answer for all samples would make "the non-invariant components" a
  3-fold with an explicit boundary, and (AXG'_10) near H a statement about H.
- **J6. A leafwise reading of the shear**: the image is, to two orders, Re f(zeta, Z') with f holomorphic in zeta
  on the planes Z' = Z - 2 Re(conj(lambda) zeta) = const; equivalently it is killed by
  (d_x + 2 lam_r d_Z)^2 + (d_y + 2 lam_i d_Z)^2. If the exact structure is a (non-flat) leafwise harmonicity, E_C and
  A0 are its curvature terms.

Not explained:
- **O1.** Why the shear vector is 2 (2 S_perp + Hess_perp chi) n (n the curvature normal), i.e. lambda = eta + 2 sigma.
- **O2.** Why the trace-free part and the trace of Hess_perp psi enter the third-order term with the common factor
  5 eta + 4 sigma (r^2 coefficient -24 m (m-1) Q_tf (5 eta + 4 sigma), A1 = -12 tr Q (5 eta + 4 sigma)), and nowhere
  earlier except through W0 = -4 Q_bb.
- **O3.** On eta = 0 the filtration 7, 4, 2 is restored by two new directions (Sec. 3): which pivots replace eta and
  sigma eta there. Not the level-3 kk coordinates c_k: with c_k = 0 the ranks are the same (`d2_eta0.py`,
  `runs/d2_eta0.txt`, one rational point).
- **O4.** r_6 is small (1e-8 .. 1e-3 of |b|) on Y' although never zero: scaling of the monomials, or a reason?
- **O5.** B at a non-solution next to a stage-9 jet has kernel 21: which two of the 23 directions need the lower
  equations (presumably X(c), through Phi_0 = 0).

## 10. Suggested next routes; uses of the tools

1. Referee: Prop. R / Corollary R1 (short), the columns (two engines), Sec. 4.2 (a 12 s certificate), Prop. Z
   (short). Then facts: the general re-centring identity; the fibre image at general jets, L = 9..11;
   non-extension of M36's two certified jets (exact); a note at 6493f896 / 2d14d9a0 / d9e8e3c6 on (AXG'_10) and on
   (A^a_L).
2. A lane on the non-invariant real components (J7): certify the pitchfork, connect M36's certified jets to H in
   multiprecision, look for real components that do not touch H; then a certified description of a compact piece
   of Y' (J5), with (A^a_10) as target (2-folds).
3. J4 (guards) and J3 (filter) before any further exact run on general jets (K18).
4. `m66lib.py` (engine G1): any stage 9..11 column with everything symbolic in under a minute; `Engine(j2=, sub3=,
   sub4=)` specialises to a stratum or a family (invariant jets: `a9_m63check.py`); it would give the pressure
   analogue if the system and the kernel names are replaced. `c1_graded.py`: graded obstruction of any stage-9 jet
   (json or npz of M36's format). `c2_cert10.py`: interval certificate of non-extension.
5. The all-stage form of Sec. 2.4: X39's `allstage_symbolic.py` without the parity restriction.

## 11. Files (all in `swarm/M66/`; logs are `.txt`)

`NOTES.md`; `m66lib.py` (engine G1); `a1_columns.py`, `a2_x0.py` (first runs: `runs/a1_L10.txt`,
`runs/a2_L10.txt`); `a3_structure.py` (`runs/a3_L9.txt`, `a3_L10.txt`, `a3_L11.txt`; `runs/a3_xres_L*.pkl`);
`a4_crosscheck.py` (`runs/a4_crosscheck.txt`); `a5_omega.py`, `a5b_div.py`, `a5c_allL.py`, `a5d_mdep.py`
(`runs/a5_omega.txt`, `a5c_allL.txt`, `a5d_mdep.txt`, `a5d_A0.txt`); `a6_recentring.py` (`runs/a6_recentring.txt`);
`a7_T10.py` (`runs/a7_T10.txt`); `a8_phi0.py` (`runs/a8_phi0.txt`); `a9_m63check.py` (`runs/a9_m63check.txt`);
`c1_graded.py` (`runs/c1_cert.txt`, `runs/c1_samples.txt`); `c2_cert10.py` (`runs/c2_cert10_a.txt`,
`runs/c2_cert10_ell.txt`); `runs/d1_strata.txt` (pooled engine on strata); `d2_eta0.py` (`runs/d2_eta0.txt`);
`b1_pitchfork.py` (`runs/b1_K5_d1.txt`, `runs/b1_graded_K5_d1.txt`, `runs/b1_more.txt`, `runs/b1_*.npz`);
`b2_descend.py` (dead); `b3_homotopy.py`, `b3_batch.sh` (`runs/b3_batch.txt`, `runs/b3_graded_ends.txt`,
`runs/b3_end_*.npz`); `b4_curve.py` (`runs/b4_ell0.txt`, `runs/b4_jeta.txt`); `b5_connect.py`
(`runs/b5_ell0_ell1.txt`); `b6_walk.py` (`runs/b6_walk_jeta.txt`, `runs/b6_homotopy_jeta.txt`); `prior/` (the prior-art test and the
pooled engine). No cluster request. Memory: every run within 3 GB.
