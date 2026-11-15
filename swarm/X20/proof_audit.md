# Independent audit: pressure exceptional tail families and modular division ranks

Evidence: hand verification, independent of a numerical rank estimate.
No Python computation was run for this audit. The geometric inputs are
`translation_family_tail.md`, `rotational_tail_family.md`, and
`pressure_exception.md` Section 9. Their finite-jet dimensions are not
inferred from sampled Jacobians.

## 1. Direct rederivation of the restricted transfer

Fix X18's real normal form

    B0=e_z, grad p0=e_x, C0=c, u0=(0,-1,c),
    B=e_z+Ax+..., U=Du(0), D0=d.

Every valid second jet, whether symmetric or not, obeys

    tr A=0, A23=A32=c A33,
    A31=A13-1, A21-A12=-(c+d).

The identity `U23=A11+(1+c^2)A33` needs no Killing assumption. Indeed
differentiating the algebraic formula for u2 at the base gives
`U23=c A23-p_xz+A33`, while the degree-one equation `B.grad p=0`
gives `p_xz=-A11`. This proves that identity for arbitrary valid data.

Put n=L-1, and take the restricted top-kernel increment

    b=grad h-delta x^(n-1)e_y/(n-1),
    q=-z h_x+eta(x,y),
    h harmonic homogeneous of degree n in (x,y),
    eta homogeneous of degree n in (x,y),
    gamma,delta arbitrary.

Then b3=0, Delta q=Delta_2 eta is independent of z, and
`Delta b2=-delta(n-2)x^(n-3)`. The increment v in u at the relevant
degree is

    v=(c b1+q_y,c b2-q_x,b2+gamma x^(n-1)).

Using `grad F0=2(A31,c A33,A33)` gives directly

    Delta(v.grad F0)
      =2(A31 partial_y-c A33 partial_x)Delta q
       +2A33(n-2)[(n-1)gamma-(1+c^2)delta]x^(n-3).   (1)

In the other part of the QS increment, the b3 term is identically
zero before differentiation, so no unexamined U term remains. Direct
product differentiation gives

    Delta[2(u0.grad)((Ax).b)]
      =4(u0.grad)(A:Hess h)
        -2delta(n-2)(-A22+c A23)x^(n-3).             (2)

The vertical component of curl of the E1 increment is

    e_z.curl e=-Delta q
      +delta[(n-2)x^(n-3)(Ax)_2-2(c+d)x^(n-2)].     (3)

In `Delta r+2(u0.grad)(e_z.curl e)`, the delta terms of (2) and
the derivative of (3) cancel exactly, using
`(u0.grad)(Ax)_2=-A22+c A23`. Combining the remaining q terms of
(1) and (3), with `partial_z Delta q=0` and A31+1=A13, gives

    T = (-2c A33 partial_x+2A13 partial_y)Delta q
      +4(u0.grad)(A:Hess h)
      +2A33(n-2)[(n-1)gamma-(1+c^2)delta]x^(n-3).    (4)

This is the asserted restricted transfer formula for arbitrary valid
second jets. Every term is independent of z. The derivation has neither
used `S_u=0` nor the flux-scaled-Killing form of U. In particular the
claim that only the b3-dependent term could hide that hypothesis is
confirmed directly, rather than assumed from the old symmetric proof.

The restricted kernel space has dimension n+5. Its stream part maps
onto all homogeneous degree n-3 polynomials in (x,y), since the
coefficient `-2c A33=-c G0` is nonzero. Thus its transfer rank is n-2
and its kernel dimension is seven. This confirms the geometric input
used by both tail-family constructions.

## 2. First-level inverse for the rotational six-parameter family

The family parameters are center (three), oriented axis direction (two),
and nonzero field amplitude I (one). Near the indicated base choose
I>0 and the z<0 square-root branch. Its field and pressure witness obey

    F=2I^2/R^2+3I^2/t^2,
    C=B0.u0=6I^2/t^3,
    U=|u0|^2=36I^2 R^2/t^6.

Hence `A=C^2/U=I^2/R^2` and `H=(F-2A)/3=I^2/t^2`. These are
positive near the base. The proposed inverse

    t=6H/C, I=t sqrt(H), R=I/sqrt(A),
    z=-sqrt(t^2+2R^2)/2

therefore recovers the geometric scalars exactly. With
`e_phi=u0/sqrt(U)` and `Bp=B0-(C/sqrt(U))e_phi`, put
`b_R=2Iz/(Rt), b_z=I/t`. The formula

    n=(b_z Bp-b_R(e_phi cross Bp))/(b_R^2+b_z^2)

