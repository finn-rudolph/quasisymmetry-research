# X25: global continuation of regular near-symmetry rigidity

Evidence: **LEMMA, complete written proofs**, conditional on the accepted
X18 finite-neighborhood theorem and X20 exact lifting theorem. No numerical
inference, finite-type assumption, or continuation of an unknown mode is
used below. This note distinguishes Euclidean symmetry from rotation and
finite-stage rank failure from existence of an actual strain mode.

## 1. The finite-jet topology

Use X18's full one-system with free analytic profiles C and D. At a center
x*, subtract p(x*) from pressure and translate both profiles accordingly.
Stage L consists of B through degree L-1, p through degree L with p(0)=0,
C through profile degree L-1, and D through profile degree L-2. These
coefficients belong to a finite-dimensional real vector space; closeness
means membership in an open neighborhood there, equivalently closeness
in any fixed norm on this space. It includes pressure and profile data,
not just the Taylor coefficients of B of order L-1.

Let E_L be the stage equations, J_L their derivative, and

    n_L=binom(L+3,3)-1+3 binom(L+2,3)+2L-1.

A symmetric seed is regular at x* if, for some finite L,

    dp0!=0, C0!=0, G0!=0, dF0 wedge dG0!=0,
    rank J_L=n_L-(5L+13),
    F=|B|^2, G=B(F).

This is X18's criterion. Its hypotheses are imposed at x*, not throughout
the eventual connected domain of the perturbed field.

## 2. Global Euclidean symmetry and the compact-torus corollary

**Theorem G.** Fix a symmetric analytic seed satisfying the preceding
criterion at x*. There is an open neighborhood V of its stage-L jet with
the following property. Let (B,p,C,D) be an analytic solution of the full
one-system on a connected open set Omega containing x*, with stage-L jet
in V. Then there exists a single nonzero affine Euclidean Killing field

    K(x)=a+omega cross x

such that [K,B]=0 and K(p)=0 throughout Omega. If in addition Omega
contains a compact, nonempty, boundaryless, regular pressure surface,
then K generates rotations about one straight line. In particular the
equilibrium is axisymmetric on its entire connected domain.

The compact-surface hypothesis holds if the perturbed equilibrium has a
compact flux torus on which p=P(psi) and P'!=0. Alternatively one may
assume that Omega is a bounded domain invariant under the full K-flow.
Merely calling Omega bounded, with no invariance or compact regular
pressure surface, does not suffice.

