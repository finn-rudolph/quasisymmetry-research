# Full strain-space exclusion for eight homogeneous axisymmetric classes

Evidence: **LEMMA**, analytic/formal proof with exact rational ranks certified
by nonzero modular minors at two primes and a matching geometric upper bound.
The rank calculation is not an inference of field existence from finite jets.

Let R>0, rho=(R^2+z^2)^(1/2), c=z/rho, and let P_l be the Legendre
polynomial normalized by P_l(1)=1. Local branches of phi are understood.

## Theorem 1 (whole homogeneous families, unrestricted modes)

For any nonzero real a,C consider either

    chi=C phi+a rho^l P_l(c),       l=2,3,4,5,

or

    chi=C phi+a rho^(-l-1) P_l(c),  l=0,1,2,3.

At every point on U={G!=0, dF wedge dG!=0}, where
F=|grad chi|^2 and G=grad chi(F), every analytic or formal member of

    V(grad chi)={v: div v=0, (sym grad v)grad chi=0}

is a Euclidean Killing field. Thus V has dimension six. There is no
rotation-invariance, periodicity, eigenmode, or polynomial restriction on v.
The same holds after any Euclidean change of axis and center. An additive
constant in chi is irrelevant. For l=2 in the first list, adding b z for
arbitrary real b is also allowed, by shifting the axial center.

This rules out these profiles as exceptional symmetric data. It does not
classify superpositions of different multipoles or arbitrary axisymmetric
harmonic functions. The interior cases l=0,1 have no U: F,G depend on R only.

## Lemma 2 (propagating one regular rank through a fixed analytic field)

Let B=grad chi be an analytic symmetric vacuum field on a connected spatial
domain D, with a globally analytic nonvanishing Euclidean Killing field K
and Kchi=1. A local potential suffices if its derivatives of positive order
are single valued. Suppose U is nonempty and at some point x_* in U,
for a fixed L>=6, the vacuum stage Jacobian has the regular rank

    rank J_L(x_*) = n_L-(3L+14) = r.

Then at every U center in D, every local analytic or formal v in V(B) is
Killing. This conclusion does not require a uniform finite-type assumption
or a nonvanishing transverse Hessian at the new center.

**Proof.** X15's accepted symmetric-tail theorem gives, on U, a smooth
family N_L of exact jets with dimension 3L+14. Its tangent lies in ker J_L,
and its projection through level L-2 is a symmetric tangent. The witness
variation in that low projection is the jet of a Killing field. Thus its
base strain is zero. Let Q denote the fixed linear map taking a stage-L
variation to the six components of its Cartesian base witness strain.
It is a constant matrix; L>=6 more than suffices to retain the first jet.

Choose r rows I and columns A of J_L whose square minor has determinant
Delta(x_*)!=0. The entries of J_L(x), and hence Delta, are analytic on D:
they use only positive-order derivatives of chi and derivatives of K.
On a neighborhood of x_* inside U, the minor stays nonzero. The geometric
upper bound forces rank J_L=r, so ker J_L=T N_L and Q kills that kernel.
Every row q of Q consequently belongs to the row space of J_L.

The selected independent rows span that row space. Put

    c(x)=q_A adj(J_(I,A)(x)).

On this neighborhood, the row identity is

    Delta(x) q = c(x) J_(I,:)(x).                 (1)

Both sides are analytic on ALL of D, without inverses. The identity theorem
on the connected real analytic domain extends (1) to D. The determinant
Delta is not identically zero; at any center its analytic Taylor series
is therefore a nonzero formal series, even if its value there is zero.

