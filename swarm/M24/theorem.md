# M24: the stellarator-symmetric vacuum case. Theorem, structural lemmas, proofs

Evidence levels. Sections 3, 3b, 5, 6, 6b, 8 contain complete hand proofs (LEMMA level; Section 2 lists what is used
from other lanes), with exact symbolic checks of every expansion used (`lemmaS_check.py`, `lemma1g_check.py`; logs in `runs/`). The three finite algebraic statements (P), (B),
(R*) of Section 4 are NOT proved in general: they are decided by exact computation on samples (CLAIM level;
`result.md`, Sections 2-4). Theorems 1 and 2 are proved implications from them. Finite jets are not fields: (P), (B), (R*) are
statements about finite jets, and the theorems use them only at points of one symmetry line of an actual analytic field.

## 0. Summary

- **Theorem 1** (axis with definite transverse Hessian of the flux function; Section 5): (P) + (B) imply that there is NO
  stellarator-symmetric vacuum field with a quasisymmetry witness and such an axis. (R) is not needed; the witness is
  automatically analytic and anti-invariant; the case "u Killing" is contradictory by itself (Lemma K).
- **Theorem 2** (no assumption on the Hessian, analytic witness assumed; Section 6): (P) + (B) + (R*) imply the same.
- **(R) for all stages is reduced to ONE finite statement (R*) at stage 9** by a structural lemma (Lemma S, Proposition R1,
  Proposition R2; Section 3): if dG = 0 along the line and B restricted to the line is the restriction of a helicoid field,
  then B is that helicoid field. (R*) says that the stage-9 line conditions force the two level-3 numbers chi_xxy, chi_xxz
  to take their helicoid values.
- **Lemma S'** (Section 3): a vacuum QS field with W != 0 on a line transversal to u and B is determined by the 4-jet of
  chi along that line (unique continuation). In the stellarator-symmetric case: by the two complex functions c_1(x), c_3(x).
- **Lemma 1G** (Section 8): M22's propagation lemma holds for every divergence-free field with the parity structure of
  the line, with F' replaced by the component along the line of the field-line curvature, e_x.(B.grad)B. For equilibria
  with pressure this is P' (P = p + |B|^2/2), and the propagating object is the strain of u/a(p).
- Exceptional loci (Section 4, remarks): the axis point (a = 0) is never needed; the cluster's exceptional axis jets for
  B(9) are the complex points h = +- i k/2, r = h, with no real points.

## 1. Setting and notation

Witness system (M16):   E:  Delta chi = 0,  div u = 0,  [u, grad chi] = 0,  u . grad chi = 1.
B = grad chi, F = |B|^2, G = B(F) = B.grad F, H = B(G), W = det(grad F, grad G, B), S_u = sym grad u, psi a (local)
function with grad psi = u x B (it exists: curl(u x B) = -[u,B] = 0). On solutions u(F) = u(G) = u(H) = 0 and S_u B = 0
(M22 Lemma 0). "Symmetric" means u Killing.

sigma(x,y,z) = (x,-y,-z) is the rotation by pi about the line l (the x-axis); rho = (y^2+z^2)^(1/2); w = y + i z.
Stellarator symmetry about l: chi o sigma = -chi (equivalently sigma_* B = -B and chi = 0 on l) and sigma_* u = -u.
Then on l: B and u are perpendicular to l, F is even, G is odd, grad F is parallel to l, grad G perpendicular to l.

"f = O(rho^m) on l" : f and all its derivatives of order < m vanish on l. Then f = f_m + O(rho^(m+1)) with f_m(x; y, z)
homogeneous of degree m in (y,z) (coefficients smooth in x), the "normal part of degree m"; [f]_m denotes it.
d_x keeps the order, a normal derivative lowers it by one.

Normal form at a point p of l with B(p) != 0 (X27): translate p to 0, rotate about l so that B(p) is a positive multiple
of e_z, replace (chi, u) by (chi/b, b u), b = |B(p)| (E is invariant). Then
    B0 = e_z,  u0 = (0, a, 1),  Hess chi = [[0,h,k],[h,0,0],[k,0,0]],  Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]],
with five real numbers (a,h,k,r,t), the "second jet". (Parity kills the other entries; d_z u_x = ah + k is the x-component
of [u,B] = 0 and d_x u_z = -(ah+k) is the x-derivative of u.B = 1.) Along l these are analytic functions of the point, and
    s := (r+t)/2 = S_u(e_x, e_perp)   is the only component of the strain on l,
    F' = 2 k b^2,      grad G = g (e_y - a e_z),   W = 2 k g   (M22 Proposition 6 (a)),
    a = 0  <=>  u x B = 0 at p  <=>  grad psi(p) = 0,
    Phi := a h^2 - k (r - h)   (the helical hypersurface is Phi = 0; M22 Proposition 4).
In invariant terms B0' = b (h e_y + k e_z) and B0'' = b (chi_xxy e_y + chi_xxz e_z), where B0(x) := B(x,0,0) and ' = d/dx.

"Invariant stage-L jet" (M16, X27, X29): a Taylor polynomial pair (chi of degree L, u of degree L-1) in the normal form,
chi odd and u anti-invariant under sigma, solving all equations of E of level <= L (chi_k has level k, u_(k-1) has level k).
The L-jet at a point of l of a stellarator-symmetric solution of E, put in normal form, is a real invariant stage-L jet
for every L.

## 2. Used from other lanes (with the place where it is proved, and its status)

