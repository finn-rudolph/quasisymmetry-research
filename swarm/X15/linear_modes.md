# Exact linearisation at a symmetric vacuum witness

This file contains hand proofs, not numerical claims. All statements are local.
Let chi be harmonic, B=grad chi, and let K be a Euclidean Killing field with
K(chi)=1. Then [K,B]=0, div K=0, and (chi,K) solves the normalized witness
system. Put F=B.B, G=B(F), and assume, wherever explicitly stated,

    U: G != 0 and dF wedge dG != 0.

The reduction below actually needs only dF wedge dG != 0; G != 0 is kept in
the standing hypotheses to match the X15 brief. Potentials are considered
modulo additive constants. The coefficients and solutions may be real
analytic or formal; mode calculations use complexification.

## Lemma LM1: the linear system is a strain system

A first variation (f,v)=(delta chi,delta u) solves the normalized vacuum
witness equations if and only if

    Delta f = 0,       div v = 0,
    S_v B = 0,         K(f) = -B.v,                    (1)

where S_v=(grad v+(grad v)^T)/2.

Proof. The direct linearisation is

    Delta f=0, div v=0,
    [v,B]+[K,grad f]=0, B.v+K(f)=0.

Since K is Killing, [K,grad f]=grad(K(f)). For every curl-free B,

    grad(B.v) = [v,B]+2 S_v B.                       (2)

Indeed its i-th component minus [v,B]_i is
(B_j d_i v_j)+(B_j d_j v_i). Substitution of the linearized dot equation
in the bracket equation therefore gives precisely S_v B=0. This proves
both directions. The same identity also shows that the full nonlinear
system is equivalent to

    Delta chi=0, div u=0, S_u grad chi=0, u.grad chi=1.

Thus the equation for the first nonzero strain in a perturbation has the
fixed-background coefficient B, with no delta B term at a Killing seed.

## Lemma LM2: harmonicity is automatic for the contraction

If B=grad chi is harmonic, then for every v

    Delta(B.v) = 2 div(S_v B) - B.grad(div v).       (3)

Consequently B.v is harmonic for every member of

    V(B) = {v : div v=0, S_v B=0}.                  (4)

Proof. Delta B=0 and grad B=Hess chi is symmetric. Hence
Delta(B.v)=B.Delta v+2 Hess chi:S_v. Also
2 div S_v=Delta v+grad(div v). Applying the product rule to div(S_v B)
gives (3). No quasisymmetry or symmetry of B is needed for this identity.

## Lemma LM3: every nonzero mode reduces exactly to V(B)

Use Lie_K v=[K,v] for the vector mode condition. Fix any complex number
lambda != 0. There is a bijection

    {v in V(B): [K,v]=lambda v}
        <-> {linearised solutions (f,v): K(f)=lambda f,
                                          [K,v]=lambda v},

namely

    f = -(B.v)/lambda.                             (5)

Proof. Since K is Killing and [K,B]=0, K(B.v)=B.[K,v]=lambda B.v.
Equation (3) makes (5) harmonic, and all of (1) follow. Conversely (1)
forces (5). This works for arbitrary complex lambda, not just integral
Fourier frequencies. Restricting to periodic modes is therefore an extra
global hypothesis and cannot decide the unrestricted local-germ question.

## Lemma LM4: invariant potential variations have no witness variation on U

On U, every linearised solution with K(f)=0 has v=0. Thus the zero mode
consists exactly of harmonic K-invariant f and the unchanged witness.

Proof. By (1), B.v=0 and S_v B=0. Equation (2) gives [v,B]=0. The identity

    v(F)=2 S_v(B,B)+2 B.[v,B]

then gives v(F)=0, and v(G)=[v,B](F)+B(v(F))=0. Since K(F)=K(G)=0 and
K(chi)=1, the three covectors (dF,dG,dchi) form a coframe on U: indeed
independence of the first two makes their common kernel one-dimensional,
spanned by K, on which dchi is nonzero. Now v annihilates all three and
therefore vanishes. The converse follows directly from (1).

This is a statement about an actual zero eigenmode. Parameter variations
of the Killing generator itself can require generalized zero modes (for
example terms linear in the Killing angle); they must not be discarded.

## Lemma LM5: reconstruction of the witness variation from f

On U define

    W = (grad F cross grad G).B,
    E_F = (grad G cross B)/W,
    E_G = (B cross grad F)/W,
    E_chi = (grad F cross grad G)/W = K.

These are the vector fields dual to (dF,dG,dchi). For a linearized solution
set

    delta F = 2 B.grad f,
    delta G = grad f.grad F + B(delta F).

Then necessarily

    v = -K(delta F) E_F - K(delta G) E_G - K(f) K.   (6)

Proof. Differentiate the exact identities u(F)=u(G)=0 and u(chi)=1, then
expand in the dual frame. Those three identities were proved above from
the witness system, so their differentiated versions hold for every
linearized solution. In particular there is at most one v for a given f.
For a mode Kf=lambda f, scalar coefficients in (6) are simply
-lambda(delta F,delta G,f), because K commutes with B, its gradient and
the Euclidean metric. Formula (6) is necessary; substituting it into (1)
is a complete scalar-potential test, and no sufficiency of the weaker
surface-free determinant T alone is asserted.

