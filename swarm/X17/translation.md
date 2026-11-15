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

## 6. A smooth ten-parameter exceptional family through the seed

**Proposition 4.** The symmetric translation germs supplied by
Proposition 1 form, near (11), a smooth ten-dimensional family of
normalized witness germs. Their stage-L images are embedded smooth
ten-dimensional manifolds for L>=4. This counts the full Cartesian
jets, before any rotation or scaling quotient. It does not assert
that this family exhausts Exc near (11).

**Proof and explicit parametrization.** First fix the nonzero
translation K and choose a smoothly varying orthonormal frame with
third direction along K; b=1/|K| in that frame. Suppress additive
constants by using w=(H-H0)+i(Psi-Psi0), so the base coordinate is w=0.
Write h=Re w and t=Im w. Normalize Q(0)=1. For five real parameters
A,B,gamma,D,kappa define

    C_k(x)=sum_{n>=0} k^n x^(2n)/(2n)!,
    S_k(x)=sum_{n>=0} k^n x^(2n+1)/(2n+1)!,
    T_k(x)=sum_{n>=0} k^n x^(2n+2)/(2n+2)!,
    P(h)=A C_kappa(h)+B S_kappa(h),
    Q(t)=C_{-kappa}(t)+gamma S_{-kappa}(t),
    alpha=P Q.

These series are analytic also when kappa crosses zero. The unique
holomorphic a having real part alpha and imaginary part D at 0 is

    a(w)=A+iD+(B-i A gamma)S_kappa(w)
                   +(kappa A-i B gamma)T_kappa(w).     (16)

One can check its real part from the addition identities for C,S;
alternatively both real parts are harmonic and have the same Cauchy
data at t=0. Choose an additional complex parameter q0 != 0 and set

    q(w)=q0 exp(integral_0^w a(t)dt).

The ODE dw/dzeta=q(w), w(0)=0 has a unique analytic solution. Its real
part is the desired harmonic profile, with its constant suppressed.
This gives seven real profile parameters. The original seed is

    (A,B,gamma,D,kappa,q0)=(1,1,0,1,0,1).

Near it A != 0, and the seven parameters are recovered analytically
from the degree-four profile jet:

    q0=w'(0),
    A=Re a(0),   D=Im a(0),
    B=Re a'(0),  gamma=-Im a'(0)/A,
    kappa=Re a''(0)/A.

Here a=q_w/q is computed from the profile by changing from zeta to
w; computing a'' needs only its degree-four jet. This proves that
the profile family is embedded and seven-dimensional. At the base,

    G=2|q0|^4 A,
    W=4b|q0|^8(A^2 gamma+D B),                         (17)

so U holds on an open parameter neighborhood of the seed.

Allowing arbitrary nonzero translation K adds three parameters.
X15's witness-uniqueness lemma on U, or simply the retained u=K jet,
recovers them. A smooth transverse orthonormal frame can be selected
locally as K varies, and its in-plane choices merely reparametrize
q0 and the profiles. Thus the total dimension is 3+7=10. QED.

For rational A,B,gamma,D,kappa and q0 in Q(i), all Cartesian Taylor
coefficients are rational. A convenient coefficient recurrence for
a(w)=sum a_n w^n follows from a'''=kappa a':

    a0=A+iD,  a1=B-i A gamma,
    a2=(kappa A-i B gamma)/2,
    a_{n+2}=kappa a_n/((n+2)(n+1)), n>=1.               (18)

Combine this with dw/dzeta=q and dq/dzeta=a(w)q^2.
No assertion about rotational or screw generators is implied by this
translation-family count. Nor may arbitrary highest-level N_L tails
be added to obtain an exceptional family: such finite tails can change
the next compatibility conditions and the extra kernel.

## 7. A second exact rational profile

The exceptional family is not confined to alpha depending on H. Take
absolute w0=1+i, q0=1 and

    dw/dzeta=q,  dq/dzeta=-i w q^2,
    q=exp(-i(w^2-w0^2)/2),
    chi=z+Re w,  K=partial_z.

Then a=-i w, alpha=Psi and beta=-H. An explicit non-Killing mode is

    v_z=-1/Psi,
    v_x+i v_y=1/(Psi q)+zeta,
    h=B.v=Re(q zeta),   f=-z h.                        (19)

Indeed R=-1/Psi has R'=Psi^{-2}, and in formula (7) choose C=zeta(w).
Then q C'=1 and -R alpha=1, verifying both (6) and (8). Corollary 2
proves all linearized equations. At the base G=2,W=4 and the mixed
strain grad Psi/(2Psi^2) is nonzero. These are again rational Cartesian
jets because the displayed polynomial ODE has Q(i) initial data.
No nonlinear assertion is made for this second profile.

## 8. Invariant witness variations at other Killing generators

**Lemma 5.** Let K be any nonvanishing Euclidean Killing field with
K chi=1 and Delta chi=0. Every real analytic v in V(grad chi) with
[K,v]=0 is the witness variation of a local analytic solution of the
full linearized system.

**Proof.** Put h=B.v. The contraction identity makes h harmonic;
Killing invariance of B,v and of the metric makes K h=0. Choose local
analytic coordinates (y1,y2,t) with K=partial_t. Then Delta t and
grad t.grad h are K-invariant, since [K,Delta]=0 and Lie_K g=0.
Set f=-t h+g(y1,y2). The equation Delta f=0 reduces to

    Delta g=2 grad t.grad h+h Delta t.

On invariant functions this is a local analytic elliptic equation in
the two quotient variables, with analytic invariant right side. Choose
any analytic Cauchy data on a noncharacteristic curve; the analytic
Cauchy-Kowalevski construction gives a local analytic g. Now Kf=-h,
so X15 LM1 gives the full linearized system. QED.

This is a generalized zero-mode statement, not a claim that such v
exists for every rotation or screw. For the translation example (12),
partial_z v=0 while partial_z f=-Psi/2 is a symmetric potential
variation; thus the non-Killing infinitesimal direction is missed by
an analysis restricted to ordinary zero eigenmodes.
