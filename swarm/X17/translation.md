# Exceptional translation backgrounds: an exact infinite-order linear mode

Evidence: **LEMMA, local analytic hand proofs**. These results exhibit
non-Killing solutions of the full linearized witness equations. They do
not construct a nonlinear family or a nonsymmetric vacuum field.

## 1. Translation-invariant strains, classified

Let

    chi = b z + H(x,y),  K = b^{-1} partial_z,  b != 0,
    Delta_2 H = 0,       B = (H_x,H_y,b).

Assume U: G=B(F) != 0 and dF wedge dG != 0, with F=|B|^2.
Choose a local harmonic conjugate Psi and write

    zeta=x+i y,   w=H+i Psi,   q=dw/dzeta=H_x-i H_y,
    a=d_w log q=alpha+i beta,   s=|q|^2.

U implies q != 0, so w is a legitimate complex coordinate. A subscript
H or Psi below refers to these coordinates, not x,y. Direct differentiation
gives

    F=s+b^2,  G=2s^2 alpha,
    W=det(grad F,grad G,B)
      =4 b s^4 (alpha alpha_Psi+beta alpha_H).            (1)

In particular U implies alpha != 0. For completeness, s_H=2s alpha and
s_Psi=-2s beta. Thus the (H,Psi) Jacobian of (F,G) is
4s^3(alpha alpha_Psi+beta alpha_H). Multiplying by
det d(H,Psi)/d(x,y)=s and by b proves (1).

**Proposition 1.** On a sufficiently small connected U neighborhood,
there is a z-independent, non-Killing vector field v satisfying

    div v=0,   (sym grad v)B=0                          (2)

if and only if alpha is multiplicatively separated:

    alpha(H,Psi)=P(H)Q(Psi),                            (3)

where P,Q are nonzero real analytic functions. Harmonicity of alpha
then forces, and is equivalent to,

    P''=kappa P,   Q''=-kappa Q                         (4)

for one real constant kappa. All such v have v^z=R(Psi), with

    R'=c Q^{-2},                                       (5)

where c is real; the non-Killing fields have c != 0. The freedom in v
with fixed R consists of a planar Killing field.

**Proof.** Put v=(p,t,r), independent of z. Since trace S_v=0, its
planar strain is trace free, while S_zz=0 and
S_z,plane=grad_2 r/2. The z component of S_v B=0 says

    grad_2 H . grad_2 r=0.

In coordinates (H,Psi) this is s r_H=0, hence r=R(Psi).
The planar equations in (2) now say

    S_2 grad H=-(b/2)R' grad Psi.

Represent the planar velocity by V=p+i t. For a divergence-free
planar field, its trace-free strain is represented by
partial_bar(zeta) V=S_xx+i S_xy. Since
grad H=(Re q,-Im q), grad Psi=(Im q,Re q), the last equation is

    partial_bar(zeta) V = -(i b/2)R' bar(q)/q.           (6)

Changing to w and integrating with respect to bar(w) gives exactly

    V=-b R(Psi)/q(w)+C(w),                             (7)