## Explicit first-order mode systems in two variables

The following are equivalent to V(B), with no division by a component of
B. They remain meaningful on any patch where the displayed coordinates
are regular.

### Rotation and screw

Write

    K = omega partial_phi + h partial_z, omega != 0,
    eta = z-q phi, q=h/omega, a=1/omega,
    chi = a phi + H(R,eta),
    H_RR + H_R/R + (1+q^2/R^2) H_eta_eta = 0.

Then, in the orthonormal cylindrical frame,

    B = (A,T,C) = (H_R, (a-q H_eta)/R, H_eta).

For a mode

    v = exp(nu phi) (p e_R + t e_phi + r e_z),

where p,t,r depend only on (R,eta), the Lie_K eigenvalue is omega nu.
Define D_phi=nu-q partial_eta. The strain entries after removing the
common exponential factor are

    S_RR       = p_R,
    S_phi_phi  = (p+D_phi t)/R,
    S_zz       = r_eta,
    2 S_Rphi   = t_R-t/R+(D_phi p)/R,
    2 S_Rz     = p_eta+r_R,
    2 S_phiz   = t_eta+(D_phi r)/R.

The exact four-equation system for the three unknown functions is

    S_RR+S_phi_phi+S_zz=0,
    A S_RR+T S_Rphi+C S_Rz=0,
    A S_Rphi+T S_phi_phi+C S_phiz=0,
    A S_Rz+T S_phiz+C S_zz=0.                       (7)

For nu != 0 the potential variation is

    f = -exp(nu phi)(A p+T t+C r)/(omega nu).

Lemma LM2 implies automatically that its scalar amplitude k solves

    k_RR+k_R/R+k_eta_eta+R^(-2)(nu-q partial_eta)^2 k=0.

The formulas follow from the Euclidean strain tensor in cylindrical
coordinates and partial_phi at fixed z = nu-q partial_eta on the mode.
In particular q=0 is the pure rotation/axisymmetric case. The coordinate
basis changes under phi, but its contribution is exactly cancelled in
Lie_K v by grad K; the vector eigenvalue is indeed omega nu.

### Translation

Write K=c partial_z, c != 0, and

    chi=z/c+H(x,y),   H_xx+H_yy=0,
    B=(A,C,b)=(H_x,H_y,1/c).

For v=exp(nu z)(p,t,r), with amplitudes depending only on x,y, let

    S_xx=p_x, S_yy=t_y, S_zz=nu r,
    2 S_xy=p_y+t_x,
    2 S_xz=r_x+nu p,
    2 S_yz=r_y+nu t.

The four equations are trace S=0 and S(A,C,b)^T=0. The Lie_K eigenvalue
is c nu. For nu != 0 use f=-exp(nu z)(A p+C t+b r)/(c nu); harmonicity
k_xx+k_yy+nu^2 k=0 follows from LM2.

## What a rigidity certificate for V(B) would imply

Suppose, at a specified background, every local analytic (or formal)
solution of (4) is a Euclidean Killing field. Then LM3 immediately gives
the following complete statement about ordinary nonzero modes:

* Translation: there are no nonzero eigenmodes. The adjoint action of a
  translation on the six-dimensional Euclidean Killing algebra is
  nilpotent, with square zero.
* Pure rotation: only nu=+i or -i can occur; each eigenspace has complex
  dimension two, and every resulting field perturbation is a rigid
  Euclidean motion.
* Nonzero-pitch screw: only nu=+i or -i can occur; each eigenspace has
  complex dimension one (transverse translations). Transverse rotations
  enter generalized modes at the same eigenvalues.

Proof of the last two counts. Write a Killing field as v=t+b cross x and
K=h e_z+omega e_z cross x. Then

    [K,v] = -omega e_z cross t-h e_z cross b
             +(-omega e_z cross b) cross x.

On transverse components the diagonal blocks have eigenvalues
+/-i omega. The off-diagonal h block vanishes for a rotation and is
invertible on each transverse eigenspace for h != 0; this gives the stated
geometric multiplicities. Axial translations and axial rotations are
zero eigenvectors. If v is a nonzero eigenvector with eigenvalue lambda,
put W0=v/lambda. The infinitesimal Euclidean change generated by W0 has
(delta chi,delta K)=(-W0(chi),[K,W0])=(-B.v/lambda,v), exactly (5).

This conditional statement does not prove that V(B) is rigid for all
symmetric data on U. In particular the explicit equations (7) must still
be prolonged on exceptional seed strata. A finite computation at selected
rational seeds proves only what its exact rank certificate and its
neighborhood argument establish. No assertion about all symmetric seeds,
all stage-10 jets, or nonlinear branches follows from mode separation alone.

## A small polynomial seed for exact tests

