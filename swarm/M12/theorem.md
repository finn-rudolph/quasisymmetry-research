# Theorem C (class (c): all field lines closed, C or D varying from line to line) -- M12

Status (14 Nov, 18:40): BOOZER FORM (C a flux function, D varying from line to line; the standard definition on
closed-line surfaces) PROVED: Theorem C below, with Lemma D2 proved in Section 5 (hand proof, zeta-picture) and the
exact computations at seeds A, C, D (two primes, `certify_p*.txt`). GENERAL FORM (C and D per line): the top two
blocks are controlled as well (Section 5b); conditional on Lemma D3 (third block) only, which is verified exactly at
the seeds and at non-symmetric solution jets but not proved.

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

**Exact facts at the seeds (mod p = 67108859 and p = 33554393, `certify.py`, `certify_p67108859.txt`, `certify_p33554393.txt`):** for P1's
Solov'ev seeds A, C, D (all three identical), dims of the projection of ker M_N(J0) on K-jets and top-block kernels:
- Boozer form, N = 7: rank M_7 = 259 of 276; projection [1,2,3,4,5,6,10,17] (= K+1, the relabelling family, for
  K <= N-2 = 5); kernels of the top 1..4 degree blocks 7, 11, 12, 13. (N = 9 at seed A: [1,...,8,12,19].)
- general form, N = 9: rank M_9 = 507 of 550; projection [1,...,7,13,26,43] (= K+1 for K <= N-3); top blocks
  17, 30, 36, 37 (P1 R15/R38 reproduced).
At exact NON-symmetric solution jets (`soljets.py`; Ricci numerators solved through degree 2, Raychaudhuri through 3,
which fixes everything the top blocks depend on) the top-block kernels are the same: Boozer [7,11,12,13] (N = 7 and 9),
general [15,26,32,34] (N = 7) and [17,30,36,37] (N = 9), at both primes.

**Theorem C.** (Boozer form: unconditional, (H_2) is proved in Section 5. General form: assuming (H_3).)
Let J0 be the seed jet A, C or D. Then every
quasisymmetric equilibrium of class (c) in the Boozer form (resp. general form), of class C^{N+3} (C^10 for N = 7),
whose (N+2)-jet in adapted coordinates at some point x1 is close enough to J0 is Euclidean-symmetric near x1: there is k(psi) != 0 with
k u a Killing field, and D (and C) are flux functions there.

**Proof.** Let K = N-2 (Boozer) or N-3 (general). Lower semicontinuity of rank gives dim ker M_N(J) <= dim ker M_N(J0)
for J near J0; with (H) (which, combined with semicontinuity, makes dim ker M^{>K} constant near J0)
    dim pi_K(ker M_N(J)) = dim ker M_N(J) - dim ker M^{>K}(J) <= dim pi_K(ker M_N(J0)) = K + 1.
[Over Q at J0 itself the last equality needs dim_Q ker M^{>K}(J0) >= its mod-p value (rank_Q >= rank_p gives only
the other inequality); the structural bound of Section 5 gives it, since J0 is itself a solution jet.] Take a point x near x1 and J = J(x) (jets move continuously). Rel(J) is in ker M_N(J), so the linear map
alpha -> pi_K(alpha v - alpha' r) on polynomials of degree <= K+1 (K+2 dimensions) has a kernel: alpha != 0 with
alpha v = alpha' r modulo degree > K. If ord(alpha) = m >= 1, the degree-(m-1) part of alpha' r is
m alpha_m psi^{m-1} (0, E(x), -c(x), 0) != 0 (E > 0), while alpha v has degree >= m: impossible. So alpha(0) = 1 and
    v = a(psi) r  modulo degree > K,   a = alpha'/alpha a power series in psi alone.
K >= 1, so the 0-jet and the 1-jet at x agree. 0-jet at every x: E_s = 0, c_s = 0, F_s = A E, Lambda_s = -A c with
A := F_s/E. 1-jet, F-component: d_t F_s = A(x) d_t E and d_s F_s = A(x) d_s E = 0; with F_s = A E this gives
(d_t A) E = 0 and (d_s A) E = 0, so A = A(psi). Then c = C(psi), Lambda_ss = 0 (D is a flux function), and
d_s g = A(psi) x (the metric variation r). The relabelling family is the derivative of the pull-back of g under the
flow of alpha u, so in P1's variables L_{alpha u} g = alpha v - alpha' r, i.e. L_{alpha u} g = alpha L_u g -
alpha' r. With v = A r and k = exp(int A dpsi) != 0: L_{ku} g = (kA - k') r = 0, so ku is a Killing field;
[ku, B] = 0 (B(k) = 0) and ku(p) = 0, so (B, p) is invariant under it. QED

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

