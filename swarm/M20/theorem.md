# M20: proved statements (vacuum class (b) in intrinsic frames)

Setting (M16, accepted): chi harmonic on an open set of R^3, B = grad chi, u a vector field,

    E:  Delta chi = 0,  div u = 0,  [u, B] = 0,  u . B = 1.

F = |B|^2, G = B . grad F, H = B . grad G, W = det(grad F, grad G, grad chi), U = {G != 0, dF ^ dG != 0}.
[u, B] := (u.grad)B - (B.grad)u. Everything is local and smooth (analytic where the Cauchy-Kovalevskaya theorem is used).
"Symmetric" = u Killing. Evidence: every lemma has a hand proof below; the identities marked (machine) are in addition
exact symbolic identities checked by the scripts named (sympy, arbitrary functions, no sampling).

## Lemma 1 (normal form I: coordinates (psi, chi, t); no G != 0 needed)

Let (chi, u) solve E on a simply connected open set.

(i) There is a function psi, unique up to a constant, with grad psi = u x B. Then B . grad psi = u . grad psi = 0,
u = (B + B x grad psi)/F, and p := |grad psi|^2 = F |u|^2 - 1 >= 0, with p > 0 wherever G != 0.

(ii) Near a point with p > 0 there is a function t with B . grad t = 1, u . grad t = 0, unique up to t -> t + t0(psi).
(psi, chi, t) are coordinates with det(grad psi, grad chi, grad t) = 1 (unit Jacobian), and the coordinate fields are
d_chi = u, d_t = B - F u = grad psi x grad chi, d_psi = grad chi x grad t. In particular B = d_t + F d_chi.

(iii) F = F(psi, t), and with mu := grad psi . grad t / p the inverse metric g^{ij} = grad x^i . grad x^j in the order
(psi, chi, t) is

    [ p      0    mu p                       ]
    [ 0      F    1                          ]      det = 1,
    [ mu p   1    mu^2 p + (1 + p)/(F p)     ]

    g = dchi^2/F + dpsi^2/p + (p/F) (dchi - F dt + F mu dpsi)^2.

(iv) Converse. Let F = F(psi, t) > 0 and p > 0, mu be functions of (psi, chi, t) on a simply connected domain such that
the metric g of (iii) is flat. Then g is the pull-back of the Euclidean metric by a local diffeomorphism Y (unique up to a
rigid motion, orientation chosen so that det DY = 1), and chi o Y^-1, u := Y_* d_chi solve E, with psi, t as in (i), (ii).
u is Killing if and only if d_chi p = d_chi mu = 0.

