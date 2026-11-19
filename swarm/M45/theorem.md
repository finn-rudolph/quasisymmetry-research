Last updated 2026-11-19 01:40 by M45 (Claude Fable 5.2)

# M45: the linearised one-torus system at an axisymmetric torus (proved statements)

Evidence: Lemmas 1-4 have complete proofs here; the algebra of Lemma 2 is an exact symbolic computation
(`calc.py general`, `calc.py check`, `calc.py check2`, `regular.py checksym`). Not refereed. Everything numerical is
in `result.md`, not here. Nothing here is a statement about non-symmetric backgrounds.

## 0. Setting

M28's normal form (`swarm/M28/theorem.md` Sec. 0): coordinates (psi, theta, t), X_theta = u, X_t = B,

    (E1) X_t.X_t = b(psi,t)   (E2) X_t.X_theta = c(psi)   (E3) X_t.X_psi = W(psi,t)   (E4) det(X_psi, X_theta, X_t) = 1,

W_t = b_psi + p'(psi). M28's one-torus system (NOTES G7): on one torus T the unknown is X(theta, t); (E3), (E4) give
X_psi = N/|N|^2 + alpha U + beta V (U = X_theta, V = X_t, N = U x V), alpha c + beta b = W; d_psi(E1) is the algebraic
relation (C1) beta P_t = P_psi - X_tt.N/|N|^2; d_psi(E2) is the scalar equation (C2).
So the first-order neighbourhood of T is described by {(E1), (E2), (E3), (E4), d_psi(E1), d_psi(E2)} on T, six equations
for the six functions (X, X_psi)|_T; with beta kept as an unknown this is {(E1), (E2), (C1), (C2)} for (X, beta).

Axisymmetric background: psi(R, z) with grad psi != 0 on the closed curve Gamma = {psi = s} in the half-plane R > 0,
F = R B_phi a function of psi, B = (psi_z/R, F/R, -psi_R/R) in (e_R, e_phi, e_z), K = R e_phi (B x K = grad psi), u = K
(so M28's flux label is -psi + const; the orientation plays no role below), T = Gamma rotated. On functions of (R, z): T := B_pol.grad = (psi_z d_R - psi_R d_z)/R (derivative along the field
line, written ' below) and G := grad psi . grad. A toroidal mode is v = e^{i k phi}(v_R, v_phi, v_z)(R, z); put
f := v|_Gamma and g := (G v)|_Gamma (componentwise; six functions on the circle Gamma, periodic).

## 1. Lemma 1 (what the linearised system is)

Let X^eps = X + eps v(X) + O(eps^2), v a vector field near T. Then, with S_v = sym Dv and E_a the frame (X_psi, u, B),

    d/d eps (E_a.E_b) = 2 S_v(E_a, E_b),      d/d eps det E = det E * div v.

At an axisymmetric background, for a Fourier mode k != 0 in theta, the linearisation of the one-torus system of
Sec. 0 is

    (S1)   Y := S_v B = 0 on T,   div v = 0 on T,   G(Y.B) = 0 on T,   G(Y.K) = 0 on T.

Proof. d_a X^eps = E_a + eps (Dv) E_a, hence the first formula; the second is the derivative of a determinant. The
right-hand sides b, c, W, 1 of (E1)-(E4) and the relation W_t = b_psi + p' do not depend on theta, so their variations
have no component in a mode k != 0. So the mode-k part of the linearised (E1)-(E4) on T is S_v(B, B) = S_v(u, B) =
S_v(X_psi, B) = 0, div v = 0, i.e. Y = 0 and div v = 0 on T ((X_psi, u, B) is a frame). The linearised d_psi(E1),
d_psi(E2) are the derivatives of Y.B and Y.u along X_psi; as Y.B and Y.u vanish on T, their derivative along X_psi
equals (1/|grad psi|^2) G of them up to a tangential derivative, which vanishes.  QED

Remarks. (i) On a region the linearised system is V(B) = {S_v B = 0, div v = 0} (M20 Lemma 6); (S1) is its
restriction to the first-order neighbourhood of one torus: it contains d_n Y only through its tangential part and not
d_n div v. (ii) For k != 0 there is no gauge freedom: relabelling (theta, t) changes b or c. (iii) Killing fields
solve (S1) (S_v = 0); they have modes k = 0 (e_z, K) and k = +-1 (e_x +- i e_y, (e_x +- i e_y) x x); none for |k| >= 2.

## 2. Lemma 2 (regular form: a linear ODE system of dimension 5)

For every axisymmetric background as in Sec. 0 (psi and F arbitrary; the equilibrium equation is not used) the six
equations of (S1), E1 = Y.B, E2 = Y.K, E3 = Y.grad psi, E4 = div v, E5 = G(E1), E6 = G(E2), restricted to Gamma, are

    E1:  B . f'                         + l1(f)          = 0
    E2:  (R/2) f_phi'                   + l2(f)          = 0
    E3:  (1/2) grad psi . f' + (1/2) B . g + l3(f)       = 0
    E4:  m(f') + grad psi . g / |grad psi|^2 + l4(f)     = 0
    E5:  B . g'                         + l5(f, f', g)   = 0
    E6:  (R/2) g_phi'                   + l6(f, f', g)   = 0

