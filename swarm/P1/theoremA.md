# Theorem A (P1): nonlinear local rigidity near generic axisymmetric seeds

Status: proof complete given (i) the exact computations of `rigid_rank.py` / `kernel_proj.py` (arithmetic mod
p = 67108859; reproducible in about 30 s) and (ii) the symbol lemma below (hand proof, cross-checked at random
data by `symbol_kernel.py`). Checks of the code: `seed.py` (the six symbolic Ricci numerators vanish identically
on the seed jets), `test_matrix.py` (matrix builder against direct series evaluation, 0 mismatches of 2772).

## Setting

(B, p) a quasisymmetric equilibrium in the one-system form with C(p) != 0 on the region considered, of class
C^9. Flux label psi with L_u B^flat = 0 (exists iff C != 0; C6, P2). Adapted coordinates (psi, s, t): u = d_s,
B = d_t, unit Jacobian. Then (NOTES R1; C6 normal form)

    g = beta^2 / b + gamma,   beta = B^flat = w(psi,t) dpsi + C(psi) ds + b(psi,t) dt,  w_t = b_psi + p'(psi),

gamma the metric induced on TM / B, det gamma = 1/b. The inverse metric on (dpsi, ds) is
[[E, F], [F, (b + F^2)/E]], E = |grad psi|^2, F = grad psi . grad s. Unknowns of three variables: y = (E, F).
Data pi = (b, w, C, p') do not depend on s. Flatness is Phi[y; pi] = 0: the six Ricci numerators, polynomial in
the jets of y and pi (`linop_build.py`), five of second order in y and one (Ric(B,B), Raychaudhuri) of first
order. u is k(psi) x Killing  <=>  d_s y = 0 (NOTES R2; BKM Theorem "uKf").

## The mechanism

Phi contains no explicit s and pi is independent of s. So for every solution, v := d_s y satisfies

    L_{y,pi} v := (dPhi/dy)[y; pi] v = 0                                                    (1)

exactly: v solves the linearisation at y itself, with delta pi = 0. Fix a point x0 and N >= 1. Expanding (1) in
Taylor series at x0, the five second-order equations to degree N-2 and the first-order one to degree N-1, gives
M_N(J) vhat = 0, where vhat are the Taylor coefficients of v of degree <= N and M_N is a matrix polynomial in
the jet J of (y, pi) at x0 (order <= N+2 suffices). Let M'_N be M_N with the two columns of degree 0 removed.

    Criterion P(J):  rank M_N(J) = rank M'_N(J) + 2   (i.e. every kernel vector has zero 0-jet).

If P holds at the jet of a solution at x0, then v(x0) = 0.

## Symbol lemma

Let H be the set of columns of degree N. The block M_N[., H] has non-zero entries only in the rows of top degree
and is the principal symbol sigma_N(J) (second-order parts of the five equations, first-order part of the
Raychaudhuri equation), acting on homogeneous polynomials of degree N.

Lemma S. dim ker sigma_N(J) >= 5 for every jet J and every N >= 1, with equality if the curvature vector of the
field line, a_perp = (grad_B B)_perp, is non-zero and the second-order symbol is the generic one.

Proof. A variation of y with pi fixed is a variation h of g with h(B, .) = 0, tr_g h = 0. Freeze coefficients at
x0 and use Cartesian coordinates with B/|B| = e_z. The second-order part of delta Ric is the linearised
curvature of h; its polynomial kernel is h = L_zeta g0 (Saint-Venant) with (sym grad zeta) e_z = 0, div zeta = 0,
whose general solution is zeta = (-z f_x + chi_y, -z f_y - chi_x, f), f(x,y) harmonic, chi(x,y) arbitrary. For h
homogeneous of degree N: f of degree N+1 (2 dimensions), chi of degree N+2 (N+3 dimensions), no Killing fields
among them, so this kernel has dimension N+5. The first-order part of delta Ric(B,B), for B and the volume
fixed, is rho(h) = -[ (B.grad) tr(M h) + (div h) . a ], M = grad B, a = grad_B B (from Ric(B,B) =
-B.grad(div B) - tr(M^2) + div(grad_B B) and delta Gamma). On the chi-part rho(h) = (a_x d_y - a_y d_x) Laplace chi,
on the f-part rho(h) = -2|B| M^{ab} f_ab: both are polynomials in (x, y) only, homogeneous of degree N-1, a space
of dimension N. Rank-nullity: dim ker >= (N+5) - N = 5. If a_perp != 0 the chi-part alone is onto, so equality. QED
(`symbol_kernel.py`: dimension 5 for N = 3..8 at six random jets, at an isodynamic point and at all seeds.)

## Theorem A

Let J0 be the jet at x0 of one of the Solov'ev seeds A, C, D of `rigid_rank.py` (Psi = c1 R^4/8 + c2 Z^2/2 +
c3 R^2 + c4 (R^4 - 4 R^2 Z^2), F^2 = f0^2 - 2 c2 (Psi - Psi0); rational parameters, C != 0, |B| not constant on
surfaces), in adapted coordinates built from the transversal Z = Z0 (`seed.py`). Then there is a neighbourhood
V of J0 in the space of 8-jets such that every quasisymmetric equilibrium (C != 0, class C^9) whose 8-jet in
adapted coordinates at some point lies in V has d_s E = d_s F = 0 in a neighbourhood of that point, i.e. its
symmetry field u is k(psi) times a Euclidean Killing field there. If the solution is analytic and its domain
connected, it is Euclidean-symmetric everywhere.