- (M22 theorem.md, accepted) Lemma 0: for chi harmonic and v in V(B) := {div v = 0, S_v B = 0}: [v,B] = grad f,
  Delta f = 0, v(F) = 2 B(f), f = v.B. Lemma 1: if S_v = O(rho^n) on l, n >= 2, and F' != 0 on a dense subset of l, then
  S_v = O(rho^(n+1)). Proposition 2: for anti-invariant v in V(B) with S_v = 0 on l, the first normal part of S_v is
  alpha (e_x e_x - e_perp e_perp), alpha = -v0''.(y,z), and the quadratic part of v at a point of l is the explicit
  linear function of (alpha_y, alpha_z) given there (alpha_y, alpha_z are the coefficients of xy and xz in v_x); so
  S_v = O(rho^2) on l <=> alpha = 0 on l. Corollary 3: an analytic solution of E on a connected open set containing a
  segment of l, stellarator-symmetric, F not constant on l, with S_u = O(rho^2) on l has u Killing on the whole set.
  (I re-derived Proposition 2 (b), (c); Section 8 reproves Lemma 1 in greater generality.)
- (X27 degenerate_geometry.md, accepted in outline; I re-derived both) Lemma A: let B, u be C^2 near a closed C^2 curve
  Gamma with B != 0 tangent to Gamma, curl B = 0, [u,B] = 0, u(F) = 0 and u = h B on Gamma with h nowhere zero. Then h and
  F are constant on Gamma (F = F0), and grad F = 2 F0 kappa is nowhere zero on Gamma (kappa the curvature vector).
  Lemma B: if moreover grad psi = B x u with psi in C^3, d psi = 0 on Gamma, and Q the transverse Hessian of psi, then on
  Gamma: grad G = -(h sqrt(F0))^(-1) Q J grad F, with J the rotation by 90 degrees in the normal plane; grad G is normal
  to Gamma (G = 0 along Gamma).
- (C7 resonant_vacuum_lemma.md, accepted by P1) a harmonic chi with grad chi . grad |grad chi|^2 = 0 on a connected
  open set is a x_3 + b or a (phi + lambda x_3) + b up to a rigid motion. NOT needed for Theorems 1, 2 (Proposition R2
  produces the helicoid function directly); quoted only for orientation.
- (L4 vacuum_theorem.md, lemma2_class_a_axis.md, in the report) for a weakly QS vacuum field with nested tori around a
  regular closed axis and field lines dense on a dense set of tori, C := u.B = c(psi) with c != 0 near the axis; then
  u/c(psi) is a normalised witness (E holds). This is how E arises from the usual definition; see Lemma N (c).

## 3. Structural lemmas for the case dG = 0 on the line (new; hand proofs)

### Lemma H (harmonic and constant along a real direction)
Let P(y,z) be a real homogeneous polynomial of degree n >= 2 with (d_y^2 + d_z^2) P = 0 and (u0 . grad) P = 0 for a
real vector u0 != 0. Then P = 0. More generally, a non-zero harmonic homogeneous polynomial of degree n >= 1 in two
variables has no repeated real linear factor.
Proof. P = Re(C w^n) = |C| r^n cos(n theta - theta_0) has 2n simple zeros on the circle, so it has no repeated real
linear factor. If (u0.grad)P = 0, then P = c lambda^n with lambda the linear form vanishing on u0; for n >= 2 this has a
repeated factor, so c = 0.  QED
(Over C the statement fails exactly for isotropic u0, u0.u0 = 0: lambda^n is then harmonic. `lemmaS_check.py`, Part C.)

### Lemma S (rigidity of agreement with a field of constant strength along its lines)
Let l' be an open segment of l. Let chi_h be harmonic near l' with G_h := grad chi_h . grad |grad chi_h|^2 = 0
identically, and beta(x) := the normal component of grad chi_h on l' non-zero (B_h not tangent to l). Let chi = chi_h + xi be
harmonic near l', and let u be a C^1 vector field near l' with u(G) = 0, G := grad chi . grad |grad chi|^2, whose normal
component u0(x) on l' is non-zero. If xi = O(rho^m) on l' for some m >= 4, then xi = O(rho^(m+1)) on l'.
Consequently, if chi and chi_h are real-analytic, xi = O(rho^4) on l' implies chi = chi_h near l'.
No parity assumption is needed. In the stellarator-symmetric case u0 and beta are the values of u and B_h on l.

Proof. (1) xi_m is harmonic in (y,z): the normal part of degree m-2 of Delta xi = 0 is (d_y^2 + d_z^2) xi_m = 0, because
d_x^2 xi = O(rho^m). So xi_m = Re(C(x) w^m).
(2) G = 2 Hess chi (grad chi, grad chi) is cubic in chi, and with B_h = grad chi_h
    G - G_h = 2 B_h^i B_h^j d_i d_j xi + 4 B_h^i (d_j xi) d_i d_j chi_h + (terms quadratic and cubic in xi).
The first term is O(rho^(m-2)) with normal part of degree m-2 equal to 2 (beta . grad_perp)^2 xi_m (only i, j in {y,z}
lower the order twice); the second is O(rho^(m-1)); the others are O(rho^(2m-3)), and 2m-3 >= m-1. Since G_h = 0:
    G = O(rho^(m-2)),     [G]_(m-2) = 2 (beta . grad_perp)^2 xi_m = 2 m (m-1) Re(C beta_c^2 w^(m-2)),   beta_c := beta_y + i beta_z,
a harmonic homogeneous polynomial of degree m-2 in (y,z).   (`lemmaS_check.py`, Part A: m = 3, 4, 5.)
(3) u(G) = 0 at normal degree m-3: u_x d_x G = O(rho^(m-2)), (u_perp - u0) . grad_perp G = O(rho^(m-2)), so
    (u0 . grad_perp) [G]_(m-2) = 0.