The affine translation seed

    chi=z+(x^2-y^2)/2, B=(x,-y,1), K=partial_z

is on U at (1,2,0): F=x^2+y^2+1, G=2x^2-2y^2=-6 there,
and grad F cross grad G=(0,0,-16xy)=(0,0,-32). It avoids the rational
cylindrical coefficients and is suitable for an exact V(B) prolongation
or witness-Jacobian certificate. This file makes no rank assertion for it.

## Lemma LM6: the first nonzero strain is the correct branch variable

Suppose that every formal (respectively analytic local) member of V(B0)
is Killing. Consider a formal parameter family of exact witness solutions

    B(epsilon)=B0+epsilon B1+...,
    u(epsilon)=K+epsilon u1+... .

Then every coefficient u_j is Killing; in particular the family has no
nonzero formal strain. For a jointly analytic family the strain vanishes
for all sufficiently small epsilon on its common local domain.

Proof. The exact equations give div u_j=0 for every j. If m is the first
index with S_{u_m} != 0, the epsilon^m coefficient of S_u B=0 is
S_{u_m} B0=0, because every lower strain coefficient vanishes. Thus
u_m lies in V(B0), contradicting the stated rigidity hypothesis. Equivalently
an induction excludes each coefficient in turn. Joint analyticity makes
the identically zero Taylor series of the strain an identically zero
function. This argument does not claim anything about merely smooth
parameter families flat to every order, or establish the V(B0) hypothesis
at unspecified symmetric data. It explains why blowing up in strain is
more intrinsic than normalizing a total jet displacement that can consist
mostly of symmetric changes or unconstrained highest-degree coefficients.

## Lemma LM7: exact scalar reduction for the affine translation seed

Consider B=(x,-y,1) on xy != 0. The additional condition G != 0 is
x^2 != y^2. A general nonzero constant third component c can be reduced
to this case by the uniform dilation (x,y,z)=c(X,Y,Z), followed by dividing
B by c; the equations defining V(B) are unchanged up to nonzero factors.
No invariance or Fourier hypothesis on the unknown v is made here.

Set

    X=x partial_x, Y=y partial_y, Z=partial_z,
    D=X-Y+Z, A=X+Y,
    P=D^3+D A-2D-2Z.

The named scalar operators X,Y,Z,D,A commute with one another. For a
scalar function h define the vector-valued differential operator

    V_h = ( (D^2+2D+A)h/(4x),
            (2D-D^2-A)h/(4y),
            (2-A-D^2)h/2 ),
    R h = div V_h.                                (8)

Then contraction v -> h=B.v is a bijection

    V(B) <-> {h : P h=0, R h=0},                  (9)

with inverse h -> V_h. Every solution of the two scalar equations in (9)
is automatically harmonic. In full Euler-operator notation, with the
multiplication factors on the left,

    4R = x^(-2)(X-1)(D^2+2D+A)
         +y^(-2)(Y-1)(2D-D^2-A)
         +2Z(2-A-D^2).

Proof. For v=(p,t,r) in V(B), let h=B.v. Equation (2) gives
[v,B]=grad h. Hence, since F=x^2+y^2+1 and G=2x^2-2y^2,

    v(F)=2 B( h )=2D h,
    v(G)=[v,B](F)+B(v(F))=2A h+2D^2 h.

The left sides are 2xp+2yt and 4xp-4yt. Solving these two equations and
then xp-yt+r=h gives exactly (8). Conversely the dot product B.V_h=h
holds for every h. Using D(x^(-1)q)=x^(-1)(D-1)q and
D(y^(-1)q)=y^(-1)(D+1)q yields the exact residual identity

    [V_h,B]-grad h = (P h) (-1/(4x),1/(4y),1/2).   (10)

For example the first numerator is
(2-D)(D^2+2D+A)-4X = -P; the second is
(D+2)(D^2-2D+A)-4Y = P; the third is P/2.
Identity (2), the dot product identity, and (10) show that S_{V_h}B=0
if and only if P h=0. The remaining equation is precisely R h=0.
Lemma LM2 now proves Delta h=0, completing both directions of (9).

The six Killing solutions correspond to the linearly independent functions

    1, x, y, xy, x(z-1), y(z+1).                  (11)

This follows either by substituting in (8), or by contracting B with the
three translations and three rotations. Thus uniform rigidity for this
whole affine family would follow from proving that every local solution
of the exact two-scalar system (9) belongs to the span (11).

That final differential elimination is NOT proved here. The operator P
is third order and R is also third order with rational coefficients in
x,y; harmonicity alone does not replace R. An analysis of ordinary
exp(nu z) modes would additionally have to control generalized modes and
arbitrary local z dependence before giving the desired conclusion. No
large symbolic elimination or computation was launched for this follow-up.
The bounded analytic attempt supplies the exact reduction (9) and leaves
its full local solution-space classification open. The parent's separately
certified finite-jet rank criterion provides local rigidity on its stated
open set; this reduction is not a replacement for that certificate and
does not remove its exceptional-data set.
