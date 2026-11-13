# Closed field lines with B.grad B != 0: what the Boozer definition gives (C3, pivot)

Setting: (curl B) x B = grad p, div B = 0, grad p != 0, nested tori. J = curl B, b = |B|.
Forms (as in swarm/C1/zero_axis_rigidity.md sec. 0): (W) weak / triple product; (B) Boozer = two-term form
with C = C(p); (S) one-system form, C = C(p) and D = D(p).

## 1. Local characterisation (hand)

Let C(p) be given and put D := -(J.B + C(p))/b^2, u := -J - D B. Then always
    B x u = grad p,   u.B = C,   u = (C B + grad p x B)/b^2,
    div u = -B.grad D = (2/b^3) [ (B x grad p).grad b - C B.grad b ],
    u.grad b = [C B.grad b - (B x grad p).grad b]/b^2 .
(div(B x grad p / b^2) = -2 (B x grad p).grad b / b^3 because grad p . J = 0.) Hence

    (B)  <=>  two-term form  <=>  B.grad D = 0  <=>  div u = 0  <=>  u.grad b = 0,
    (S)  <=>  (B) and (B x grad p).grad D = 0.

On a surface with dense field lines B.grad D = 0 gives D = D(p), so (B) = (S). If all lines are closed, D may
depend on the line. Locally (no global information) (S) is a strictly stronger system than (B): one more scalar
equation of second order in B. All earlier rigidity statements (report Sec. 5, P1 Theorem A, C5 dp_enum, C6
normal form with W_s = 0) are for (S).
Also in (B): [u, B] = 0, L_u B^flat = (C' - D) dp (now D not a flux function), [u, J] = -(u.grad D) B.

## 2. Adapted coordinates (hand, extends C6's normal form)

(psi = p, s, t) with u = d_s, B = d_t, unit Jacobian:
    g_tt = b^2(psi,t) =: beta,  g_st = C(psi),  g_psi,t = W,  W_t = beta_psi + 1,  W_s = C' - D(psi, s).
So W = W0(psi,t) + C' s - Dint(psi,s): the only new freedom is one function of (psi, s) (D on the lines).
u-orbits closed with period S_u(psi): periodicity of x in s gives  mean_s D = (C S_u)'/S_u.
Symmetric (u = k(psi) Killing) <=> metric independent of s => D_s = 0.
In Boozer language: B_psi may contain a homogeneous solution K_h(psi, theta - iota phi) of the magnetic
differential equation, which exists only on closed lines; D = Dbar(psi) - d K_h/d alpha. Near a regular axis K_h
contributes finitely many constants per order in r (harmonics e^{i m alpha}, m iota in Z), while the resonance
adds as many solvability conditions: no net gain in the Garren-Boozer count.

## 3. Evidence that (B) is as rigid as (S) (numerical, float64 jets; scripts in this directory)

`two_term_rigidity.py`: first-order deformations of axisymmetric seeds in the system
TT = {div B = 0, J x B = grad psi, (B x grad psi).grad b^2 = C(psi) B.grad b^2} (no D), jets to degree N,
compared with deformations that keep a Killing field:

    seed                     N    d_TT(K), K = 2..8        d_sym
    generic Solov'ev         8    21 29 33 37 41            16 20 24 28 32      (under-prolonged)
    generic Solov'ev        10    16 20 24 28 32 36 40      = d_TT  (4K+8)
    Landreman iota = 2      10    16 20 24 28 32 36 40      = d_TT  (4K+8)      (closed-line seed)

Singular-value gaps 1e-3..1e-2 against 1e-12..1e-8. So every formal first-order deformation satisfying the
Boozer/two-term form is a symmetric one, without assuming D = D(p). Weakest form (W) (`weak_rigidity.py`,
N = 10): excess 6..9 with unclean gaps, inconclusive (needs N >= 12).

`dp_closed.py`: C5's doubly periodic finite-Fourier search redone with closed lines (B = omega(r) x_c) and
W = x_r.bh allowed to depend on the line: results in section P4 of NOTES.md.

## 4. Not done

Nonlinear local rigidity for TT (P1's self-linearisation argument needs s-independent coefficients; with
W_s = omega(psi,s) the s-derivative of a solution solves the linearisation with delta omega = omega_s != 0, and the
kernel at a symmetric seed contains the s-independent delta omega(psi)); exact-arithmetic ranks; a global
argument that D is a flux function.