(4) By Lemma H (degree m-2 >= 2): [G]_(m-2) = 0, i.e. Re(C beta_c^2 w^(m-2)) = 0, so C beta_c^2 = 0, C = 0 (beta != 0).
Hence xi_m = 0 at every x where u0 != 0 and beta != 0, so on l' by continuity. For analytic data induction on m gives
vanishing to infinite order at a point, hence xi = 0.  QED

Remark (m = 3). For m = 3 the same computation gives [G]_1 = 12 Re(C beta_c^2 w), a linear form, and (3) only says that
it is a multiple g lambda of the linear form with kernel u0: one real condition on C, and no rigidity. This is why the
hypothesis dG = 0 on l enters Proposition R1.

### Lemma S' (unique continuation along a line for vacuum QS fields with W != 0)
Let chi_1, chi_2 be real-analytic and harmonic near an open segment l' of a straight line l, B_i = grad chi_i, and suppose
that near l' both satisfy the triple-product form of weak quasisymmetry, T_i := det(grad F_i, grad G_i, grad H_i) = 0.
Assume that on a dense subset of l': W_2 != 0, B_2 is not tangent to l, and u_2 := grad F_2 x grad G_2 / W_2 is not
tangent to l. If chi_1 - chi_2 = O(rho^5) on l', then chi_1 = chi_2.
(So such a field is determined by its 4-jet along l'. For a stellarator-symmetric field with W not identically zero
on the symmetry line: chi is determined by the two complex functions c_1(x) = B0 and c_3(x), where
chi = Re(c_1 w) + Re(c_3 w^3) - |w|^2 Re(c_1'' w)/8 + O(rho^5).)

Proof. Let xi = chi_1 - chi_2 = O(rho^m), m >= 5, xi_m = Re(C w^m) as in Lemma S (1). Work near a point of l' where the
three conditions hold. The differences F_1 - F_2, G_1 - G_2, H_1 - H_2 are O(rho^(m-1)), O(rho^(m-2)), O(rho^(m-3)), and
    [H_1 - H_2]_(m-3) = 2 (beta . grad_perp)^3 xi_m = 2 m (m-1)(m-2) Re(C beta_c^3 w^(m-3)),
beta the normal part of B_2 on l (`lemmaS_check.py`, Part B). W_1 - W_2 = O(rho^(m-3)), so W_1 != 0 nearby and
u_1 := grad F_1 x grad G_1 / W_1 satisfies u_1 - u_2 = O(rho^(m-3)). Where W_i != 0, T_i = 0 is u_i(H_i) = 0. So
    0 = u_1(H_1) - u_2(H_2) = u_1(H_1 - H_2) + (u_1 - u_2)(H_2),
the last term is O(rho^(m-3)), and the normal part of degree m-4 of the first is (u0 . grad_perp) [H_1 - H_2]_(m-3) with
u0 the normal part of u_2 on l. Lemma H (degree m-3 >= 2) gives [H_1 - H_2]_(m-3) = 0, so C beta_c^3 = 0, C = 0.
Induction and analyticity as before.  QED
(Lemma S' is not used in Theorems 1 and 2. It shows that the invariant problem is an overdetermined system of ordinary
differential equations along l for four real functions.)

### The helicoid functions adapted to l
For x0 in R and vectors v1, v2 in the normal plane with v1 . v2 = 0, v1 != 0, let A be the line through (x0,0,0) with
direction e2 := J e1, e1 := v1/|v1| (J the rotation by 90 degrees in the (y,z)-plane), and
    chi_hel[x0, v1, v2] := |v1| arctan( (e1 . (y,z)) / (x - x0) ) + v2 . (y,z)        (x != x0).
In cylindrical coordinates (R, phi, Z) about A with phi = 0 on l this is d phi + c Z (d = +-|v1|, c e2 = v2): M22's helical
family, C7's helicoid function. It is harmonic, odd under sigma, G = 0 identically, and
    grad chi_hel = v1/(x - x0) + v2   on l.
For v1 = 0 put chi_hel = v2 . (y,z) (constant field). `hel_jet_check.py` contains its Taylor expansion in the normal form.

### Lemma ODE (which restrictions to l are helicoidal)
Let B0: I -> R^2 be C^2 on an interval with B0 . B0' != 0. Then B0 = v1/(x - x0) + v2 on I with v1 . v2 = 0 if and only if
    B0'' = 2 |B0'|^2 B0' / (B0 . B0')   on I.                                                        (ODE)
In the normal form at a point: (ODE) <=> chi_xxz = 2 (h^2 + k^2) and k chi_xxy = 2 h (h^2 + k^2).
Proof. For B0 = v1/X + v2, X = x - x0: B0' = -v1/X^2, B0'' = 2 v1/X^3, B0.B0' = -|v1|^2/X^3, |B0'|^2 = |v1|^2/X^4, so
(ODE) holds. Conversely (ODE) is a regular analytic second-order system where B0.B0' != 0, and for any initial values
(b0, b1) at x1 with b0.b1 != 0 the function with X1 = -(b0.b1)/|b1|^2, v1 = -b1 X1^2, v2 = b0 + b1 X1 is of the stated
form (v1.v2 = -X1^2 (b0.b1 + |b1|^2 X1) = 0) with these initial values; uniqueness gives the claim on I (B0.B0' = -|v1|^2/X^3
does not vanish on the solution). Normal form: B0 = e_z, B0' = (h, k), B0'' = (chi_xxy, chi_xxz), B0.B0' = k; (ODE) is
homogeneous of degree one in B0 and rotation invariant, so it can be read in the normal form.
(`lemmaS_check.py`, Part D.)  QED

### Proposition R1 (dG = 0 on the line and helicoidal restriction => helicoid field)
Let (chi, u) be a real-analytic solution of E on a connected open set N containing an open segment l' of l, chi odd under
sigma on a sigma-invariant neighbourhood of l' and u perpendicular to l on l'. Suppose
 (i)  grad G = 0 on l' (g = 0 on l'), and
 (ii) B = v1/(x - x0) + v2 on l' with constants v1 . v2 = 0, B != 0 on l'.