## 4. Lemma D2 (proved in Section 5) and Lemma D3 (open)

**Lemma D2 (Boozer form; needed for (H_2)).** For every solution jet J near J0, every t-independent
element x of the symbol kernel at degree N-1 extends one level: there is x2 of degree N with
sigma_N x2 = -tau x (tau = the level-2 rows applied to x).
Then dim ker M^{>N-2}(J) >= 7 + 4 = 11 = its value at J0 (N = 7), which is (H_2), also over Q at J0.

**Lemma D3 (general form; needed for (H_3); OPEN).** At solution jets near J0, in addition, 6 elements with leading
degree N-2 extend two levels (the relabelling element alpha' = psi^{N-2} and 5 more; 6 for both N = 7 and N = 9).

Evidence collected before the proof of D2 (exact mod p unless said otherwise):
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
   t-power >= 2 and the pt, ss, st rows (not needed any more: Section 5 proves D2 directly).
4. Mechanism (`ext_rows.py`): the second-order rows alone, and the Raychaudhuri rows alone, never obstruct
   (obstruction rank 0); jointly rank 3. Since the Raychaudhuri image of the second-order kernel is exactly the
   t-affine polynomials, the obstruction is the t^{>=2} part of the Raychaudhuri residual. For t-independent x the
   second-order extension needs a t^2 term w_2 (t-degree 2 forced), so D2 <=> rho_2D(w_2) = 0 for that forced w_2,
   a statement about the frozen 2D (psi,s) operators and the 1-jet of the coefficients.

## 5. Proof of Lemma D2 at solution jets (Boozer form)

Let J be the jet at x0 of a Boozer-form class-(c) solution and N >= 3. Write T2 = M_N^{>N-2} (columns of degree N-1,
N). It is block triangular: level-1 rows (second-order rows of degree N-3, Raychaudhuri rows of degree N-2) see only
the degree-(N-1) columns, through the principal symbol sigma_{N-1}; level-2 rows (degrees N-2 and N-1) see degree-N
columns through sigma_N and degree-(N-1) columns through tau. Hence
    dim ker T2 = dim ker sigma_N + dim { x in ker sigma_{N-1} : tau x in im sigma_N }.          (5.1)
The first term is >= 7 (Lemma S_ext). We exhibit 4 independent extendable x.

(a) The relabelling element alpha = psi^N/N (alpha' = psi^{N-1}): alpha v - alpha' r is in ker M_N(J) and has zero
(N-2)-jet; its leading part -psi^{N-1} r(x0) = -psi^{N-1}(0, E0, -C0) is t-independent with dLambda != 0. Extendable.

(b) X^chi := { x in ker sigma_{N-1} : x t-independent, dLambda = 0 }. In the frozen Euclidean frame (B0 = e_z, |B0| = 1
after scaling) these are h = sym grad zeta_N with zeta_N = (rot chi, 0) (z-independent, horizontal, divergence-free),
chi of degree N+1, and the level-1 Raychaudhuri condition. By Lemma S (P1), on such h the Raychaudhuri symbol is
rho(h) = -(div h).a = -(1/2) a.Lap(zeta_N), a = grad_B B (field-line curvature vector; its horizontal part is
b := d_z B_perp(x0) = M_{perp z}, M = grad B(x0)). So X^chi = { zeta_N = rot chi : b.Lap(zeta_N) = 0 }, i.e.
(b_x d_y - b_y d_x) Lap chi = 0: Lap chi = c (b.x)^{N-1} plus harmonic chi: dim X^chi >= 3. These have dLambda = 0 and
are independent of (a).

Claim: every x in X^chi extends. Proof. Work with vector fields (Cartesian jets at x0, metric delta). At a solution
jet, for any zeta, h = L_zeta g has dRic(h) = L_zeta Ric = 0 exactly. If L_zeta g is an ALLOWED variation up to
degree N (div zeta = 0, sigma := (grad zeta + grad zeta^T)B with sigma(B) = 0, sigma ^ dpsi = 0, L_B sigma = 0, at the
corresponding orders), its truncation x + x2 (in P1's variables) satisfies every second-order row to degree N-2 and
every Raychaudhuri row to degree N-2 (the cut-off part has degree >= N+1), and the Raychaudhuri rows of degree N-1
equal Res := -rho_tt(residual of degree N+1), a polynomial of degree N-1.
Take zeta = zeta_N + zeta_{N+1}, B = e_z + M x + O(2), dpsi = n0 + O(1) with n0 horizontal.
- Degree N-1: sigma_{N-1} = (grad zeta_N + grad zeta_N^T) e_z = 0 (zeta_N horizontal and z-independent). Allowed.
- Degree N: sigma(B) = 0 gives d_z zeta_{N+1,z} = 0, zeta_{N+1,z} = f'(x,y). L_B sigma = 0 at degree N-1 is
  d_z sigma_N = 0 with sigma_N,perp = d_z zeta_{N+1,perp} + grad f' + S_N (M_{perp perp} x_perp + z b),
  S_N := grad zeta_N + grad zeta_N^T; hence
        zeta_{N+1,perp} = -(z^2/2) S_N b + z a'(x,y) + g'(x,y).                                  (5.2)
  div zeta_{N+1} = 0: the z^2 coefficient is -(1/2) div(S_N b) = -(1/2) b.Lap(zeta_N) = 0 (definition of X^chi);
  the z^1 and z^0 coefficients ask div a' = div g' = 0. Boozer condition sigma_N parallel to n0:
  a' + grad f' = lambda' n0 - S_N M_{perp perp} x_perp, solvable for any lambda' by the 2D Helmholtz decomposition.
  So L_zeta g is allowed up to degree N; set x2_0 := its degree-N part in P1's variables.
- The second-order rows of level 2 vanish on (x, x2_0); the Raychaudhuri rows of level 2 give Res. x2_0 has
  t-degree <= 2 (only (5.2) is quadratic in z; z^2 <-> t^2 under the frozen linear change of coordinates), x is
  t-independent, so tau^R x is t-affine and the t^2-part of Res is rho_2D(w_2), w_2 = sym grad_perp(zeta') with
  zeta' := -(1/2) S_N b (horizontal, z-independent, div zeta' = 0). By Lemma S again
        rho(sym grad zeta') = -(1/2) b.Lap(zeta') = (1/4) b.Lap(S_N b) = (1/2) (b.grad)(b.Lap zeta_N) = 0,
  using b.Lap(S_N b) = b_i b_j (d_i Lap zeta_j + d_j Lap zeta_i) = 2 (b.grad)(b.Lap zeta_N). So Res is t-affine.
- Lemma S_ext: the Raychaudhuri rows map the frozen second-order kernel at degree N (which does not change the
  second-order rows of level 2) ONTO the t-affine polynomials of degree N-1 (rank 2N-1: computed at J0, hence near J0
  by semicontinuity, and <= 2N-1 always). Pick k there with rho(k) = -Res: x2 = x2_0 + k extends x. QED (claim)

Hence, at every solution jet J near J0, dim ker M_N^{>N-2}(J) >= 7 + 3 + 1 = 11, the value at J0 (N = 7, exact mod
two primes). Over Q at J0: >= 11 by this lemma, <= 11 by the mod-p rank; so the projection identity of Section 2 holds
over Q at J0, and (H_2) holds near J0. With Section 2 this proves Theorem C for the Boozer form. QED

Checks consistent with the proof (exact mod p): at seeds A, C and at two non-symmetric solution jets the depth-2
leading parts are 4 = 3 (t-independent, dLambda = 0) + 1 (relabelling); the second-order extension of a
t-independent x needs t-degree exactly 2 (ext_rows.py: forced t^2 term), and the joint extension exists.

### 5b. Depth 2 for ALL t-independent symbol-kernel elements (both forms)

General t-independent element of the frozen kernel at degree N-1: zeta_N = (rot chi, f) with f of degree N
(Boozer: f = c (n0.x)^N), h = sym grad zeta_N, sigma = h(B,.) = grad f = d(phi) a CLOSED 1-form in (psi, s).
(1) Raychaudhuri symbol on such h, exact in adapted coordinates: since h_tt = 0 and d_t sigma_l = 0 exactly,
dGamma^i_tt = -h^i_l a^l (no first-order sigma term); in dGamma^i_jt the first-order part is
(1/2)(d_j sigma^i - d^i sigma_j + d_t h^i_j), and d sigma = 0, d_t h = 0. Hence rho(h) = -(div h).a =
-(1/2)(b.Lap(rot chi) + a_z Lap f), a = grad_B B = (b, a_z), a_z = M_zz.
(2) Allowedness at degree N (sigma(B) = 0, L_B sigma = 0, div = 0) forces
    zeta_{N+1,z} = -z g.(M_pp x_p) - (z^2/2) g.b + f',   zeta_{N+1,perp} = -(z^2/2)(S^chi b + a_z g) + z sigma^ + g'',
g = grad f (the z^2 terms of sigma and of grad zeta_z cancel because g is a gradient; the z-linear terms cancel because
Hess f is symmetric); div zeta_{N+1} = 0 needs, at z^2, b.Lap(rot chi) + a_z Lap f = 0: exactly the level-1
Raychaudhuri condition; z^1, z^0: div sigma^ = g.b, div g'' = g.(M_pp x_p), solvable.
(3) The z^2-coefficient zeta'' = (-(1/2)(S^chi b + a_z g), -(1/2) g.b) is z-independent, divergence-free, with closed
sigma'' = -(1/4) grad(g.b); by (1) its Raychaudhuri image is -(1/2) a.Lap zeta'' =
(1/4)[b.Lap(S^chi b) + 2 a_z (b.grad) Lap f] = (1/2)(b.grad)[b.Lap(rot chi) + a_z Lap f] = 0.
(4) As in Section 5 the remaining residual is t-affine and is absorbed by the frozen second-order kernel.
So at solution jets near J0 every t-independent element of ker sigma_{N-1} extends one level: the top two blocks have
kernel >= 7 + 4 = 11 (Boozer) and >= (N+8) + (N+4) = 2N+12 (general form; 26 at N = 7, 30 at N = 9), the seed values.
For the general form this is NOT yet (H_3): the third block needs Lemma D3 (Section 4): at seed A the 6 depth-3
leading parts are t-independent, have dLambda, dc != 0 with (dLambda, dc) = grad phi, phi in a HYPERPLANE of the
degree-(N-1) polynomials in (psi, s) (containing psi^{N-1}, the relabelling element); no chi-type element (dLambda =
dc = 0) survives two levels (`depth3.py`). A proof would run the same zeta-computation one level further (z^3, z^4
terms, 2-jet of B).

## 6. Scope

- Covered (Boozer form): quasisymmetric equilibria with grad p != 0, all field lines closed, symmetry field u with
  u.B = C(psi) a flux function and D (J.B = -C - D B^2) varying from line to line, of class C^10, whose adapted 9-jet at
  one point is close to that of a seed in R_C := { J : rank M_7(J) - rank M_7^{>5}(J) = 127 } (Boozer unknowns
  E, F, Lambda); R_C is Zariski open in the symmetric jets and contains A, C, D (two primes). Conclusion: k(psi) u is
  a Euclidean Killing field near that point, D and C are flux functions there (so the solution is also in the
  one-system form), and an analytic solution on a connected domain is Euclidean-symmetric everywhere.
- The argument is local and needs no analyticity and no global (closed-line) information; closed lines are only what
  makes D per line possible. Theorem A is not used.
- NOT covered: (1) the general form with C varying too (symmetry-field / triple-product definitions on closed-line
  surfaces): needs Lemma D3, see Section 4; (2) solutions all of whose jets are outside R_C (the analogue of class (b));
  (3) J.B = 0 (C = 0; not pursued); (4) finite smoothness below C^10.
