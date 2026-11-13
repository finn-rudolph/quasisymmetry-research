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

## Exactly what is covered

Hypotheses on the solution: (H1) force balance with grad p != 0; (H2) the one-system form with FLUX FUNCTIONS
C(p), D(p) and C != 0 (this is what gives the label with L_u B^flat = 0 and data pi independent of s);
(H3) class C^9 near the point; (H4) the 8-jet J of (E, F, b, w, C, p') at some point x1, in adapted coordinates
with the normalised label, lies in

    R := { J : rank M_6(J) = 163 }        (M_6 has 231 rows, 168 columns; 163 = 168 - 5).

R is Zariski open (its complement Z is the common zero set of all 163 x 163 minors of M_6, polynomials in J
with integer coefficients) and for J in R every kernel vector of M_6(J) is a top-degree symbol-kernel vector
(Lemma S), so d_s(E, F) vanishes at x1; R is open, so it vanishes near x1. Conclusion: u is k(psi) x Killing
near x1. R is not empty: it contains the base-point jets of the six Solov'ev seeds A, C, D (`rigid_rank.py`)
and E, F, G (`kernel_pol.py`), and of four helically symmetric equilibria H1-H4 (`seed_helical.py`: psi_h = a(r) +
delta (h(r) cos m xi + g(r) sin m xi), m = 2, 3, series solutions of the helical Grad-Shafranov equation with
rational Cauchy data; force balance and the normal form are asserted exactly), exact computation mod p. For any other equilibrium, membership of one of its
jets in R is a finite exact computation (`rigid_rank.build_matrix`).

Which symmetric equilibria are covered: those having at least one point with jet in R. Proved: the six seeds
and everything jet-close to them. Expected but not proved here: all axisymmetric and helical equilibria with
C != 0 and |B| not constant on surfaces, outside a proper analytic subfamily (the jets of axisymmetric
solutions are the image of free Cauchy data under a rational recursion, an irreducible set, on which the minors
do not vanish identically). Both symmetry types are represented among the certified seeds (six axisymmetric, four helical).

## What a counterexample must satisfy

A quasisymmetric equilibrium without Euclidean symmetry must be in at least one of these classes:
 (a) C == 0. On compact flux tori with |B| not constant this forces D = 0, i.e. J.B == 0 (NOTES R12). There
     the kernel is larger: at purely poloidal seeds it is the gauge family dF = alpha'(psi) E plus exactly one
     more element (`kernel_pol.py`, exact, N <= 8), so the linear argument does not close (lanes C2, C6).
 (b) C != 0 and EVERY point has its 8-jet in Z (rank M_6(J) <= 162). Equivalently, in Cartesian terms and
     without reference to p: the direction field B/|B| admits a non-Killing zeta with div zeta = 0,
     (sym grad zeta) B = 0, and u is such a zeta (kernel of L = V(B)/Killing; same object as C4's linV).
     This excludes every solution that is jet-close, at a single point, to a seed in R.
 (c) H2 fails: C or D is not a flux function. Possible only if all field lines are closed (constant rational
     iota; C1's caveat): then W = w(psi,t) + Lambda(psi,s) depends on s explicitly, v = d_s y solves an
     INHOMOGENEOUS equation and the theorem says nothing. Note: if d_s D != 0 no Euclidean symmetry is
     possible at all (symmetric solutions have L_u B^flat = kappa(psi) C dpsi), so this class is either empty
     or made of counterexamples.
 (d) H1 or H3 fails: grad p = 0 on open sets, B = 0 on open sets, or finite smoothness (lane C8).
 (e) isodynamic points are in Z (control seed B: kernel grows with N), but isodynamic fields are excluded by
     the problem statement.

## Remarks

1. Scope. A nonlinear statement about all solutions near the seed (jet-close at one point), not only about
   first-order deformations; no analyticity, no toroidal topology. It is NOT a global nonexistence proof:
   class (b) is not shown to be empty.
2. Near-axis expansions (P2: non-axisymmetric solutions of the axis-free tower through second order) do not
   contradict the theorem: a truncated expansion is not an exact solution, and the obstruction here sits at
   the 8-jet of the metric (about the 9-jet of B), far beyond second or third order in the distance from the
   axis. The theorem predicts that a floor must appear at high order if the limit is near a symmetric field.
3. Depth. The projection of ker M_N on K-jets has dimension [2,6,7,7,12] at N = 4, [2,2,2,2,2,7] at N = 5 and
   0 (K <= N-1) for N = 6..9: this is the "hidden compatibility condition of high order" of the report.
4. Controls. Seed B (Psi = Psi(R): cylinders, isodynamic) is not rigid: kernel projection grows with N.
5. Evidence level. Lemma S: hand proof plus exact checks at random jets. Rank at the seeds: exact mod p
   (a lower bound over Q, which is what is needed). Seed jets: exact, verified against the symbolic Ricci
   numerators. Matrix builder: unit test. Refereed and accepted by P2 (bulletin 11-12 23:30: mechanism, Lemma S
   and the semicontinuity argument by hand; rigid_rank.py rerun; matrix builder not rechecked).

## Addendum (second P1 instance, 13 Nov)

- Form of the hidden condition (NOTES R25): modulo row syzygies the step N-1 -> N puts a square obstruction on
  ker M_{N-1} (7 x 7 at N = 6: a 5 x 5 sub-principal block on the symbol kernel g_5 and a 2 x 2 block O_2 on the
  family parametrised by the 0-jet of v; 5 x 5 for N >= 7). So every solution satisfies O_2(J) d_s(E,F) = 0 and
  class (b) is {det O_2(J) = 0 at every point} plus two conditions per further order. Counts exact mod p at seed A;
  O_2 not extracted in closed form; squareness at non-symmetric solution jets not proved.
- The only known exact non-symmetric QS solutions (sheared theta-pinch, isodynamic) are infinitesimally rigid inside
  QS-MHS (NOTES R21, R27; float64 jets, N = 10): no non-isodynamic solution branches off them at first order, and at
  the unsheared theta-pinch none does for C != 0.
- Class (c) (closed lines, D per line): the same mechanism would give nonlinear rigidity near the seeds if a structural
  rank bound for the top-degree block of the extended operator were proved (NOTES R24).