recovers the axial unit vector: if `Bp=b_R e_R+b_z n`, then
`e_phi cross Bp=b_z e_R-b_R n`. Conversely the displayed formula,+together with the computed norm of Bp, establishes those relations
and |n|=1. Finally `e_R=e_phi cross n` and
`center=x0-R e_R-z n` recover the remaining parameters. All divisions
are by units and all square roots have fixed local analytic branches.

Thus Section 9's inverse is valid, and the six-parameter family maps
locally diffeomorphically to the six unconstrained entries (B0,u0).
Its level-one map is consequently a submersion. Subtracting a family
tangent can set the entire level-one component of an exceptional
linearized mode to zero without changing its normalized base strain.

## 3. Persistence and dimensions

Once e1=0, changing a symmetric seed by a penultimate increment h and
top increment k affects `J_L e` only at level L, through the pairing
of h with e2. In M19's weight convention this pair has weights L-2
and1, totaling L-1; interactions involving a level-L tail and e2,
or any two high tails, lie above the retained rows. The symbol depends
only on level-one data, which do not vary in e.

The genuine obstruction is therefore exactly `(delta T[e2])h`.
By (4) it lies in the fixed z-independent transfer image even when
e2 is a nonsymmetric valid variation. Stream surjectivity cancels it
by a level-(L-1) symbol correction. The automatic divergence syzygies
and M19's complete compatibility then supply the level-L correction.
The corrections have no omitted retained interactions with the tails,
and cannot change the base normalized strain.

Analytic right inverses and the uniformly chosen analytic CK lift make
the constructed transverse kernel vector analytic in the base and tail
parameters. Successive projections recover those parameters, so the
families are embedded. The verified dimensions are

    rotation:    6+7+(L+7)=L+20,
    translation: (L+8)+7+(L+7)=2L+22.

The translation current-profile immersion uses I through degree m,
not only m-1: pressure p_m recovers its final coefficient with nonzero
factor `-s_1^m/ell`. The X17 harmonic parameters are recovered from
the perpendicular magnetic field, and the translation K from X18's
normalized magnetic Killing field divided by C0. This confirms the
claimed m+10 base dimension rather than merely a parameter count.

No addition of the two omitted nonplanar harmonic symbol directions is
justified by this audit. Seven persistent penultimate directions are
proved; replacing seven by nine would require a new argument.

## 4. When a modular Hessian minor supplies an exact division rank

This section explains the legitimate characteristic-zero use of a
modular calculation; it does not assert the outcome of any still
running computation.

Let E be the rational finite-stage equation map at a rational seed,
N the exact d-dimensional symmetric-tail manifold, and D an embedded
m-dimensional submanifold of N at every point of which an extra
transverse Jacobian-kernel vector exists. Assume one nonzero modular
minor proves

    rank_Q J=n-d-1.

The opposite upper bound follows from TN plus the explicit all-order
extra mode, so no modular-only upper bound is needed. Suppose the
modular normalized-strain map on ker J has rank one, as is also true
over Q because its kernel contains the d-dimensional TN and its image
contains the known nonzero strain. Then

    T=ker J intersect ker(base normalized strain)=TN

both rationally and modulo the good prime.

Every modular basis of these kernels has a rational lift specializing
to it. To see this, choose a square pivot block nonzero modulo the
prime. It is invertible over the localized rationals whose denominators
are prime to that prime. Solve the pivot variables in terms of free
variables there. This gives an integral-at-the-prime rational kernel
basis whose reduction spans the modular kernel. Arbitrary modular
bases and an extra modular vector can then be lifted by lifting their
coefficient matrices. Apply the same construction to the stacked
Jacobian/strain matrix for T.

Consequently the modular columns `H(e,T),H(e,e)` are the reductions
of those columns for some rational e and rational basis of TN.
A nonzero modular augmented minor is a valid rational lower bound.
Changing the rational extra generator by scale and a vector in TN
does not change the augmented rank modulo im J, since
`H(TN,TN) subset im J`.

The analytic upper bound comes from division. Select rank J independent
equations, giving an analytic (d+1)-manifold M containing N and the full
zero set. Write N={a=0} inside M and divide the remaining equations as
`E_j|M=a h_j`. At every point of D the extra transverse kernel forces
`h_j=0`. Therefore

    rank Dh <= (d+1)-m,

and the divided derivative is represented, modulo im J, by
`H(e,TN)` and `H(e,e)/2`. If a modular augmented minor attains this
upper bound, the exact characteristic-zero rank equals it. X17's
Theorem S5 then applies with this D and proves local equality Z=N,
including its formal ideal consequence. No giant exact rational
augmented row reduction is required in this situation.

For the rotational family at L=14, d=83 and m=34, so the relevant
bound is `rank Dh<=84-34=50`. An attained modular lower bound50,
together with the exact base-Jacobian rank, would complete that
particular application. A smaller computed lower bound does not.