**Proof.** X18's Theorem 1, with its moving-center argument, gives a
neighborhood O of x* on which the normalized witness is a nonzero
Euclidean Killing field. More explicitly, let

    beta=(C'-D)/C,
    H=2 sym(Du)-beta(u tensor dp+dp tensor u).

The finite-neighborhood theorem forces H=0 on O. Solve a_profile'/a_profile
=beta locally with nonzero initial value, and set K=u/a_profile(p).
Then sym(DK)=0; differentiating the Euclidean Killing equation gives
D^2 K=0, so K agrees on O with one affine field a+omega cross x defined
on all of R^3. Moreover [K,B]=0 and K(p)=0 on O. These two expressions
are real analytic functions on Omega using the same constant a and omega.
The identity theorem on connected real analytic domains therefore gives
[K,B]=0 and K(p)=0 on all of Omega. This continuation does not need C,
dp, or G to remain nonzero away from O, provided B and p are analytic
there and solve the stated equations where they are invoked.

Let S be the compact regular pressure surface. Since K(p)=0, K is
tangent to S. A smooth vector field on a compact manifold without
boundary is complete. Its trajectories agree by ODE uniqueness with
the ambient affine K-flow, and hence every ambient K-orbit starting on
S is bounded for all positive and negative times.

If omega=0, a nonzero translation has unbounded orbits. If omega!=0,
translate the origin to remove the component of a perpendicular to
omega. The remaining component of a is parallel to omega and produces
linear drift along the rotation axis. Boundedness forces that component
to vanish, equivalently a dot omega=0 in the original coordinates.
Thus omega!=0 and K is a pure rotation about a displaced straight line.
The same argument applies to a bounded invariant domain. QED.

This theorem applies to an axisymmetric seed, but it does not claim that
the resulting rotation axis equals the original one. It makes no global
smallness assumption on the perturbed field: a finite jet at one point
and analyticity supply the conclusion. Smooth fields instead inherit
only X18's local conclusion.

**Why compactness cannot be omitted from the word axisymmetric.** The
symmetric family used in X18 includes screw equilibria with arbitrarily
small nonzero pitch near its rotational seed. Their finite jets vary
analytically with pitch and satisfy the same guards. Thus an unrestricted
local neighborhood of an axisymmetric jet gives Euclidean symmetry,
not a fixed requirement of zero screw pitch. Compact regular pressure
surfaces supply the missing global restriction.

For an explicit example from X18's exact seed family, take a local branch
of phi near (R,phi,z)=(1,0,0), put w=z-h phi and

    K_h=partial_phi+h partial_z,
    B_R=R+2h^2 log(R)/R,
    B_phi=-hR/2+(2+2h w)/R,
    B_z=R^2/2-2w,
    p=(R^2+2h^2 log R)w-R^4/8-h^2R^2/4+2h log R-constant.

Direct differentiation gives div B=0, curl B=-K_h,
B cross K_h=grad p and B.K_h=2. Thus C=2,D=0 and u=K_h solve the
one-system, analytically in h. At h=0, G=-6 and grad F cross grad G
is (0,-20,0), so the guard set persists for sufficiently small h.
Every magnetic Euclidean symmetry there annihilates F and G and is
therefore pointwise parallel to K_h. Two nonvanishing parallel Killing
fields on an open set differ by a constant: writing K2=f K_h, the
Killing equation gives sym(df tensor K_h)=0 and hence df=0. For h!=0
the generator has nonzero screw pitch and no multiple is a pure
rotation. These are explicit non-axisymmetric, Euclidean-symmetric
germs with arbitrarily close jets to the regular axisymmetric h=0 seed.

**A B-only sufficient topology.** If desired, the theorem can be stated
using closeness of the physical (L+1)-jet of B at x*, after matching the
irrelevant additive pressure constant. This follows without assuming
that C and D are additional independent observables. Write

    A=(curl B) dot B,
    D_phys=-B(A)/G,
    C_phys=-A+F B(A)/G,
    g=(curl B) cross B, T=(g dot grad)/|g|^2.

For an exact solution on dp!=0 and G!=0, the parallel-current identity
A=-C(p)-D(p)F and B(p)=0 give the first two profile formulas. Since
g=grad p, one has T^r C_phys=C^(r)(p), and similarly for D. The derivatives
of p through order L are determined by g and hence B through order L.
C profile derivatives through L-1 use B through at most L+1; D through
L-2 uses B through at most L. All operations are analytic in these jets
near the seed's nonzero denominators. Therefore closeness of the physical
(L+1)-jet implies membership of the reconstructed full stage-L jet in V.
No assertion is made that B derivatives only through L-1 suffice.

## 3. Propagation of one regular rank in MHS

The X23 propagation proof was written for vacuum. The same adjugate
argument extends to pressure, with the normalized-strain row in place
of the unnormalized strain row.

**Theorem P.** Let a fixed analytic symmetric MHS background (B,p,C,D)
be defined on a connected open domain D. Assume F>0 and C(p)!=0 on D,
and analytic single-valued profile derivatives there. Let its symmetric
Killing generator be nonvanishing on the patches under consideration.
If X18's regular criterion holds at one point x* of the guard set H,
then every local analytic or formal member of V(B) at every center
in D where the symmetric normalized representation has nonvanishing K
is an affine Euclidean Killing field. The target center need not satisfy
dp!=0, G!=0, or dF wedge dG!=0. Here

    V(B)={v: div v=0, (sym Dv)B=0}.

**Proof.** Form the centered stage-L Jacobian J(x) of the fixed background,
including the profile translations C(p(x)+q), D(p(x)+q). Its entries are
analytic on D. Define Q(x) to be the linear map from stage variations
to the six components of delta H at the center, where H is the tensor
from Theorem G. It too is analytic on D; C and F are nonzero. At any
symmetric jet H=0, so Q annihilates every tangent to X18's exact
5L+13-dimensional family N_L.

Choose r=n_L-(5L+13) rows I and columns A of J with nonzero determinant
Delta at x*. On a neighborhood of x* inside H, X18's geometric upper
rank bound and that minor give rank J=r and ker J=T N_L. Thus every
row q(x) of Q belongs to the row span of the selected rows J_I. The
cleared row identity is

    Delta q = q_A adj(J_(I,A)) J_I.                 (P1)

It holds near x* and hence, by analytic continuation, throughout D.
No inverse minor or continuation of a mode is used.

At an arbitrary target center, take an analytic or formal v in V(B).
X20 Theorem 1 supplies a full local linearized MHS solution having v as
its normalized-witness variation. Its proof divides by K.K and uses
an elliptic quotient equation; it does not divide by dp, G, or dF wedge
dG, so their vanishing at the target is harmless. Its moving-center finite jet e(x)
satisfies J(x)e(x)=0. For a locally fixed nonzero profile normalization
a_profile, the exact identity H=2 a_profile sym(Dk), k=u/a_profile(p),
gives at the symmetric background

    delta H=2 a_profile(p) sym(Dv).

Substitution in (P1) yields Delta a_profile sym(Dv)=0. The analytic
function Delta is not identically zero on connected D. Its Taylor series
at every target is therefore nonzero. The analytic identity theorem,
or cancellation in the formal power-series integral domain, gives
sym(Dv)=0. Killing prolongation gives D^2v=0, proving the assertion.
Every affine Killing field is already a member of V(B). QED.

The assumptions F>0 and C!=0 globally can be relaxed by clearing their
denominators and continuing polynomial numerator identities. The stated
version is sufficient on connected regular regions and avoids silently
assuming a global profile normalization across zeros of C.

**Solov'ev application.** The seed independently certified in the X25
root task has

    psi=(R^2-1)^2+2R^2 z^2, I=1, P'=-12,
    B_R=4Rz, B_phi=1/R, B_z=-4(R^2-1)-4z^2,
    p=-12psi+constant, C=-12, D=0, K=partial_phi.

It is analytic on the connected domain D={R>0}; F>0 because B_phi!=0,
C is a nonzero constant, and K is nonvanishing there. Thus Theorem P,
using the certified regular stage9 center (R,z)=(1,1/2), proves that
every local analytic or formal member of V(B) at EVERY R>0 center is
Killing. This includes its magnetic axis R=1,z=0, where dp=0, and zeros
of the other guards. No local mode is continued around the axis in this
argument: the global object continued is the finite adjugate identity.

For 0<s<1, the meridional curve psi=s is a smooth compact oval in R>0:
R^2 lies between 1-sqrt(s) and 1+sqrt(s), and

    z^2=[s-(R^2-1)^2]/(2R^2).

The only meridional critical point with psi<1 is (R,z)=(1,0), a
nondegenerate minimum. Hence rotating each oval gives a regular compact
pressure torus, nested around the circular magnetic axis. The regular
center has psi=1/2, so it lies on one of these tori. Theorem G gives the
global axisymmetry corollary for analytic toroidal QS equilibria with a
sufficiently close full stage9 jet there (or physical B-jet through
order10), with any compact regular pressure torus in their domain.

## 4. What is, and is not, equivalent

Theorem P proves the exact implication

    a non-Killing analytic/formal V(B) germ on an H-patch
        => no H-center of D satisfies (R_L) at any L.

Equivalently, one regular center excludes non-Killing local modes at
every H-center of that connected analytic background. This is stronger
than just continuing one mode, since the original mode need not extend
to x*. X20 also identifies actual/formal transverse linearized MHS germs
with V(B) modulo Killing fields.

The reverse implication

    (R_L) fails at every center for every finite L
        => a non-Killing actual analytic V(B) germ exists

is **not supplied by X18, X20, or X23's propagation argument**. X18's
criterion is sufficient. Failure gives extra finite-stage kernel
directions; without a prolongation/stabilization result these need not
be compatible all-order directions. A compatible formal direction would
also require convergence before being called an analytic field. X23
explicitly has no general pressure finite-type theorem. The mission's
unqualified iff therefore needs an additional theorem, rather than
being a consequence of the cited propagation lemma.

If “exceptional” is instead DEFINED by existence of a non-Killing actual
V(B) germ, then equivalence with an actual transverse linearized MHS
germ is precisely X20's proved lifting theorem. It is important not to
replace this definition by universal finite-rank failure without proof.

There is a second local/global distinction for a torus. A local V(B)
germ on an angular patch need not extend single-valuedly around the
full toroidal circle. Integer angular Fourier modes classify globally
single-valued modes, not arbitrary local germs. Thus excluding global
integer modes alone does not prove the absence of the local modes which
enter X18's rank criterion. Additional continuation/monodromy arguments
are required to identify these two questions.

Consequently the rigorous toroidal conclusion already available is:
an analytic toroidal equilibrium near any seed having ONE regular rank
center is globally axisymmetric. Universal regularity of all tokamak
seeds, equivalence between universal rank failure and actual MHS modes,
and extension of local modes around a full toroidal circle remain
separate mathematical questions unless further proved.