For any analytic or formal v in V(B) at a U center, the accepted universal
vacuum lifting lemma gives a full local linearized pair (f,v). This is X17
`structural.md` Lemma S1, or the vacuum specialization of X20
`strain_reduction.md` Theorem 1. In particular its translated finite jet
e(x) satisfies J_L(x)e(x)=0 identically, analytically or formally. Apply
(1) to e(x) to obtain Delta(x) S_v(x)=0. In the analytic category the
nonzero set of Delta is dense. In the formal category the power series
ring is an integral domain and the Taylor series of Delta is nonzero.
Thus S_v=0 in either category. Differentiating the Euclidean Killing
equation shows all second derivatives of v vanish, so v is an affine
Killing field. Every such field already belongs to V(B). QED.

The analytic continuation here is of a finite coefficient identity,
NOT an assumed continuation of v from its original neighborhood to x_*.
No inference is made from a modular upper rank bound.

## Proof of Theorem 1 and its exact certificates

Each listed H is harmonic and homogeneous of nonzero degree m. First
divide chi by C, which does not change V(B). A reflection phi -> -phi
combined with a constant sign change of chi changes the sign of a/C.
Thus we may assume a/C>0. Pull back by a uniform positive dilation
x=lambda X with lambda^m=C/a. Then the potential becomes phi+H(X).
Uniform similarities preserve div v=0 and S_v B=0 up to nonzero scalar
factors, and preserve the Killing property. Therefore every amplitude
in each family reduces to its single canonical profile chi=phi+H.

For each canonical profile take the rational center

    (x,y,z)=(3/5,0,4/5), rho=1, K=(-y,x,0).

`multipole_certificate.py` constructs its stage-9 jet over each of the
primes 40009 and 40031. The interior solid harmonics are expanded directly.
For exterior profiles it multiplies the solid harmonic by the binomial
Taylor series of (rho^2)^(-(2l+1)/2); rho=1 makes every coefficient rational.
The harmonic reconstruction is checked coefficient by coefficient. The
script also evaluates G,W exactly over Q and asserts both are nonzero.

The Jacobian is assembled by the independent factorial coefficient formula
in X12 `rational.py`. It is then compared, entry by entry, to M16's dense
derivative assembly. The background residual is zero at both primes. For
every one of the eight profiles and both primes, the script records an
explicit nonzero 553-by-553 minor (row indices, column indices, determinant
residue, matrix hash) in `runs/multipole_certificates.json`.

At stage9, n_9=594 and 3*9+14=41. Thus every nonzero modular minor gives
rank_Q J_9>=553. X15's actual 41-dimensional symmetric-tail manifold gives
rank_Q J_9<=553. The rank is therefore exactly 553 over Q for each
canonical field. All denominators in the rational seed and equations
are units at the chosen primes; the series formula and coefficient
reconstruction in the script exhibit them explicitly.

The canonical magnetic field and its positive-order potential derivatives
are analytic throughout the connected domain D={R>0}, including for the
exterior cases (the origin is outside D). K is analytic and nonvanishing.
Lemma 2 now proves the complete analytic/formal V classification at every
U point of every canonical field. Similarity transport proves the stated
family version. Finally,

    a(z^2-R^2/2)+b z
      =a((z+b/(2a))^2-R^2/2)-b^2/(4a)

justifies the extra linear term in the quadrupole case. QED.

Reproduction:

    SW_TIMEOUT=900 swarm/sw run X23 swarm/X23/multipole_certificate.py \
      > swarm/X23/runs/multipole_certificates.txt 2>&1

The run completed normally. Files are below 2 MB. No approximation,
optimizer, or external computation enters this theorem.

## Consequences and limits

By the first-nonzero-strain argument in X15 LM6, formal parameter families
of normalized vacuum solutions based at any of these U germs have Killing
witness coefficients at every parameter order. Jointly analytic families
are symmetric. This is a parameter-family conclusion; Lemma 2 by itself
does not supply a uniform finite-stage nonlinear neighborhood at centers
where the selected regular-rank minor vanishes.

The theorem excludes eight whole homogeneous classes; it does not claim
all degrees, all polynomial combinations, all angular profiles, or the
known k^2=1 and k^2=1/11 exceptions.
