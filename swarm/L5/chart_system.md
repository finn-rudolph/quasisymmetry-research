# The QS-MHS system in the chart (p, b, e), b = |B|^2, e = |grad p|^2

Hypotheses: (B, p) a quasisymmetric equilibrium in the one-system form (J = -u - D(p)B,
u = (C(p)B + grad p x B)/B^2), grad p != 0, C != 0 (the J.B = 0 class C = D = 0 is not pursued), and
dp, db, de independent at the point considered. By C6 Lemma 2 (refereed by P1), on compact flux tori
with B.grad|B| != 0 this holds on an open set unless u is Killing up to a flux function.

## Unknowns
Chart q = (q0,q1,q2) = (p, b, e). The solution is described by its embedding X(q) in R^3, X_i = d_i X,
Delta = det(X_p, X_b, X_e) != 0, G_ij = X_i . X_j. Standard facts: grad p = X_b x X_e / Delta,
grad b = X_e x X_p / Delta, grad e = X_p x X_b / Delta. Flatness is automatic.

- u.grad p = u.grad b = 0 (u.grad b = 0 is quasisymmetry), so u = mu d_e, i.e. u = mu X_e, mu = u(e).
- B.grad p = 0, so B = beta d_b + nu d_e, beta = B(b), nu = B(e).
- [u,B] = 0: d_e beta = 0, i.e. **beta = beta(p,b)**, and beta mu_b + nu mu_e - mu nu_e = 0.
- B x u = grad p: beta mu X_b x X_e = X_b x X_e / Delta, so **mu = 1/(beta Delta)**.
- u.B = C(p): mu (beta G_be + nu G_ee) = C, so **nu = beta (C Delta - G_be)/G_ee**.

So mu and nu are algebraic in (X_q, beta, C). Free unknowns: X (3 functions of 3 variables), beta (2 variables),
C, D (1 variable).

## Equations
B^flat = A_i dq^i, A_i = B . X_i. vol = Delta dp^db^de. J = -u - D B = -D beta d_b - (mu + D nu) d_e, and
i_{d_b} vol = -Delta dp^de, i_{d_e} vol = Delta dp^db, so i_J vol = Delta D beta dp^de - (1/beta + Delta D nu) dp^db.
curl B = J is dB^flat = i_J vol:

    (R1)  |B|^2 - b = 0                                  first order in X
    (R2)  |X_b x X_e|^2 - e Delta^2 = 0                  first order   (|grad p|^2 = e)
    (R3pb) d_p A_b - d_b A_p + 1/beta + Delta D nu = 0   second order
    (R3pe) d_p A_e - d_e A_p - Delta D beta = 0          second order
    (R3be) d_b A_e - d_e A_b = 0                         second order  (normal component of curl B)

Facts (each a two-line computation, checked in chart_check.py):
1. div u = Delta^{-1} d_e(Delta mu) = Delta^{-1} d_e(1/beta) = 0 automatically.
2. A_e = B.u/mu = C beta Delta, and by R1 A_b = (b - nu A_e)/beta. Then
   d_b A_e - d_e A_b = (C/(beta mu^2)) (mu nu_e - nu mu_e - beta mu_b): **(R3be) <=> [u,B] = 0 <=> div B = 0**
   (C != 0; div B = -(beta mu_b + nu mu_e - mu nu_e)/(beta mu^2 Delta)).
3. Identity: d(dB^flat - i_J vol) = -(div J) vol = (D div B) vol, so the three R3 components obey one first-order
   identity (d_e R3pb - d_b R3pe + d_p R3be = multiple of R3be).
4. Converse: X with Delta != 0, beta(p,b), C != 0, D solving R1 and R3 gives a QS equilibrium in the one-system
   form: B x u = grad p and u.B = C by construction, so u = (C B + grad p x B)/b; curl B = -u - D B by R3;
   div B = 0 by fact 2; u.grad b = 0 because u = mu d_e. **R2 is not needed for the equilibrium**: it only fixes
   the third coordinate. Without R2 any third coordinate phi with u(phi) != 0 can be used (gauge: one
   function of three variables). This is what allows a check on a symmetric solution: a Solov'ev equilibrium in
   coordinates (p, b, phi) must satisfy R1, R3 (chart_check.py).

## Count, gauge, normalisation
Net equations R1, R2, R3 (3) minus one identity = 4 for 3 unknown functions of 3 variables: excess one,
as in the normal form of C6 (4 equations g_tt = b, g_st = C, g_pt = W, det = 1 for x(p,s,t)).
Without R2: 3 net equations, 3 unknowns, 1 gauge function: excess one again.
Gauge with R2: Euclidean motions of X only (6 constants). Scalings (B,p) -> (lam B, lam^2 p), x -> k x
and p -> p + c fix the base point q0 = (0, 1, 1).
Symmetric solutions (u = k(p) xi, xi Killing) have u(e) = 0: they are absent from the chart; approaching one
within the chart means mu -> 0, |X_e| = sqrt(U)/mu -> infinity (U = |u|^2 = (e + C^2)/b).

## Jet degrees (Taylor degree N in X)
X_q, G, Delta, mu, nu, A: degree N-1 (beta, C, D to degree N-1); R1, R2 kept to degree N-1; R3 to N-2.
All unknowns of top degree (X at N, beta, C, D at N-1) enter the top equations linearly.

## Formal structure (symbol_rank.py, float SVD at random jets; N = Taylor degree of X)
Stage N: new unknowns X at degree N (3 C(N+2,2) minus gauge), beta/C/D at degree N-1; new equations R1, R2 at
degree N-1, R3 at degree N-2. Top-block kernel 3N+7; cokernel 2 C(N-1,2) = the closure identity (degree N-3)
plus one more scalar family: a hidden second-order consequence, the Raychaudhuri equation
rho = tr((grad B)^2) - Laplace(p + b/2) = div(force balance) (holds on every solution with div B = 0).
With rho added as an equation: kernel N+10, cokernel 2 C(N-1,2) + C(N-2,2): one further hidden scalar condition
of third order (not identified).
Caveat (symbol_at_sol.py): at points satisfying the degree-0 equations the symbol rank is lower than at random
jets, because R2 is an algebraic (order-zero) gauge condition for the third coordinate: its symbol
-2 (xi.grad p)(v.grad p) vanishes on the gauge direction v || X_e. "No gauge" holds only at order zero.

## Jet search in the chart (float64; NOTES.md, chain.py, batch_lm.py)
Normalisation C(0) = 0.7, |X_e(0)| = 1 (then mu(0) = sqrt(1 + C0^2) = 1.221: u.grad e != 0 at first order, so
every chart jet is non-symmetric at first order; beta(0) != 0: non-isodynamic). Solutions of the truncated
system (residual <= 3e-13, Jacobian of generic rank = net count, i.e. regular points, so exact solutions of the
truncated polynomial system lie within ~1e-9) were found at N = 5, 6, 7. Random-start LM is unreliable; continuation
in N (and a Newton homotopy for each extension) works up to N = 7; N = 8 was not reached (2 attempts on one branch).