The root subsequently reported the actual L14 modular divided rank46,
which is below50. Thus the proposed L14 application does not close the
nonlinear argument; no full-rigidity conclusion is asserted here.

## 5. Audit of the additional translation pressure coefficient

The complete construction in `translation_finite_profile.md` has also
been checked independently. With `s=-(T-T0)`, the complex derivative is
`partial_w=(partial_H+i partial_s)/2`; consequently the displayed signs
in the expansion of Q inverse and the strain equation are consistent.
Both homogeneous flux corrections in its equation (6) solve the new
GS equation through source degree r. In the strain compatibility,
the leading real contribution from `-t f_H` is
`t0 alpha0 sigma r s^(r-1)/(2Q0)`, while the imaginary profile correction
contributes `alpha0 tau'/4`; its chosen tau cancels this exactly.

The trace-free planar strain polynomial then satisfies Saint-Venant
compatibility at every degree it retains. The explicit integration
formula in that note supplies a divergence-free polynomial witness.
Its error epsilon in `S_v B` has order L-1. In the invariant lifting
formula the only differentiated error is multiplied by the translation
coordinate z, so it again has order L-1. The independently retained
QS row is checked by the exact identity `delta Q=2 epsilon.B`.

The new coefficient sigma is recovered from degree m-1 of
`P+(I^2-1)/(2ell)`, after the previously proved harmonic and Killing
data recovery. It is independent of the existing I_m parameter; the
latter is subsequently recovered from p_m. Thus the addition is a
proved one-dimensional enlargement, giving the persistent family
dimension **2L+23**. The argument does not prove a second enlargement
from P_(m-2), and this audit does not supply one.

## 6. A compact additional pressure tail for the rotational family

Here is a parallel, simpler finite-jet observation. Set m=L-2 and
start from any actual symmetric exceptional germ in the rotational
six-parameter family. Fix its normalized K and I profiles, and replace

    P(psi) by P(psi)+sigma psi^m,

where psi is centered to zero. Use CK to choose the new symmetric flux
with the same jet through degree m and with leading change

    f_(m+1)=-ell0 sigma (g.x)^(m+1)/[(m+1)|g|^2],
    g=grad psi(0), ell0=|K(0)|^2.

This is possible because its Laplacian is exactly
`-ell0 m sigma(g.x)^(m-1)`, the leading new GS forcing; its Cauchy
restrictions specify the desired CK section. Nonlinear products of
these new high-degree terms lie above the retained degrees for L>=6.
The leading magnetic change is therefore

    b_m=-sigma(K0 cross g)(g.x)^m/|g|^2.

Let v be the original analytic exceptional strain mode. Its new strain
forcing at degree m is `S_v(0)b_m`, which is perpendicular to B0,
because S_v(0) is symmetric and annihilates B0. It is independent of
the B0 direction since g.B0=0.

The following elementary homogeneous solution cancels every such
forcing. Rotate B0 to b e_z, b!=0, and call the desired right side
f(x,y), with f_z=0 and degree m. Choose a planar homogeneous polynomial
w_z of degree m+1 solving

    Delta_2 w_z=(2/b) div_2 f,

and put `w_perp=z[(2/b)f-grad_2 w_z]`. Then div w=0 and
`S_w B0=f` exactly. Choose f=-S_v(0)b_m. This homogeneous correction
has degree m+1, so multiplying its strain by the nonconstant part of
the background field contributes only order m+1. Hence

    div(v+w)=0, S_(v+w) B_sigma=O(|x|^(L-1)),

with unchanged nonzero base strain.

For clarity, the general lifting proof has the required finite version.
If div v=0 and S_v B has order L-1, solve Kq=-v(psi) and define b by
equation (8) of `strain_reduction.md`. The bracket and divergence
residuals have order L-1. The force residual has the form
`e=cK+O(|x|^(L-1))`; its divergence has order L-1, so
`Kc=O(|x|^(L-2))`. Thus the degree-(L-2) jet of c is the jet of a
K-invariant analytic scalar. Solve the invariant elliptic quotient
equation to remove that jet. Every force and divergence row through
degree L-2 then vanishes; the cross/dot relations give pressure
tangency exactly, and the QS variation also has order L-1. This
constructs a full stage-L linearized mode, not an all-order mode.

The new pressure coefficient is independent in the stage-m base:
the six old parameters are recovered already at level one, the flux
jet through degree m is unchanged, and p_m changes by
`sigma(g.x)^m`. Thus the base gains one parameter. The same seven
persistent penultimate directions and L+7 top directions still apply,
because their proof needs only a stage-L extra mode with e1 normalized
to zero. This gives a rotational persistent family of dimension
**L+21**, one larger than the six-parameter construction.

This observation does not justify adding the other three proposed
high-profile coefficients. It still falls short of the larger
persistent family required by the stable divided-rank counts.