Then chi = chi_hel[x0, v1, v2] + const near l', hence B = grad chi_hel on N minus the axis A, G = 0 identically, and B is
invariant under the rotations about A and the translations along A.

Proof. xi := chi - chi_hel is harmonic and odd, so xi = 0 on l and all derivatives of xi with an even number of normal
indices vanish on l; by (ii) grad xi = 0 on l'. Hence xi = O(rho^3) on l'. Lemma S (2) with m = 3: [G]_1 =
12 Re(C beta_c^2 w), beta = B on l' (non-zero), and (i) says [G]_1 = 0 (G = 0 on l by parity). So C = 0, xi = O(rho^4), and
Lemma S applies (u(G) = 0 holds on solutions of E; u != 0 on l' because u.B = 1). So xi = 0 near l'. B and grad chi_hel
are analytic on the connected set N \ A and agree on an open set.  QED

### Proposition R2 ((R*) makes the case dG = 0 helicoidal)
Assume (R*) (Section 4). Let (chi, u) be a real-analytic stellarator-symmetric solution of E on a connected open set N
containing an open segment I of l on which B != 0, with F' not identically zero on I. If g = 0 on I and s is not identically
zero on I, then there are x0, v1 != 0, v2 with v1 . v2 = 0 such that B = grad chi_hel[x0, v1, v2] on N. In particular G = 0
on N: |B| is constant along the field lines.

Proof. I'' := {p in I : s(p) k(p) != 0} is open and dense in I (analytic functions, not identically zero). At p in I'' the
9-jet of (chi, u) in normal form is a real invariant stage-9 jet whose line function d_y G(x,0,0) vanishes identically
(grad G = g (e_y - a e_z) with g = 0 on I), so it satisfies [x^j] d_y G(x,0,0) = 0 for all j; s != 0, k != 0. By (R*)
its level-3 coefficients satisfy chi_xxz = 2(h^2+k^2), k chi_xxy = 2h(h^2+k^2), i.e. (ODE) holds at p (Lemma ODE). So B0
solves (ODE) on every component of I'' (B0.B0' = k b^2 != 0 there), hence is helicoidal on such a component l', and
Proposition R1 applies on l'.  QED

## 3b. Two lemmas about the axis

### Lemma N (the normalised witness is analytic and anti-invariant; rank two on an elliptic axis)
Let B = grad chi be a vacuum field near a closed curve Gamma, B != 0 tangent to Gamma, and u a C^2 field near Gamma with
div u = 0, [u,B] = 0, u.B = 1 and u x B = 0 on Gamma; psi with grad psi = u x B (single-valued near Gamma because u x B
vanishes on Gamma), Q its transverse Hessian on Gamma.
 (a) If Q is definite at every point of Gamma, then W != 0 on Gamma.
 (b) On the open set {W != 0}: u = grad F x grad G / W, so u is real-analytic there. If sigma_* B = -B, then
     sigma_* u = -u on {W != 0} intersected with its sigma-image.
 (c) (Reduction from the usual definition.) If u~ is a C^2 field with div u~ = 0, [u~,B] = 0, u~(F) = 0, B x u~ = grad psi~
     and C := u~.B = c(psi~) with c continuous and non-vanishing near Gamma, then u := u~/c(psi~) satisfies the
     hypotheses above on the set where c != 0 (L4 Theorem V2, steps 1-2). c(0) != 0 holds for nested tori around a closed
     axis with definite Q (L4 Lemma 2, whose proof only uses that C and its first derivatives vanish on Gamma if c(0) = 0).
Proof. (a) u(F) = B.grad(u.B) + B.[u,B] = 0 (M18's identity for curl-free B), u(G) = B(u(F)) + [u,B](F) = 0. On Gamma,
u = B/F, so Lemma A applies with h = 1/F0: grad F =: q is a non-zero normal vector, and Lemma B gives
grad G = -(h sqrt(F0))^(-1) Q J q, a normal vector (the sign convention for psi is immaterial). Then
W = B . (q x grad G) = +- sqrt(F0) det(q, grad G) = +- h^(-1) (J q) . Q (J q) != 0 for definite Q (det(q, v) = (Jq).v).
(b) u is orthogonal to grad F and grad G, which are independent where W != 0, and u.B = 1: u = grad F x grad G / (B .
grad F x grad G). F o sigma = F, G o sigma = -G, so (grad F x grad G)(sigma x) = -D sigma (grad F x grad G)(x)
(det D sigma = 1) and W o sigma = W.  (c) as cited.  QED

### Lemma K (a Killing witness has no extremal flux surface: no nested tori)
Let (chi, u) solve E on a connected neighbourhood N of a closed curve Gamma tangent to B, with B != 0 and u x B = 0 on
Gamma, and let u be a Killing field. Then u is a rotation field about a line A, Gamma is a circle about A, and in a
meridional half-plane psi (grad psi = u x B) satisfies Delta^* psi := psi_RR - psi_R / R + psi_ZZ = 0. Consequently psi
has no local extremum at the point where Gamma meets the half-plane unless psi is constant near Gamma. In particular
the transverse Hessian of psi on Gamma is not definite, and Gamma is not a strict local extremum set of psi.

Proof. On Gamma, u = B/F is tangent and non-zero, so Gamma is a closed orbit of the Killing field u: u = omega d_phi is a
rotation (omega != 0; translations and screw motions have no closed orbits) and Gamma is a circle about its axis A.
[u,B] = 0 makes the cylindrical components of B independent of phi. div B = 0 gives a function Psi(R,Z) with
R B_R = -Psi_Z, R B_Z = Psi_R, and (curl B)_phi = 0 is Delta^* Psi = 0. u x B = -B x u = omega grad Psi (for B = grad Psi x
grad phi + B_phi e_phi and u = omega R e_phi: B x u = omega (grad Psi x e_phi) x e_phi = -omega grad Psi). So psi = omega Psi
+ const. Delta^* is elliptic without zeroth-order term near the point (R > 0): the strong maximum principle applies.
A definite transverse Hessian, or a strict extremum, would give a non-constant solution with an interior extremum.  QED
(With definite Q this is also X27's Lemma C. Lemma K needs no hypothesis on Q and no density of field lines.)

## 4. The three finite algebraic statements

All three are statements about REAL invariant jets in the normal form of Section 1, for all real second jets
(a,h,k,r,t) in the stated range. By the dilations and the rotation by pi about e_z (remark 5 below) one may take
k = 1 wherever k != 0.

**(P)** (X29's pointwise statement). There is no real invariant stage-11 jet with s != 0 and W != 0 (i.e. k g != 0).

**(B)** (M22's base case, restricted to a != 0). Let a != 0, k != 0, t = -r (zero strain at the point). Every real
invariant stage-9 jet over such a second jet which satisfies the line conditions
    [x^j] (d_y u_x + d_x u_y)(x,0,0) = 0,   0 <= j <= 6      (zero strain along the line, to the visible order)
has alpha_y = alpha_z = 0, i.e. the coefficients of xy and xz in u_x vanish (the quadratic part of u is that of a Killing
field; M22 Proposition 2).

**(R\*)** (the helicoid values; replaces "R(L) for all L"). Let k != 0 and s != 0. Every real invariant stage-9 jet over
such a second jet which satisfies the line conditions
    [x^j] (d_y G)(x,0,0) = 0,   0 <= j <= 5      (W = 0 along the line, to the visible order)
satisfies   chi_xxz = 2 (h^2 + k^2)   and   k chi_xxy = 2 h (h^2 + k^2).
(The statement is void for second jets over which no such jet exists; by M22's computations this is the case off the
helical hypersurface Phi = 0.)

Lemma Phi (the first equation of (R*) is the hypersurface). For an invariant jet of stage >= 3 with g = 0 and a != 0:
    chi_xxz = h^2 + 2 k^2 + k (r - h)/a,     so     chi_xxz - 2 (h^2 + k^2) = -Phi / a.
Proof. On l, Hess_perp F = 2 B0' (x) B0' + 2 (d_m d_n grad chi) . B0, hence (using Delta chi = 0) its trace is
2 |B0'|^2 - 2 B0 . B0''. The first derivatives of B(F) = G and u(F) = 0 on l give, with M := Hess_perp F / F':
M B0 = -B0' + grad_perp G / F' and M u0 = u0' - 2 s e_perp (M22 Proposition 4, proof). In the normal form (B0 = (0,1),
u0 = (a,1), B0' = (h,k), u0' = (t, -ah-k), e_perp = (1,0) in the (y,z)-plane, F' = 2k) and with g = 0: M_yz = -h,
M_zz = -k, a M_yy + M_yz = t - 2s = -r, so tr M = (h - r)/a - k and 2k ((h - r)/a - k) = 2 (h^2 + k^2) - 2 chi_xxz.  QED
(The parametric model reproduces this with a free: chi_xxz - 2(h^2+1) = -h^2 - h/a + r/a at k = 1, no free variable;
`rpar_build.py`, `runs/gen_ahsw_test.txt`.)
So (R*) <=> "jets with W = 0 along the line and s != 0 exist only on Phi = 0, and there k chi_xxy = 2h(h^2+k^2)".

Remarks.
1. Only real jets matter. Over C all three statements have exceptions: M18's quadric, and the locus 4h^2 + k^2 = 0
   (M22 for R(9); for B(9) the cluster found, on the axis plane a = 0, exactly the two points h = +- i k/2, r = h,
   t = -h: `runs/a0_hI.txt`, `result.md` Section 3). A proof by Groebner bases must therefore carry such sums of squares as guards.
2. The axis point. (B) is NOT needed at a = 0, and is false there over C (remark 1). On the line of an actual field
   a(p) = 0 means grad psi(p) = 0; in both theorems this happens only at isolated points of the line (the axis crossing),
   alpha is continuous along the line, and (B) is applied on the dense complement (proofs of Theorems 1, 2, step 3).
   Likewise (R*) and (P) are applied at points with a != 0 if one wishes; I keep a = 0 in their statements because the
   known evidence covers it.
3. Loci that cannot be avoided by this density argument: any algebraic condition on the second jet that could hold
   identically along the line, e.g. h = 0 (B0 of constant direction along l: the umbilic stratum), or a pivot factor of a
   parametric computation. Each statement must hold ON such strata as well, which is why the three statements are
   formulated for all real second jets, and why a parametric certificate with guards G_1 ... G_m != 0 has to be
   completed by the same statement on each locus G_i = 0 (a job with one parameter less). The loci s = 0 and g = 0 are
   exactly of this kind for (P): they are handled by (B) and (R*), with the line conditions added.
4. F' = 0 (k = 0) is never needed: k != 0 at the axis crossing (X27 Lemma A), hence on a dense subset of the line.
5. Symmetries of the three statements (isometries and dilations preserving the normal form): the reflection y -> -y
   maps (a,h,k,r,t) to (-a,-h,k,-r,-t); the rotation by pi about e_z, (x,y,z) -> (-x,-y,z), maps it to (-a,h,-k,r,t);
   the dilation chi(q) -> chi(lambda q)/lambda, u(q) -> u(lambda q) maps it to (a, lambda h, lambda k, lambda r, lambda t).

## 5. Theorem 1 (axis with definite transverse Hessian)

**Hypotheses.** Gamma is a closed C^2 curve in R^3; B = grad chi is a vacuum field (curl B = 0, div B = 0; chi may be
multivalued) on an open neighbourhood N of Gamma, with B != 0 on Gamma and B tangent to Gamma; u is a C^2 vector field
on N with
    div u = 0,   [u, B] = 0,   u . B = 1,   and u x B = 0 on Gamma;
psi (grad psi = u x B, psi in C^3) has a DEFINITE transverse Hessian Q at every point of Gamma;
sigma is the rotation by pi about a line l, sigma(N) = N, sigma(Gamma) = Gamma, and sigma_* B = -B.
(By Lemma N (c) this is the situation of a weakly quasisymmetric vacuum field with nested flux tori around a closed
axis, stellarator-symmetric about l, in class (b): C = u.B a non-vanishing function of psi near the axis; that is
automatic if the field lines are dense on a dense set of the tori. |B| is not constant on the tori near the axis:
grad F != 0 on Gamma.)

**Theorem 1.** If (P) and (B) hold, these hypotheses are contradictory: no such field exists.

Proof. Step 0 (regularity and symmetry of the witness). By Lemma N (a), W != 0 on Gamma. Let N0 be the connected
component containing Gamma of {W != 0} intersected with its sigma-image; it is open, connected and sigma-invariant
(sigma maps it to a component containing sigma(Gamma) = Gamma). By Lemma N (b), u = grad F x grad G / W is real-analytic
and anti-invariant on N0.
Step 1 (the line). sigma restricted to Gamma is an involution reversing the direction of B, so it has exactly two fixed
points; let x0 be one of them: x0 lies on l, and B(x0), u(x0) are perpendicular to l. Let I be the connected component of
the intersection of l with N0 containing x0, an open interval, and V a convex sigma-invariant neighbourhood in N0 of a compact
subinterval of I containing x0 in its interior (again called I). On V there is a potential chi with chi(x0) = 0; then
chi o sigma + chi is constant (its gradient is D sigma B o sigma + B = 0), equal to 0. So (chi, u) is a real-analytic
stellarator-symmetric solution of E on V, and at every p in I its L-jet in normal form is a real invariant stage-L jet
(B != 0 on I because W != 0). On I: W = 2 k g != 0, so k != 0 and g != 0. Since grad psi = u x B vanishes near Gamma only
on Gamma (definite Q), and l is transversal to Gamma at x0 (it is perpendicular to B(x0)), after shrinking I: a != 0 on I
minus {x0}.
Step 2 (the strain vanishes on the line). If s(p) != 0 for some p in I, the 11-jet at p is a real invariant stage-11 jet
with s != 0 and W != 0, contradicting (P). So s = 0 on I, i.e. S_u = 0 on I.
Step 3 (base case and propagation). Let p in I, p != x0. The 9-jet at p is a real invariant stage-9 jet with a != 0,
k != 0, t = -r, and the function x -> S_u(e_x, e_perp)(x,0,0) vanishes identically, so the line conditions of (B) hold.
By (B), alpha_y(p) = alpha_z(p) = 0. alpha is continuous on I, so alpha = 0 on I, i.e. S_u = O(rho^2) on I (M22
Proposition 2). F is not constant on I (F' = 2 k b^2 != 0). By M22 Corollary 3, u is a Killing field on V, hence S_u = 0 on
the connected set N0 by analyticity.
Step 4. u is a Killing field near Gamma: by Lemma K the transverse Hessian of psi on Gamma is not definite.
Contradiction.  QED

Which instances are used: (P) at second jets with W != 0 and a != 0 arbitrarily close to an axis-type jet with definite
Q = diag(h - t, r - h) (or at the axis-type jet itself, if s(x0) != 0); (B) at zero-strain second jets with a != 0 and
W != 0. (R*) is not used: dG != 0 at the crossing.

## 6. Theorem 2 (no assumption on the Hessian)

**Hypotheses.** Gamma is a closed curve; B and u are real-analytic vector fields on a connected open neighbourhood N of
Gamma with curl B = 0, div B = 0, div u = 0, [u,B] = 0, u.B = 1; B != 0 on Gamma, B is tangent to Gamma and u x B = 0 on
Gamma; sigma(N) = N, sigma(Gamma) = Gamma, sigma_* B = -B, sigma_* u = -u; and Gamma is a strict local extremum set of the
flux function: there is a neighbourhood N' of Gamma with psi != psi(Gamma) on N' minus Gamma (grad psi = u x B; this is
the meaning of "the level sets of psi near Gamma are tori nested around Gamma, labelled by psi").

**Theorem 2.** If (P), (B) and (R*) hold, these hypotheses are contradictory: no such field exists.

Proof. As in Theorem 1, sigma has a fixed point x0 on Gamma, x0 in l, B(x0) perpendicular to l. Let I be an open interval
of l around x0 in N on which B != 0, V a convex sigma-invariant neighbourhood of I in N, chi the odd potential on V. The
functions a, k, s, g are real-analytic on I.
 - k(x0) != 0: Lemma A (X27) applies on Gamma (u = B/F there), so grad F(x0) != 0; F is sigma-even, so grad F(x0) is
   parallel to l, and F'(x0) != 0.
 - a is not identically zero on I: otherwise grad psi = 0 on I and psi = psi(x0) = psi(Gamma) on I, which contains
   points off Gamma.
Three cases (s and g are analytic on I).
(1) s and g both not identically zero. Then there is p in I with s(p) g(p) k(p) != 0; its 11-jet contradicts (P).
(2) s = 0 on I. For p in I with a(p) k(p) != 0 (a dense open subset), (B) gives alpha(p) = 0 as in Theorem 1, step 3; so
    alpha = 0 on I, S_u = O(rho^2) on I, and u is Killing on N (M22 Corollary 3, analyticity, N connected). By Lemma K,
    psi is constant near Gamma or has no extremum on Gamma: both contradict the strict extremum.
(3) g = 0 on I and s not identically zero. By Proposition R2, B = grad chi_hel[x0', v1, v2] on N (v1 != 0 because
    F' != 0), i.e. B = (d/R) e_phi + c e_Z in cylindrical coordinates about a line A, d != 0. Gamma is a closed field
    line, so c = 0 (otherwise Z is strictly monotone along field lines) and Gamma is a circle R = R0, Z = Z0.
    F = d^2/R^2 and u(F) = 0 give u . e_R = 0, so grad psi = u x B = -(d/R) u_Z e_R: psi is locally a function of R alone.
    Then psi = psi(Gamma) on the piece of the cylinder R = R0 near any point of Gamma, which contains points off
    Gamma: contradiction with the strict extremum.  QED

Remark. In case (3) the conclusion G = 0 already contradicts "|B| varies on the flux surfaces": F is invariant under the
commuting fields u and B, which span the tangent planes of the surfaces psi = const where grad psi != 0. The proof above
does not need that hypothesis.

Which instances are used: as in Theorem 1, and (R*) at second jets with s != 0, k != 0 (a != 0 if one wishes).

## 6b. Theorem 0 (the local form; replaces M22's conditional theorem)

**Theorem 0.** Assume (P), (B), (R*). Let (chi, u) be a real-analytic solution of E on a connected open set N containing
an open segment I of l, stellarator-symmetric about l (chi odd on a sigma-invariant neighbourhood of I, u anti-invariant),
with B != 0 on I, F not constant on I, and u x B not identically zero on I. Then either u is a Killing field on N, or
B = grad chi_hel[x0, v1, v2] on N (a helicoid field d phi + c Z, G = 0, flux surfaces coaxial cylinders). In both cases B
has a continuous Euclidean symmetry.
Proof. a, k, s, g are analytic on I, a and k not identically zero. If s and g are both not identically zero, (P) is
contradicted at a point with s g k != 0. If s = 0 on I: (B) on the dense set {a k != 0}, continuity of alpha, M22
Corollary 3. If g = 0 on I and s is not identically zero: Proposition R2.  QED
(The hypothesis u x B not identically zero on I is only used to apply (B) at points with a != 0. Theorems 1 and 2 are
Theorem 0 plus the two facts about a closed axis: grad F != 0 at the crossing, and neither alternative is compatible with
nested tori (Lemma K; cylinders). The conclusion "symmetric" of the brief thus sharpens to "does not exist".)

## 8. Strain propagation for arbitrary divergence-free fields; equilibria with pressure

(There is no Section 7: the evidence for (R*), (B), (P) is in `result.md`, Sections 2-4.)

### Setting
B is a smooth vector field near a segment of l with div B = 0 and
  (L')  on l:  B != 0,  B perpendicular to l,  and d_m B_n = 0 for m, n in {y, z}
(true if sigma_* B = -B and B != 0 on l: B_x is odd and B_y, B_z are even in (y,z)). No equation for curl B is assumed.
b = |B0|, e_par = B0/b, e_perp = e_par x e_x (so (e_x, e_perp, e_par) is right-handed), eta, zeta the normal coordinates
along e_perp, e_par, J = curl B, F = |B|^2, V(B) = {v : div v = 0, S_v B = 0}, and
    kappa_l(x) := e_x . (B.grad)B / |B|^2   on l,
the component along l of the curvature vector of the field line through the point ((B.grad)B = |B|^2 kappa + (B.grad
log|B|) B, and B is perpendicular to e_x). In vacuum kappa_l = F'/(2F). If (curl B) x B = grad p, then
(B.grad)B = grad(p + F/2) and kappa_l = P'/F with P := p + F/2 the total pressure, ' = d/dx on l.

### Lemma 0G (identities; `lemma1g_check.py`, Part A)
For arbitrary smooth fields w, B, with f = w.B and S = sym grad w:
    [w,B] = grad f + J x w - 2 S B,
    w(F) = 2 B(f) - 2 w.(J x B) - 2 S(B,B),
    Delta f = J.curl w - w.curl J + w(div B) - B(div w) + 2 div(S B).
Hence for div B = 0 and w in V(B):  w(F) = 2 B(f) - 2 w.(J x B)  (a),   Delta f = J.curl w - w.curl J  (b).
Proof. L_w B^flat = d(i_w B^flat) + i_w dB^flat = (grad f + J x w)^flat and L_w B^flat = (2 S B + [w,B])^flat give the
first; w(F) = 2 S(B,B) + 2 B.[w,B] gives the second; div[w,B] = w(div B) - B(div w) and div(J x w) = w.curl J - J.curl w
give the third.  QED

### Lemma 1G (the zero strain propagates from second order on; any divergence-free B with (L'))
Let v in V(B) be smooth and S_v = O(rho^n) on l for some n >= 2. Then
 (i)  there is a Killing field K with w := v - K = O(rho^(n+1)) on l, and for every x the normal part of degree n+1 of w
      is c(x) eta^(n+1) e_x;
 (ii) c(x) kappa_l(x) = 0 for every x.
Consequently, if kappa_l != 0 on a dense subset of l, then S_v = O(rho^(n+1)) on l.

Proof. (i) is M22's Lemma 1 (i), whose proof uses only D^2 v = O(rho^(n-1)), S_w B0 = 0 at normal degree n and div w = 0.
(ii) By (L'), B = B0(x) + (b_eta eta + b_zeta zeta) e_x + O(rho^2) with b_eta = d_eta B_x, b_zeta = d_zeta B_x on l, and
b b_zeta = e_x.(B.grad)B = b^2 kappa_l. w is in V(B); f = w.B = O(rho^(n+2)) with
    f_(n+2) = c eta^(n+1) (b_eta eta + b_zeta zeta) + b W,    W := e_par . w_(n+2).
(a) at normal degree n+1: [w(F)]_(n+1) = c F' eta^(n+1) = 2 b b' c eta^(n+1); [2 B(f)]_(n+1) = 2 b d_zeta f_(n+2) =
2 b c b_zeta eta^(n+1) + 2 b^2 d_zeta W; [2 w.(J x B)]_(n+1) = 2 c eta^(n+1) e_x.(J x B0) = 2 c eta^(n+1) (b b_zeta - b b'),
because J x B = (B.grad)B - grad F/2. The terms in c cancel and d_zeta W = 0: W = d(x) eta^(n+2).
(b) at normal degree n: [Delta f]_n = (d_eta^2 + d_zeta^2) f_(n+2) = (n+2)(n+1)(c b_eta + b d) eta^n + (n+1) n c b_zeta
eta^(n-1) zeta, and [J.curl w - w.curl J]_n = J.(grad_perp(c eta^(n+1)) x e_x) = -(n+1) c (J.e_par) eta^n. The coefficient
of eta^(n-1) zeta gives c b_zeta = 0, i.e. c kappa_l = 0. If kappa_l != 0 on a dense set, c = 0 on l, w = O(rho^(n+2)) and
S_v = S_w = O(rho^(n+1)).  QED
Machine check: `lemma1g_check.py`, Part B (n = 2, 3, 4; generic B with (L'), not curl-free; generic W_(n+2)):
[w(F) - 2B(f) + 2w.(J x B)]_(n+1) = -2 b^2 d_zeta W and the stated [Delta f]_n, identically.

### Corollary 1V (vacuum) and Corollary 1P (pressure)
(V) For B = grad chi harmonic: kappa_l = F'/(2F), and Lemma 1G is M22's Lemma 1.
(P) Let (B, p) be a quasisymmetric equilibrium in the one-system form (M19, X24):
    curl B = -u - D(p) B,   u = (C(p) B + grad p x B)/F,   div B = 0,   B.grad p = 0,   u.grad F = 0,
with C != 0, and let a(p) be a non-vanishing solution of a'/a = (C' - D)/C. Then v := u/a(p) lies in V(B):
div u = 0, u(p) = 0 and S_u B = (C' - D) grad p / 2 (README, shared facts) give div v = 0 and
S_v B = S_u B / a - (a'/(2a^2)) (grad p (u.B) + u (B.grad p)) = ((C' - D) - (a'/a) C) grad p / (2a) = 0.
(u = a(p) K with K Killing is the symmetric case: X18, X24.) Since (curl B) x B = grad p, kappa_l = P'/F. So:
if B satisfies (L') on l (true for p o sigma = p, sigma_* B = -B, B != 0 on l), P' != 0 on a dense subset of l and
S_v = O(rho^n) on l for some n >= 2, then S_v = O(rho^(n+1)) on l.

### Proposition 2P and Corollary 3P (pressure analogues of M22's Proposition 2 and Corollary 3)
Proposition 2P. Let B satisfy (L') and let v in V(B) be anti-invariant under sigma with S_v = 0 on l. Then statements
(a), (b), (c) of M22's Proposition 2 hold verbatim: Dv = omega(x) x on l with omega = e_x x v0', the first normal part of
S_v is alpha (e_x e_x - e_perp e_perp) with alpha = -v0''.(y,z), the quadratic part of v at a point of l is the same
linear function of (alpha_y, alpha_z), and S_v = O(rho^2) on l <=> v0'' = 0 on l.
Proof. M22's proof of (a)-(c) uses only the anti-invariance of v, S_v B = 0 and tr S_v = 0.  QED

Corollary 3P. Let (B, p) be a real-analytic quasisymmetric equilibrium as in (P) on a connected open set containing a
segment of l, with analytic profiles and C != 0, stellarator-symmetric about l (p o sigma = p, sigma_* B = -B), B != 0 on
the segment and P = p + |B|^2/2 not constant on the segment. If the strain of v = u/a(p) and its first derivatives
vanish on the segment (equivalently: S_v = 0 on l and v restricted to l is affine in x), then v is a Killing field on
the whole set: u = a(p) K, and B, p are invariant under K ([K,B] = [u,B]/a - B(1/a) u = 0, K(p) = u(p)/a = 0).
Proof. v is analytic and anti-invariant (u is: grad p is invariant and B anti-invariant). P' is analytic and not
identically zero. Lemma 1G with n = 2, 3, ... and analyticity.  QED

Remarks. 1. At the crossing of l with a closed regular axis of an equilibrium with C != 0: grad p = 0 and F is constant
on the axis, (B.grad)B = grad P = F0 kappa there, and kappa != 0 (X27 Lemma A is stated for this case), so P' != 0 at
the crossing: the hypothesis on P is automatic.
2. What is missing for a pressure analogue of Theorems 1, 2: the finite statements. The base case "zero strain of u/a
along the line => v0'' = 0" and the pointwise statement are X32's subject (invariant MHS stage 12, undecided, on the
cluster); the dG = 0 alternative has not been examined with pressure.
3. Lemma 1G does not use force balance or quasisymmetry: for any divergence-free field and any v in V(B), the only
obstruction to propagating S_v = O(rho^2) from a line of this type is a field-line curvature orthogonal to the line.
