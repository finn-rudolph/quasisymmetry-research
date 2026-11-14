# Theorem C (class (c): all field lines closed, C or D varying from line to line) -- M12

Status (14 Nov, 15:40): the reduction is complete and written below; it rests on ONE structural statement, Lemma D2
(Boozer form) resp. D3 (general form), which is verified exactly at the seeds, at exact non-symmetric solution jets
and (D2) at random jets, but is NOT proved. Everything else is proved here or is an exact computation mod p.

## 1. Setting

P1's normal form (P1 NOTES R1, R24; C3 `closed_line_boozer.md`). Adapted coordinates (psi, s, t), u = d_s,
B = d_t, unit Jacobian, inverse metric = Gram matrix of (grad psi, grad s, grad t) with g^{pp} = E, g^{ps} = F.
Class (c) (all lines closed; symmetry-field definition): b = |B|^2 = b(psi,t), g_st = u.B = c(psi,s),
g_pt = W = w(psi,t) + Lambda(psi,s), w_t = b_psi + p'(psi). Two forms:
- **Boozer form (B)**: c = C(psi) a flux function, D varies along the lines (Lambda_s = C' - D(psi,s)). This is the
  standard (Boozer-coordinate) definition on closed-line surfaces (C3).
- **general form (c)**: c(psi,s) and Lambda(psi,s) both free (symmetry-field / weakest definition).

Unknowns y = (E, F)(psi,s,t), Lambda(psi,s) [and c(psi,s)]; data pi = (b, w, p') do not depend on s; flatness
= six Ricci numerators (`ext_sym.py`, no background relations; denominators are monomials E^a b^c).
M_N(J): P1's extended matrix (`m12lib.build`): columns = Taylor coefficients of dE, dF (degree <= N, 3 variables),
dLambda [, dc] (degree <= N, variables psi, s); rows = five second-order numerators to degree N-2, Raychaudhuri
(R_tt, first order on allowed variations) to degree N-1; J = jet of the background at the base point.
M^{>K}: the columns of degree > K ("top block").

**Relabelling family.** s -> s + alpha(psi) maps solutions to solutions with the same data:
(E, F, Lambda, c)(psi,s,t) -> (E, F + alpha'E, Lambda - alpha'c, c)(psi, s - alpha, t). Hence at EVERY solution jet
    Rel(J) = { alpha v - alpha' r :  alpha in R[psi] },   v = d_s(E,F,Lambda,c),  r = (0, E, -c, 0),
is contained in ker M_N(J) (truncations of formal kernel elements; P1 R24). v is the alpha = 1 member.

## 2. Statement

Let J0 be the base-point jet of a symmetric seed (P1's Solov'ev seeds A, C, D; normalised label, so v = 0).

**Hypothesis (H_k).** For every solution jet J near J0, dim ker M_N^{>N-k}(J) >= dim ker M_N^{>N-k}(J0).
Used with k = 2 (Boozer form, N = 7) and k = 3 (general form, N = 9).

**Exact facts at the seed (mod p = 67108859, `ext_probe.py`, `test_general.py`):** dims of the projection of
ker M_N(J0) on K-jets:
- Boozer form, N = 7: [1,2,3,4,5,6,10,17]; N = 9: [1,...,8,12,19]  ->  = K+1 (the relabelling family) for K <= N-2.
- general form, N = 9: [1,...,7,13,26,43] -> = K+1 for K <= N-3 (P1 R15/R38, reproduced).

**Theorem C (conditional).** Assume (H_2) (Boozer form) resp. (H_3) (general form) at J0. Then every
quasisymmetric equilibrium of class (c) in the Boozer form (resp. general form), of class C^{N+4}, whose N+4-jet in
adapted coordinates at some point x1 is close enough to J0 is Euclidean-symmetric near x1: there is k(psi) != 0 with
k u a Killing field, and D (and C) are flux functions there.

**Proof.** Let K = N-2 (Boozer) or N-3 (general). Lower semicontinuity of rank gives dim ker M_N(J) <= dim ker M_N(J0)
for J near J0; with (H) (which, combined with semicontinuity, makes dim ker M^{>K} constant near J0)
    dim pi_K(ker M_N(J)) = dim ker M_N(J) - dim ker M^{>K}(J) <= dim pi_K(ker M_N(J0)) = K + 1.
[Over Q at J0 itself the last equality needs dim_Q ker M^{>K}(J0) >= its mod-p value; (H) includes this, see
Section 4.] Take a point x near x1 and J = J(x) (jets move continuously). Rel(J) is in ker M_N(J), so the linear map
alpha -> pi_K(alpha v - alpha' r) on polynomials of degree <= K+1 (K+2 dimensions) has a kernel: alpha != 0 with
alpha v = alpha' r modulo degree > K. If ord(alpha) = m >= 1, the degree-(m-1) part of alpha' r is
m alpha_m psi^{m-1} (0, E(x), -c(x), 0) != 0 (E > 0), while alpha v has degree >= m: impossible. So alpha(0) = 1 and
    v = a(psi) r  modulo degree > K,   a = alpha'/alpha a power series in psi alone.
K >= 1, so the 0-jet and the 1-jet at x agree. 0-jet at every x: E_s = 0, c_s = 0, F_s = A E, Lambda_s = -A c with
A := F_s/E. 1-jet, F-component: d_t F_s = A(x) d_t E and d_s F_s = A(x) d_s E = 0; with F_s = A E this gives
(d_t A) E = 0 and (d_s A) E = 0, so A = A(psi). Then c = C(psi), Lambda_ss = 0 (D is a flux function), and
d_s g = A(psi) x (the metric variation r), i.e. L_u g = A(psi)(dpsi (x) u^b + u^b (x) dpsi) (the relabelling identity
L_{alpha u} g = alpha L_u g + alpha'(dpsi (x) u^b + u^b (x) dpsi)). With k = exp(-int A dpsi): L_{ku} g = 0, so ku is a
Killing field; [ku, B] = 0 and ku(p) = 0, so (B, p) is invariant under it. QED

Remark. The last step does not need Theorem A (P1 R24 used it): the 1-jet already forces the Killing property.

## 3. What is proved about the top blocks (all jets, by hand; checked exactly)

Freeze the coefficients at the base point; Euclidean coordinates with B0 = |B0| e_z (so t-independent <-> z-
independent, psi and s are linear in x, y). An allowed variation h (columns) has h_tt = 0, tr h = 0, h_pt and h_st
independent of t (Boozer: h_st = 0).

**Lemma S_ext (top block, every jet).** dim ker(top block, degree N) >= 7 (Boozer) and >= N + 8 (general).
Proof. The second-order rows at degree N-2 see the degree-N columns only through the frozen linearised curvature, whose
polynomial kernel on allowed h is {sym grad zeta}: (sym grad zeta)_zz = 0 gives zeta_z = f(x,y); t-independence of
h_tz gives zeta_perp = z (a - grad f) + g(x,y); div zeta = 0 gives div a = Lap f and g = rot chi. So the kernel is
parametrised by f (degree N+1), chi (degree N+2), a (2-vector of degree N; Boozer: a = lambda n, n = grad psi
direction) with div a = Lap f: dimension 3N+7 (general), 2N+6 (Boozer), N+5 (Theorem A, a = 0). h is AFFINE in z.
The Raychaudhuri rows at degree N-1 see degree-N columns through a constant-coefficient first-order operator, so they
map these h into z-affine polynomials of degree N-1, a space of dimension N + (N-1) = 2N-1 (z-affine <-> t-affine,
because t = alpha z + linear(x,y)). Hence dim ker >= (3N+7) - (2N-1) = N+8, resp. (2N+6) - (2N-1) = 7. QED
Exact: 7 and N+8 at seeds A, C, random jets, solution jets (N = 7, 9); the Raychaudhuri image is ALL of the 2N-1
t-affine polynomials (computed), so the bound is attained.

**Lemma X (t-independent part of the symbol kernel, every jet).** The t-independent elements of ker(top block) at
degree N-1 have dimension >= 4 (Boozer), >= N+4 (general).
Proof. z-independent h in the family above means sym grad(a - grad f) = 0, i.e. a = grad f (no Killing fields of
degree >= 2); Boozer: grad f parallel to n, f = c (n.x)^N. Parameters: chi (N+2) and c (1) [general: f (N+1)];
the Raychaudhuri image of z-independent h is z-independent, N-1 conditions. QED  Exact: 4 and 11 (N = 7).

## 4. The missing statement: Lemma D2 / D3

**Lemma D2 (Boozer form; needed for (H_2)).** For every jet J near J0 (solution jets suffice), every t-independent
element x of the symbol kernel at degree N-1 extends one level: there is x2 of degree N with
sigma_N x2 = -tau x (tau = the level-2 rows applied to x).
Then dim ker M^{>N-2}(J) >= 7 + 4 = 11 = its value at J0 (N = 7), which is (H_2), also over Q at J0.

**Lemma D3 (general form; needed for (H_3)).** At solution jets near J0, in addition, 6 elements with leading degree
N-2 extend two levels (the relabelling element alpha' = psi^{N-2} and 5 more).

Evidence (exact mod p unless said otherwise):
1. Depth-2 elements = exactly the t-independent symbol kernel (Lemma X), at seeds A, C, random jets, solution jets:
   the leading parts of the depth-2 kernel elements are t-independent and span 4 (Boozer) resp. N+4 (general)
   dimensions (`depth2.py`, `show_lead.py`, `ext_shape.py`); the obstruction map ker sigma_{N-1} -> coker sigma_N has
   rank 3 and vanishes exactly on them.
2. Top-1..4 kernels at exact NON-SYMMETRIC (s-dependent) solution jets (`soljets.py`, `test_soljets.py`), N = 7:
   Boozer [7,11,12,13] at two jets, general [15,26,32,34]: identical to seed A. At random NON-solution jets:
   [7,11,11,11] and [15,26,26,26] (D2 holds there too; D3's extra elements need the solution property).
3. Syzygies (`bianchi.py`, `test_bianchi.py`, `extra_syz*.py`): the linearised contracted Bianchi identity gives
   explicit row syzygies valid at every jet on the top two blocks (and on all of M_N at solution jets: Y.M = 0 at
   seed A, exact). They explain 75 of the 97 left-kernel dimensions of the top-two-block matrix (N = 7, Boozer); the
   other 22 are also present at random jets (structural) and involve the Raychaudhuri rows of degree N-1 with
   t-power >= 2 and the pt, ss, st rows. Constructing these 22 for all J would prove D2 (rank T2 <= #rows - 97).
4. Mechanism (`ext_rows.py`): the second-order rows alone, and the Raychaudhuri rows alone, never obstruct
   (obstruction rank 0); jointly rank 3. Since the Raychaudhuri image of the second-order kernel is exactly the
   t-affine polynomials, the obstruction is the t^{>=2} part of the Raychaudhuri residual. For t-independent x the
   second-order extension needs a t^2 term w_2 (t-degree 2 forced), so D2 <=> rho_2D(w_2) = 0 for that forced w_2,
   a statement about the frozen 2D (psi,s) operators and the 1-jet of the coefficients.