with l_i, m linear, their coefficients polynomial in k and rational in R and the jets of psi, F with denominators
powers of R and |grad psi|^2 (grad psi . f' means psi_R f_R' + psi_z f_z'). No second derivative f'' and no G^2 v
occurs. The matrix of the f'-coefficients of (E1, E2, E3) has determinant |grad psi|^2 / 4, and the matrix of the
g-coefficients of (E3, E4) completed by e_phi has determinant -1/(2R). Consequently, with

    pi := (1/2) grad psi . f',     gamma := g_phi,     w := (f_R, f_phi, f_z, pi, gamma),

(S1) in the mode k is equivalent to a linear system  w' = A_k(t) w  with A_k smooth (analytic) on all of Gamma:
(E1), (E2) and the definition of pi give f'; (E3), (E4) and gamma give g; E5 - 2 (E3)' gives pi'; E6 gives gamma'.

Proof. The displayed structure and the two determinants are symbolic identities for generic psi(R, z), F(psi):
`calc.py general` (operator calculus with d_R = a T + b G, d_z = c T + d G, [G, T] = wT T + wG G; cross-checked for
Solov'ev against the jet form, `calc.py check`, and against direct differentiation of a test field, `calc.py check2`).
Equivalence. (=>) Let (f, g) solve E1..E6 and define pi, gamma. The 3 x 3 system (E1, E2, definition of pi) has
determinant |grad psi|^2/4 != 0, so f' = F(f, pi); the system (E3, E4, g_phi = gamma) has determinant -1/(2R) != 0, so
g = g(f, f', gamma). E3 holds identically along Gamma; its derivative is pi' + (1/2) B.g' + (1/2) B'.g + (l3 f)' = 0;
eliminating B.g' with E5 gives pi' as a linear function of (f, f', g), hence of w. E6 gives gamma' = g_phi'.
(<=) Let w solve the system and define g by (E3, E4, g_phi = gamma). Then E1..E4 hold by construction, E6 is the
equation for gamma', and E5 follows from the equation for pi' and the derivative of E3.  QED

Corollaries.
- (No singular points.) M28's reduced equations (C1)/(C2) divide by P_t = (|B|^2)_t/2; the zeros of P_t are not
  singular points of the system: they appear only when beta (here: the component gamma of g) is eliminated. The
  one-torus system should be posed for (X, beta) with (C1) as an equation.
- (Kernel = Floquet condition.) The solutions of (S1) in the mode k on T form the space ker(M_k - 1), where M_k is
  the monodromy matrix of w' = A_k w over one poloidal circuit; its dimension is at most 5.
- (Second order.) The second-order neighbourhood adds the unknown h = (G^2 v)|_Gamma (three functions) and the four
  equations G(E3), G(E4), G^2(E1), G^2(E2): ten equations for nine functions. G(E3), G(E4) are algebraic in h,
  G^2(E2) contains only h_phi', G^2(E1) only B.h' (`calc.py check2` lists the symbols). Every solution restricts to a
  solution of (S1).

## 3. Lemma 3 (real structure for up-down symmetric tori)

Assume psi(R, -z) = psi(R, z). Let M_k be the monodromy of Lemma 2 with base point on z = 0. Then there is a constant
diagonal matrix Sigma with entries +-1 such that conj(M_k) = Sigma M_k^-1 Sigma. Hence |det M_k| = 1; the spectrum of
M_k is invariant under lambda -> 1/conj(lambda); at least one Floquet multiplier has modulus 1; and with
det M_k = e^{i alpha}

    det(M_k - 1) = i e^{i alpha/2} rho,     rho real.

Proof. P := rotation by pi about the x-axis, (R, phi, z) -> (R, -phi, -z), is an isometry with P_* B = -B (B_R is odd
in z, B_phi and B_z are even) that maps T and its neighbourhoods to themselves. (S1) is invariant under isometries and
under B -> -B, and it is real. P_* maps the mode k to the mode -k, and so does complex conjugation; so
J v := conj(P_* v) = e^{i k phi} conj((v_R, -v_phi, -v_z)(R, -z)) is an antilinear involution of the solutions of
(S1) in the mode k. In the parameter tau of Gamma with tau -> -tau for z -> -z it reads (J w)(tau) = Sigma conj(w(-tau)).
For the fundamental matrix Phi (Phi(0) = 1) this gives Sigma conj(Phi(-tau)) = Phi(tau) Sigma; at tau = one period,
Phi(-period) = M^-1: Sigma conj(M^-1) = M Sigma. Then conj(det(M - 1)) = det(Sigma M^-1 Sigma - 1) = det(M^-1) det(1 - M)
= -det(M - 1)/det M (dimension 5), which is the last claim.  QED

So on such tori a non-zero kernel is a codimension-ONE event in the torus label s (a zero of the real function
rho_k(s)), and a sign change of rho_k proves a kernel by the intermediate value theorem (rho_k is continuous in s).

## 4. Lemma 4 (the second-order obstruction)

Let (f, g) be a solution of (S1) in the mode k on T and suppose the linear system {G(E3), G(E4), G^2(E2)} for h
(algebraic in two components, a first-order periodic ODE in h_phi) is uniquely solvable. Then (f, g) extends to a
solution of the linearised second-order one-torus system iff r := G^2(E1)[f, g, h] vanishes identically on Gamma.
If (f, g) = 0 the extension is h = 0. So, on a torus where that system is uniquely solvable, the second-order system
has only the zero solution in the mode k iff r != 0 for every non-zero solution of (S1).

Proof. The ten equations are those of (S1) and the four of Lemma 2, last corollary.  QED