Proof. Take N = 6. Computation (exact mod p, hence a lower bound for the rank over Q): ker M_6(J0) mod p has
dimension 5 and zero projection on all coefficients of degree <= 5. With Lemma S (dim ker sigma_6 >= 5 over R,
and these symbol-kernel vectors, extended by zero, lie in ker M_6): over Q, ker M_6(J0) is exactly the
5-dimensional symbol kernel, rank M'_6(J0) = #columns - 2 - 5, and P(J0) holds.
Openness: for J near J0, rank M_6(J) >= rank M_6(J0) (semicontinuity), and rank M'_6(J) <= #columns - 2 - 5 by
Lemma S (which holds for every J). Hence rank M'_6(J) = rank M'_6(J0) and rank M_6(J) = rank M'_6(J) + 2: P(J).
Let y be a solution with 8-jet at x1 in V. Jets at points near x1 stay in V, so v = d_s y vanishes at every
point near x1. Then d_s gamma = 0 there, L_u g = 0, u is Killing (in the normalised label). Analytic
continuation gives the last statement. QED

## Remarks

1. Scope. This is a nonlinear statement about all solutions near the seed (jet-close at one point), not only
   about first-order deformations, and it needs no analyticity or toroidal topology. It is NOT a global
   nonexistence proof: a non-symmetric solution may exist far from every symmetric one.
2. Generic rigidity. The rigid set {J : P(J)} is Zariski open in jet space (given Lemma S it is the set where
   rank M_6 is maximal). The 8-jets of axisymmetric solutions form an irreducible variety (image of the free
   Cauchy data under the Cauchy-Kovalevskaya recursion), so the theorem holds near every axisymmetric
   equilibrium outside a proper algebraic subset of jets (this subset contains the isodynamic ones).
3. Necessary condition for a counterexample. Every non-symmetric quasisymmetric equilibrium with C != 0
   has, at every point, rank M_6(J) < #columns - 5: its 8-jets satisfy all maximal-minor equations of an
   explicit 231 x 168 matrix. `rigid_rank.build_matrix` evaluates this test for any jet (it is the natural
   exact test for a candidate, or a way to see how far an approximate solution is from being exact).
4. Depth. The projection of ker M_N on K-jets has dimension [2,6,7,7,12] at N = 4, [2,2,2,2,2,7] at N = 5 and
   0 (K <= N-1) for N = 6..9: the obstruction appears when v is expanded to degree 6, i.e. at the 8-jet of the
   metric / roughly the 9-jet of (B, p). This is the "hidden compatibility condition of high order".
5. Controls. Seed B (Psi = Psi(R): cylinders, isodynamic) is not rigid: kernel projection grows with N.
6. Not covered: C = 0 (no normalised label; if also D = 0 the report's extra deformation lives here; if
   D != 0 see NOTES R9), isodynamic points, grad p = 0, and u.B = c(psi, s) (closed-line weak QS).