(v) The residual freedom is t -> t + t0(psi) (then mu -> mu - t0'(psi), F(psi,t) -> F(psi, t - t0)), and constants added
to psi, chi. On this chart G = F_t, and U = {F_t != 0, F_psi F_tt - F_t F_psi t != 0}.

Proof. (i) curl(u x B) = u div B - B div u + (B.grad)u - (u.grad)B = -[u, B] = 0, so u x B is a gradient. grad psi is
orthogonal to u and B. B x grad psi = B x (u x B) = F u - (u.B) B = F u - B. |u x B|^2 = |u|^2 F - (u.B)^2. If p = 0 at a
point then u = B/F there, and u . grad F = 0 (M18: u . grad F = B . grad(u.B - 1) + B . [u,B]) gives G = 0.
(ii) u and B commute and are independent where p > 0, so there are local coordinates y with u = d_y1, B = d_y2; take
t = y2. Two choices differ by a function killed by u and B, i.e. constant on the level sets of psi (grad psi != 0 is
normal to both). (grad psi x grad chi) . grad t = ((u x B) x B) . grad t = (B - F u) . grad t = 1. The coordinate fields
are the dual basis of the gradients: u pairs to (0, 1, 0) with (grad psi, grad chi, grad t), B - F u pairs to (0, 0, 1);
with unit Jacobian d_t = grad psi x grad chi and d_psi = grad chi x grad t.
(iii) u(F) = 0 and d_chi = u. g^{psi chi} = grad psi . B = 0, g^{chi chi} = F, g^{chi t} = B . grad t = 1; the determinant
of (g^{ij}) is the square of the Jacobian, 1, which gives g^{tt}. The inverse is the stated g (machine: `nf_ricci.py`
prints g, g^-1, det g = 1).
(iv) In unit-Jacobian coordinates Delta chi = d_i g^{i chi} = d_chi F + d_t 1 = 0 and div d_chi = 0. grad chi =
g^{chi j} d_j = F d_chi + d_t, so [d_chi, grad chi] = (d_chi F) d_chi = 0, and d_chi . grad chi = dchi(d_chi) = 1.
With the orientation of the chart (volume form dpsi ^ dchi ^ dt), (u x B)^flat = iota_B iota_u vol =
iota_{d_t + F d_chi}(-dpsi ^ dt) = dpsi, so grad psi = u x B, and t satisfies B(t) = 1, u(t) = 0 by construction.
L_{d_chi} g = d_chi g_ij vanishes iff d_chi of p, mu p and g^{tt} vanish, i.e. iff d_chi p = d_chi mu = 0.
(v) Direct. G = B(F) = (d_t + F d_chi) F = F_t; dF ^ dG = (F_psi F_tt - F_t F_psi t) dpsi ^ dt.  QED

Positivity: the matrix in (iii) is positive definite iff p > 0 and F > 0 (leading minors p, pF, 1).
Machine: Ricci tensor of g for arbitrary p, mu, F: `nf_ricci.py` (46 to 90 terms per component); it vanishes on the
translation seed chi = z + (x^2 - y^2)/2 (p = 2 psi cosh 2t, mu = -tanh 2t/(2 psi), F = 1 + 2 psi cosh 2t), and the frame
relations of (i)-(iii) hold there in Cartesian coordinates: `check_seed.py`, `runs/check_seed.txt`.

## Lemma 1' (the frame (F, G, chi) and normal form II on U)

(a) (Orchestrator's derivation, confirmed.) Where W != 0, (F, G, chi) are coordinates, u = d_chi, g^{chi chi} = F,
g^{F chi} = G, g^{G chi} = H; [u, B] = H_chi d_G, so [u,B] = 0 iff H = H(F, G); div u = 0 iff W = W(F, G); then
Delta chi = W [d_F(G/W) + d_G(H/W)]. Symmetric iff g^{FF}, g^{FG}, g^{GG} do not depend on chi.
(b) (Addition.) iota_B iota_u vol = dpsi reads dpsi = (G dG - H dF)/W, i.e. psi_G = G/W, psi_F = -H/W, and the harmonicity
condition d_F(G/W) + d_G(H/W) = 0 is exactly d(dpsi) = 0. So the two-variable data (H, W) with one relation are ONE
free function psi(F, G): W = G/psi_G, H = -G psi_F/psi_G. G != 0 <=> psi_G != 0 <=> (psi, F) are coordinates on the orbit
space of u; W != 0 is the validity of the chart (automatic on {dF ^ dG != 0}, M18 Lemma 3).
(c) Normal form II. On {G != 0}, (psi, F, chi) are coordinates; G = G(psi, F) is a free function of two variables; with
n := grad psi . grad F / p (= F_psi + mu F_t in the chart of Lemma 1) the inverse metric in the order (psi, F, chi) is

    [ p     p n                         0 ]
    [ p n   p n^2 + G^2 (1+p)/(F p)     G ]      det = G^2,
    [ 0     G                           F ]

    g = dpsi^2/p + dchi^2/F + (p/F) (dchi - (F/G)(dF - n dpsi))^2,

u = d_chi, symmetric iff d_chi p = d_chi n = 0. This form has no gauge freedom except the constants in psi, chi.
Proof. (a) u(F) = u(G) = 0, u(chi) = 1. B = g^{chi j} d_j = G d_F + H d_G + F d_chi. The volume element is
dF dG dchi/|W|, which gives div u and div B. (b) iota_u (dF ^ dG ^ dchi) = dF ^ dG, iota_B (dF ^ dG) = G dG - H dF, and
iota_B iota_u vol = (u x B)^flat = dpsi. (c) Substitute dt = (dF - F_psi dpsi)/G in Lemma 1 (iii).  QED
Machine: `nf2_ricci.py` (g^-1 and det g as stated; Ricci 60 to 117 terms per component).

## Lemma 2 (flow form)

Solutions of E with p > 0 correspond, up to rigid motions and the freedom of Lemma 1 (v), to pairs (Y, F): a local
diffeomorphism Y(psi, t, chi) into R^3 and a function F(psi, t) > 0 with

    Y_t x Y_psi = Y_t + F Y_chi,        det(Y_psi, Y_chi, Y_t) = 1.                                   (FL)

Then B = Y_t x Y_psi is the gradient of the function chi, |B|^2 = F, and u = Y_chi. Equivalently: the first-order
evolution Y_chi = (Y_t x Y_psi - Y_t)/F together with the single scalar constraint

    K := |Y_t x Y_psi|^2 - F(psi, t) = 0        for all chi.

So the whole problem is: a parametrised surface Y_0(psi, t) with area density sqrt(F(psi,t)) whose evolution keeps that
area density. Symmetric solutions are Y = exp(chi xi) Y_0 with xi a Euclidean Killing field.
Proof. Given a solution, let Y be the inverse of x -> (psi, t, chi). By Lemma 1 (ii) Y_chi = u, Y_t = B - F u, the
Jacobian is 1, and grad chi = Y_t x Y_psi (dual basis with unit Jacobian). Conversely let (FL) hold and nu := Y_t x Y_psi.
nu is orthogonal to Y_t and Y_psi and nu . Y_chi = det = 1, so nu = grad chi; |nu|^2 = nu . (Y_t + F Y_chi) = F. Y_chi is
a coordinate field of a unit-Jacobian chart, hence divergence-free; grad chi = d_t + F d_chi commutes with d_chi because
F does not depend on chi, and is divergence-free for the same reason; Y_chi . grad chi = 1. Finally, given only the vector
equation, det(Y_psi, Y_chi, Y_t) = Y_chi . nu = (|nu|^2 - Y_t . nu)/F = |nu|^2/F, so det = 1 iff K = 0.  QED
Machine: (FL) on the translation seed, Y = (sqrt(psi) e^t, sqrt(psi) e^-t, chi - psi sinh 2t): `check_seed.py` (C).

## Lemma 3 (level sets of chi: evolution, constraints, and the one equation without chi-derivatives)

In the chart of Lemma 1 let gamma = dpsi^2/p + p F (dt - mu dpsi)^2 be the metric induced on the level sets of chi
(coordinates (psi, t), area form sqrt(F) dpsi dt), N = F^(-1/2) = 1/|grad chi| the lapse, beta = -F^-1 d_t the shift
(u = N n + beta, n = B/|B|), K the second fundamental form (K = grad n restricted), kappa the Gauss curvature of gamma,

    K0 := -(1/2N) L_beta gamma,     k := (1/2N) d_chi gamma,      c := F_t^2/F^3 - F_tt/(2 F^2).

(a) (machine: `check_slice.py`, `runs/check_slice.txt`) For arbitrary p, mu, F(psi,t): K = K0 + k, tr_gamma k = 0,
tr_gamma K = -F_t/(2 F^(3/2)), and the six Ricci equations of g are equivalent to
  - Gauss:    2 kappa = (tr K)^2 - |K|^2         (the component G^{chi chi}; quadratic in the strain (p_chi, mu_chi));
  - Codazzi:  div_gamma k = A,   A := d(tr K) - div_gamma K0   (the mixed components G^chi_psi, G^chi_t; A depends on
              (p, mu, F) on the level set only, and A = 0 for the symmetric ansatz k = 0);
  - tau_1:    2 kappa - N^-1 Lap_gamma N = c     (exactly: modulo the two evolution equations,
              Ric_psi psi = tau1/(2 F^3 p^4), tau1 := 2 F^3 p^3 [2 kappa - N^-1 Lap_gamma N - c]); NO chi-derivative;
  - evolution (Ric_tt = Ric_psi t = 0, solvable for p_chichi, mu_chichi: determinant -2 F^8 p^5): modulo tau_1 they read
              d_chi k = (2 L_beta k)^o + E^o(gamma) + N |k|^2 gamma,    E(gamma) := L_beta K0 + N K0 gamma^-1 K0 - Hess_gamma N,
    (^o = trace-free part with respect to gamma); the trace-free part of d_chi k is LINEAR in k.
(b) Cauchy problem. Let F(psi,t) > 0 and data (p, mu, p_chi, mu_chi) on {chi = 0} be analytic, and let (p, mu) be the
Cauchy-Kovalevskaya solution of the two evolution equations. Then g is flat if and only if Gauss and Codazzi hold on
{chi = 0} and tau_1 = 0 for all chi, i.e. d_chi^j tau_1 = 0 on {chi = 0} for all j >= 0 (the derivatives computed with
the evolution equations): the "tower".
(c) (hand computation) In the flow form the tower is d_chi^j K = 0; d_chi K = F_t/F + 2 sqrt(F) tr K on K = 0 (the mean
curvature of the level sets is prescribed by F), and d_chi^2 K = 0 is tau_1 given Gauss.
Proof. (a) is a set of polynomial identities in the jets of p, mu, F, verified exactly. Geometric origin: for a level-set
foliation of a flat manifold with lapse N and shift beta, d_chi gamma = 2 N K + L_beta gamma and
d_chi K = L_beta K + N K gamma^-1 K - Hess N; here d_chi(det gamma) = 0 makes d_chi gamma trace-free, tr K is prescribed
(harmonicity), so the trace of the K-equation is not an evolution equation but the constraint tau_1 (using Gauss), and
beta(log N) = -N tr K removes the term linear in k with a scalar coefficient.
(b) If the two evolution equations and tau_1 hold everywhere, the three components Ric_tt, Ric_psi t, Ric_psi psi vanish
everywhere. Then R_{chi i} = G^chi_i / F and R_{chi chi} = 2 G^chi_chi / F (i = psi, t), so all Ricci components are linear
in the three functions G^chi_nu, and the contracted Bianchi identity d_chi G^chi_nu = -d_i G^i_nu + (connection terms) is
a linear homogeneous first-order system in Kovalevskaya form for them; they vanish on {chi = 0}, hence everywhere.
Ricci-flat is flat in dimension three. The converse is clear. (c) d_chi K = 2 nu . nu_chi with nu = Y_t x Y_psi, and
nu . (V_t x Y_psi + Y_t x V_psi) = |nu|^2 div_Sigma V for V = Y_chi = N n + beta.  QED

Remark (relation to M18 / M21 / X24). In the witness formulation chi is harmonic by construction and the genuine
conditions are the Taylor coefficients of Delta(u.grad F) (M18), linear in the strain (M21 Lemma A, X24). Here
u.grad F = 0 and [u,B] = 0 hold by construction and the genuine conditions are the Taylor coefficients of
d_chi tau_1 in (psi, chi, t): the chi-derivatives of ONE intrinsic curvature scalar of the level sets,
E(gamma) = 2 kappa - N^-1 Lap_gamma N, along the flow of u. The syzygy div[u,B] = u(div B) - B(div u) trades one
description for the other; the counts agree (Lemma 5).

## Lemma 4 (the first hidden condition in closed form: algebraic and linear in the strain)

Let K1 := 4 F p^2 G^chi_psi, K2 := 4 p^2 G^chi_t (polynomial; (div_gamma k - A)_psi = K1/(4 F^(3/2) p^2),
(div_gamma k - A)_t = K2/(4 F^(1/2) p^2)), a := p_chi, b := mu_chi. For arbitrary p, mu, F(psi,t):

    d_chi tau1 = F p^2 D_psi K1 + F mu p^2 D_t K1 + F^2 mu p^2 D_psi K2 + F (F mu^2 p^2 + 1) D_t K2 + n1 K1 + n2 K2 + L1/(2p),

    L1 = 6 tau1 a + (16/3) F^(15/4) p^4 < d_chi gamma, Hess_gamma F^(-3/4) >_gamma + 8 F^4 p^4 div_gamma(N^3 A),

with explicit multipliers n1, n2 (first order in p, mu, F). Hence on solutions

    (2/3) F^(-1/4) < d_chi gamma, Hess_gamma F^(-3/4) >_gamma + div_gamma( F^(-3/2) A ) = 0,                  (L1)

a relation that is algebraic and linear in the strain d_chi gamma, with a right-hand side depending only on the 3-jet
of (p, mu, F) along the level set. Explicitly L1 = c_a a + c_b b + c_0 with
c_b = -2 F p^4 [2F(F_t p_psi - F_psi p_t) - 4 F p (mu F_tt + F_psi t) + 9 F_t p (mu F_t + F_psi)] (6 terms),
c_a - 6 tau1 first order in (p, mu) (29 terms before reduction), c_0 of 52 terms.
Equivalent tensor form (with h = d_chi gamma, trace-free, and Codazzi): N divdiv_gamma h + div_gamma(h grad N) = 0, i.e.
divdiv_gamma(f k) + (1/3) <k, Hess_gamma f> = 0 with f = F^(-3/4): the first variation of 2 kappa - N^-1 Lap N along h.
Proof. Exact symbolic identities: `strain_sys.py` (construction), `verify_L1.py` (the identity, the normalisation of K1,
K2, the geometric form of every term; `runs/verify_L1.txt`), `check_slice.py` (4).  QED
Consequences. (1) On a level set the strain is constrained by an elliptic first-order system (Codazzi) plus one linear
algebraic relation whose coefficient is the trace-free Hessian of F^(-3/4) on the level set; where that coefficient is
non-zero the strain along a level set is fixed by the background up to one real constant. (2) For symmetric solutions
A = 0 and (L1) is void.
Proof of (1): in a conformal coordinate z of gamma, a trace-free kappa with div kappa = 0 is Re(q dz^2) with q holomorphic,
and <kappa, T> = 0 for a trace-free T != 0 means q = i lambda T_zz with lambda real; the quotient of two such q is a
real-valued meromorphic function, hence constant.

## Lemma 5 (counts; M16's dimensions from the intrinsic formulations)

Weights: a derivative has weight 1; Y has weight -1, so the degree-(w+1) part of Y_0(psi,t) and the degree-w part of
F(psi,t) have weight w; weight w corresponds to M16's level L = w + 1. In the flow form the unknowns of weight w are
3(w+2) + (w+1) = 4w + 7 Taylor coefficients, the gauge t0(psi) accounts for 1, and the equations of weight w are
d_chi^j K at degree w - j, j = 0..w: C(w+2, 2) of them. If all are independent, the dimension of the stage-(w+1) jets
increases by 4w + 6 - C(w+2,2) = 7, 5, 2, -2, -7 for w = 4..8, which equals M16's L + 5 - C(L-2, 2), and up to weight 3
the total is (45 - 3) + 10 - 20 - 4 = 28 = dim Z_4 (rotations included; Y(0) fixed; gauge coefficients c_1..c_4).
The same numbers come out of the slice form of Lemma 3 (unknowns of weight w: 2(w+1) for gamma, w+1 for F, 2w for k;
equations: tau_1, Gauss, Codazzi at degree w-2 and d_chi^j tau_1, j >= 1, at degree w-2-j, the latter C(w-1,2) =
C(L-2,2) in number: M16's "genuine conditions").
Proof. Counting. The independence of the equations at generic jets is M16's (exact for the symbol, float for the jets)
and is not re-proved here.  QED

## Lemma 6 (the solutions with a given field-strength function F; their tangent space is V(B))

Let (Y, F) solve (FL) of Lemma 2, B = Y_t x Y_psi. A vector field v on the image defines a first-order deformation
Y + eps v(Y) of solutions of (FL) WITH THE SAME F(psi, t) if and only if

    div v = 0     and     (sym grad v) B = 0,

i.e. v lies in V(B) (the space of M8, X20, X23). Killing fields give the rigid motions; v = u = Y_chi is the shift
chi -> chi + eps. Hence: (i) the solution is symmetric iff the shift in chi acts on it as a one-parameter group of rigid
motions; (ii) a non-symmetric solution is a non-trivial curve s -> Y(psi, t, chi + s) of solutions of (FL) with one and
the same F, not all congruent; (iii) if, for a given F, the solutions of (FL) are isolated modulo rigid motions, they are
symmetric. So rigidity on U is equivalent to: the function F(psi, t) (equivalently G(psi, F) in normal form II)
determines the solution up to rigid motions and a discrete choice. In jets: the jets of G(psi, F) at a point are
invariant along the orbit of u, and u is Killing iff the jets of (p, n) are functions of them.
Proof. For a 3x3 matrix M and vectors a, b: (Ma) x b + a x (Mb) = (tr M - M^T)(a x b). With dY_a = (Dv) Y_a the
linearisation of Y_t x Y_psi = Y_t + F Y_chi at fixed F is (div v - Dv^T) B = Dv B, i.e. 2 (sym Dv) B = (div v) B, and the
linearisation of det(Y_psi, Y_chi, Y_t) = 1 is div v = 0. The rest is immediate (Lemma 1 (iv) for (i)).  QED
Numerical illustration (float64, `x3_kernels.py`): at X3's certified non-symmetric stage-9 jet the Jacobian of the
flow-form jet equations has full row rank and kernel dim Z_L + L at stages 4, 5, 6 (32, 40, 46); beyond stage 6 float64
does not resolve the ranks in this chart (p = 0.046 there, badly scaled).

## Lemma 7 (first and second variation of E = 2 kappa - N^-1 Lap N; the second tower equation)

(a) (machine: `check_hessian.py`, exact, generic gamma, N, h in isothermal coordinates.) Let gamma be a metric on a
surface, N > 0 a function, h a trace-free symmetric tensor, s := |h|^2/2, and gamma_eps = gamma + eps h + (eps^2/2) s gamma
+ O(eps^3) (a pointwise geodesic of the hyperbolic plane of metrics with the area form of gamma). Then

    d/d eps E(gamma_eps)     = div div h + N^-1 div(h grad N),
    d^2/d eps^2 E(gamma_eps) = s E - N^-1 div(N grad s) - (1/s) h(grad s, div h) + |grad s|^2/(2 s)        at eps = 0.

(b) On a solution, h := d_chi gamma is trace-free and, by Lemma 3 (a), d_chi h = a_c + s gamma with the trace-free
"covariant acceleration" a_c = (2 L_beta h)^o + 2 N E^o(gamma) - 2 beta(log N) h. So the tower reads
  d_chi E = 0:     N div div h + div(h grad N) = 0                                                        (= Lemma 4),
  d_chi^2 E = 0:   s c - N^-1 div(N grad s) - (1/s) h(grad s, div h) + |grad s|^2/(2s) + div div a_c + N^-1 div(a_c grad N) = 0,
the second being a linear elliptic equation of second order for the strain energy density s = |d_chi gamma|^2/2 on
each level set, with coefficients depending on the direction of the strain and a source built from a_c.
(c) For a trace-free symmetric h with sigma^2 = s (machine: the first identity symbolically for generic data,
`check_hessian.py`; the second exactly on explicit polynomial data, `check_weitz.py`, and by algebra from (a) and the first):
  Lap log sigma = 2 kappa + div(h(div h)/sigma^2)                                         (Weitzenboeck),
  d^2/d eps^2 (2 kappa_{gamma_eps}) = -2 kappa s - |grad s - h(div h)|^2/(2s) + |div h|^2/2 - 2 div(h(div h)).
Proof of (b). gamma(chi + eps) = gamma + eps h + (eps^2/2)(a_c + s gamma) + O(eps^3); the s gamma part is the geodesic term of
(a), the a_c part enters through the first variation. a_c: d_chi h = 2N d_chi k and Lemma 3 (a), with
2N (2 L_beta (h/2N))^o = (2 L_beta h)^o - 2 beta(log N) h and 2N . N|k|^2 = s.  QED

Remarks on real positivity (hand-derived from the lemmas above; none of them yields a contradiction, see result.md Sec. 4).
1. Gauss and tau_1 together: |K^o|^2 = -(2/3) N^(1/2) d_t^2(N^(3/2)) - Lap_{N gamma} N >= 0 (N gamma is the unimodular metric;
   d_t the comoving field B - F u). This is the refined Kato inequality for the harmonic function chi.
2. The strain is trace-free for gamma, and the null directions of the orbit-space cometric gamma^-1 + N^2 d_t (x) d_t are the
   characteristics of the symmetric deformations; since tr_gamma(gamma + N^2 (d_t)^flat (x) (d_t)^flat) = 2 + p > 0, a
   non-zero real strain is never conformal for the orbit-space metric (this is the real positivity of M18's quadric).
3. d_chi h = a_c + s gamma: for each (psi, t) the curve chi -> gamma(chi) in the hyperbolic plane of unimodular metrics has
   covariant acceleration a_c. If the orbits of u are closed (period T in chi), integrating over an orbit gives
   int a_c dchi = - int s gamma dchi (negative definite unless h = 0 on the orbit), and
   int [E(gamma) + (1/2) tr E(gamma) gamma] dchi = 0 with E(gamma) the stationarity defect of Lemma 3.
4. Strain energy: (d_chi - 2 beta)|k|^2 = 4 div(beta) |k|^2 + 2 <k, E^o(gamma)>, i.e. |d_chi gamma|^2 is transported along
   u* = 2B/F - u up to a source that vanishes on symmetric backgrounds.