where C is holomorphic. Its divergence vanishes precisely when

    Re(q C')=-b R alpha.                               (8)

Here the prime on C denotes d/dw: indeed
partial_zeta V=i b R'/2+b R a+q C'. The first term is purely imaginary.
A holomorphic q C' with prescribed real part exists locally if and
only if R alpha is harmonic. Since alpha is harmonic, this condition is

    alpha R''+2 alpha_Psi R'=0.                        (9)

This establishes both necessity and sufficiency, including construction
of C by taking a harmonic conjugate in (8) and integrating C'=A/q.

If R' vanishes at a point, equation (9), at any fixed H, is an ordinary
linear homogeneous equation for R'; since alpha is nonzero, uniqueness
forces R' identically zero locally. Then (6) and divergence give S_2=0,
and the entire v is Killing. Otherwise R' is nowhere zero. Equation (9)
gives alpha_Psi/alpha=-(1/2)R''/R', a function only of Psi, proving (3)
and (5). Since alpha is harmonic, division of
P''Q+PQ''=0 by the nonzero PQ gives the constant separation equations
(4). Conversely, (3)-(5) imply (9), and the construction proves
existence. For c != 0, the mixed strain grad_2 R/2 is nonzero, so v
is not Killing. Two solutions with identical R differ by a
divergence-free holomorphic planar field, hence a planar Killing field.
QED.

The constant part of R is included above; it gives a vertical translation
together with an optional planar Killing field. Proposition 1 classifies
only the z-independent sector of V(B), not every possible local v.

## 2. Such fields give genuine linearized witness solutions

**Corollary 2.** Every v in Proposition 1 yields a linearized solution
(f,v) of the complete normalized witness equations, with

    h=B.v,   f=-b z h.                                 (10)

In particular a non-Killing v gives a non-Killing infinitesimal
deformation at every Taylor order.

**Proof.** The identity

    Delta(B.v)=2 div(S_v B)-B.grad(div v)

holds because B is curl free and harmonic. Thus h is harmonic; it is
also independent of z. Equation (10) is harmonic and satisfies
Kf=-h. Together with (2), these are exactly the full linearized system
from X15 Lemma LM1. No Fourier completeness or formal-mode argument is
needed. QED.

## 3. An explicit rational-jet exceptional background

Choose w0=1+i and define w(zeta) locally at zeta=0 by

    zeta = integral_{w0}^w exp(-(t^2-w0^2)/2) dt.

The analytic inverse theorem applies because the integrand at w0 is 1.
Then

    q=dw/dzeta=exp((w^2-w0^2)/2),
    a=d_w log q=w,   alpha=H,   beta=Psi.               (11)

Set b=1 and

    chi=z+H,   K=partial_z,
    v_x+i v_y=-i bar(w)/(2q),   v_z=Psi,
    f=-z Psi/2.                                        (12)

The constant of chi may be omitted. These are exact real analytic germs.
Their identities can be checked without any integration:

    partial_bar(zeta)(v_x+i v_y)=-i bar(q)/(2q),
    partial_zeta(v_x+i v_y)=i |w|^2/2,
    B.v=Re(q(v_x+i v_y))+Psi=Psi/2.                    (13)

The second identity gives div v=0. The first represents the planar
strain S_2 and implies S_2 grad H=-grad Psi/2. Since
S_z,plane=grad Psi/2, S_zz=0 and grad H.grad Psi=0, all three
components of S_v B vanish. Finally f is harmonic and Kf=-B.v.

At zeta=z=0 the exact data are

    w0=1+i,  q0=1,  B0=(1,0,1),
    v0=(-1/2,-1/2,1),
    S_v(0) = [[0,-1/2,0],[-1/2,0,1/2],[0,1/2,0]],
    G(0)=2,  W(0)=4.                                  (14)

Thus the seed is on U, while the infinitesimal strain is already
nonzero at the base point. This is not a highest-degree tail.

**Corollary 3 (Exc is nonempty).** At the symmetric analytic seed (11),
X15's rank criterion (R_L) fails for every L>=6.

**Proof.** Truncate the exact linearized solution (12) to any stage L.
It belongs to ker J_L. X15's exact embedded family N_L has tangent
dimension 3L+14, and every tangent vector to it has zero base strain
because L-2>=4. The tangent vector (12) has the nonzero base strain
(14), so it lies outside T N_L. Hence

    dim ker J_L >= 3L+15,
    rank J_L <= n_L-(3L+15) < n_L-(3L+14).

This uses exact analytic identities, not modular rank inference. QED.

Every U background admitted by Proposition 1 has the same all-order
failure, by Corollary 2. This identifies a nonempty explicitly described
subset of Exc; it does not classify all of Exc.

## 4. Rational Taylor recurrence

Write w=sum w_n zeta^n and q=sum q_n zeta^n. The exact ODEs are

    w'=q,   q'=w q^2,   w0=1+i,   q0=1.

Consequently

    w_{n+1}=q_n/(n+1),
    q_{n+1}=(1/(n+1)) sum_{i+j+k=n} w_i q_j q_k.        (15)

All coefficients lie in Q(i). Thus chi, f and v have rational Cartesian
Taylor coefficients: complex conjugation, division by the unit q and
substitution zeta=x+i y preserve that property. The seed and mode are
suitable for exact Q or modular stage-L Jacobian checks.

The first derivatives are q'_0=1+i and q''_0=1+4i, consistent with
(14) and with the real Hessian

    Hess chi(0)=[[1,-1,0],[-1,-1,0],[0,0,0]].

## 5. Nonlinear question remains open here

An all-order linearized solution proves rank loss but does not supply
a nonlinear branch. The quadratic and later deformation equations can
obstruct this direction. In particular, although
chi_t=H+z(1-t Psi/2) is harmonic for every t, no assertion is made that
it admits an exact normalized witness for t != 0. The parent lane is
testing nonlinear compatibility; this note establishes only the exact
linear results above.
