# Generic regular centers for analytic equilibria with an elliptic circular axis

Evidence: **LEMMA, written characteristic-zero proof**, conditional only on
the accepted X18 rank theorem and X25's exact rank certificate. This is a
genericity result in explicitly specified Cauchy/profile data. It is not a
classification of all exceptional tokamak equilibria, nor a claim of
infinite codimension.

## 1. A natural data space, including the magnetic axis

Fix cylindrical coordinates and let the desired axis be
`R=R0>0, z=0`. Set `r=R-R0`. Choose real analytic germs

    f(r), g(r), P(s), I(s),
    f(0)=f'(0)=g(0)=P(0)=0, I0=I(0)!=0, P1=P'(0)!=0.

The pressure constant has simply been fixed. Solve the analytic Cauchy
problem

    psi_RR - psi_R/R + psi_zz + I(psi) I'(psi) + R^2 P'(psi)=0,
    psi(R0+r,0)=f(r), psi_z(R0+r,0)=g(r).                 (1)

Its coefficient of `psi_zz` is one, so Cauchy--Kowalevski gives a unique
analytic germ. The ellipticity of this equation is no obstruction to the
local analytic Cauchy theorem; no well-posedness in smooth norms is
asserted. Introduce

    a=f''(0), b=g'(0), d=-a-I0 I'(0)-R0^2 P1.

Require

    a>0, d>0, ad-b^2>0.                                  (2)

Then the Hessian of psi at the axis is `[[a,b],[b,d]]`, positive definite.
Conversely every analytic axisymmetric equilibrium in this flux
orientation, with a nondegenerate elliptic circular axis, nonzero toroidal
field there and nonzero pressure derivative, supplies such Cauchy data.
An elliptic maximum can be reduced to this convention by simultaneously
replacing `B` by `-B`, `psi` by `-psi`, `I(s)` by `-I(-s)` and `P(s)` by
`P(-s)`. Force balance, magnetic regularity, the rank criterion and the
axisymmetry conclusion are invariant under this invertible operation.

The physical equilibrium is

    B=(psi_z/R)e_R+(I(psi)/R)e_phi-(psi_R/R)e_z,
    p=P(psi),
    u=P'(psi) partial_phi,
    C(P(psi))=P'(psi) I(psi), D(P(psi))=I'(psi).            (3)

The profiles in the pressure variable exist analytically because
`P1!=0`. Equations (1)--(3) are the axisymmetric specialization of X18's
proved symmetric representation. The analytic Morse lemma and `R0>0`
give compact nested meridional ovals `psi=s`, for every sufficiently small
positive s. Rotating them produces an actual solid torus filled by nested
regular flux tori around the circular axis. The field on the axis is
`(I0/R0)e_phi`, so the magnetic axis is regular.

This is a space of actual analytic local toroidal equilibria, constructed
from data, not just a space of formal or truncated solution jets. Its
parameters include all profile and Cauchy coefficients; profiles are not
held fixed in the genericity conclusion below.

## 2. The guard set occurs automatically next to the axis

Put `F=B.B, G=B.grad F`. At the axis,

    F_R=-2 I0^2/R0^3, F_z=0, G=0,
    G_R=-2 I0^2 b/R0^4, G_z=-2 I0^2 d/R0^4,
    grad F cross grad G=-(4 I0^4 d/R0^7)e_phi.              (4)

Indeed the derivative of `I(psi)` vanishes at the critical point of psi,
and the squared poloidal field has zero first derivative there. This
gives the first line for F. The identity

    G=(psi_z F_R-psi_R F_z)/R

then gives the other derivatives. Positive definiteness ensures `d>0`.
On the vertical line `R=R0,z=t`, all sufficiently small `t!=0` therefore
satisfy

    dp!=0, C!=0, G!=0, dF wedge dG!=0.                    (H)

Here `G=-(2 I0^2 d/R0^4)t+O(t^2)`, the invariant cross is nonzero
already at the axis, and `C=P'I` stays nonzero. The isolated nondegenerate
critical point of psi is the only nearby zero of dp. In particular the
class-(b) rank-two patch is not an extra genericity assumption for this
data space, even though the axis point itself is excluded by `dp=G=0`.
Also `J.B=I0(a+d)/R0^2!=0` at the axis, so these data do not belong to the
excluded zero-parallel-current class.

## 3. One completely specified finite algebraic exclusion

Use stage 9 in X18's convention: p through degree9, B through degree8,
C through profile degree8 and D through degree7. Let `A9` be the Jacobian
of the polynomially cleared equations

    F E1, E2, E3, F Q,
    E1=curl B+u+D(p)B, E2=div B, E3=B.grad p, Q=u.grad F,

with the same row truncations as X18. At a solution with `F0!=0`,
multiplication by F acts on each truncated equation block by an invertible
triangular matrix. Thus `rank A9=rank J9`. The clearing is useful for the
explicit coefficient bound below; it changes neither the criterion nor
the solutions near the seed.

Fix the 673 rows and columns in the first record, prime40009, of
`swarm/X26/runs/axis_minor_source.json` (a preserved copy of X25's
independent certificate), in the independently
assembled ordering specified by `swarm/X25/independent_assembly.py`.
Their determinant is nonzero (residue5826) at

    psi=(R^2-1)^2+2R^2z^2, P=-12psi, I=1,
    (R,phi,z)=(1,0,1/2).                                 (5)

This exact modular minor, together with X18's characteristic-zero upper
bound, is the accepted rational rank673 certificate. It is a completely
fixed index set; no seed-dependent choice of a minor enters what follows.

For arbitrary data from Section1, take that same minor at the moving
center `(R,phi,z)=(R0,0,t)`, recenter pressure and translate its profiles
as prescribed by X18. Denote the analytic determinant by

    Delta(t)=sum_(k>=0) delta_k t^k.                      (6)

Each `delta_k` is a rational function of finitely many of the free
Cauchy/profile coefficients and R0. One can compute it by the following
finite, explicit prescription:

1. Recursively solve (1) through total degree `k+10` at `(R0,0)`.
2. Form (3), including the inverse power series of P, to that order.
3. Translate the Cartesian stage9 jet to `(R0,0,t)`, retaining degree k
   in t; form the above fixed submatrix of the cleared Jacobian.
4. Take its determinant modulo `t^(k+1)`.

The CK recursion uses only division by positive integers and powers of
R0. The inverse-profile recursion additionally divides by P1. These
denominators are nonzero throughout the data space. The displayed
`k+10` is a conservative order bound: the stage uses at most nine spatial
derivatives of psi, and its translated kth coefficient raises that order
by at most k. Profile inverse/composition coefficients have the same
finite-order property. Consequently all the coefficients through order N
belong to the rational function field in free data through degree `N+10`.

Here is a concrete finite coefficient test certified by the exact
near-axis computation in `axis_minor.md`:

    N=113,
    E_N=sum_(k=0)^N delta_k^2.                            (7)

In particular the test depends only on data through order123. The
single equation `delta_113=0` is already a nontrivial necessary
condition for exceptionality; using the sum of squares also accepts
regularity detected by any preceding coefficient.

**Lemma 1.** `E_N` is a nonzero rational function of the indicated finite
data. Its zero set is a proper real algebraic subset relative to the
open conditions of Section1. An equilibrium with `E_N!=0` has regular
stage9 centers at every sufficiently small nonzero t on the line
`R=R0,z=t`.

**Proof.** At the rational witness (5), every coefficient of the centered
Taylor series of B and p is a polynomial in t of degree at most two.
Factors from `1/R` or `1/(x^2+y^2)` are independent of t. The background
profiles are C=-12 and D=0. Inspect the cleared polynomial equations:

    F E1=F curl B+C(p)B+grad p cross B+D(p)F B,
    F Q=(C(p)B+grad p cross B).grad F.

Their variations in ordinary B or p columns have t-degree at most six.
A profile column of degree k contributes `p_centered^k`; hence its
degree is at most `2k+6`. All these equation rows are truncated through
spatial degree seven (E3 through degree eight, with no profile columns).
Since centered p has zero constant coefficient, a profile power with
`k>=8` cannot occur in an active row. Thus every matrix entry is a
polynomial in t of degree at most20, with integer coefficients.
`axis_minor_valuation.py` reconstructs this matrix polynomial exactly
by21-point finite-field interpolation and then applies exact t-adic
Schur elimination. The same fixed minor has

    [t^113] Delta = 25905 (mod40009),
    [t^113] Delta = 18025 (mod40031).

The proof of the entry bound, determinant identity, adequate series
precision and reduction to characteristic zero is in `axis_minor.md`;
the recorded pivot certificates are
`runs/axis_minor_valuation_40009.json` and `_40031.json`.
Either nonzero residue proves `delta_113!=0` in characteristic zero
at this witness. Therefore `E_N` is not the zero rational function.
The modular valuation113 need not equal the characteristic-zero
valuation; only the nonvanishing of this coefficient is used.

After taking a common denominator (powers of R0 and P1, and integer
constants), its numerator is a nonzero real polynomial in the finite
free coefficient vector. Its zero set has empty interior in the full
Euclidean parameter space: a polynomial vanishing on any open ball
vanishes identically. This argument applies to every open sign component
of the admissible data, whether or not that component contains the
explicit witness. It does not rely on an identity theorem in an
infinite-dimensional space.

If `E_N!=0`, Delta is not the zero analytic germ. A nonzero one-variable
analytic germ has a finite order of vanishing at zero and hence has no
zeros at all sufficiently small nonzero t. Section2 gives (H) at these
centers. The minor supplies `rank J9>=673`; X18's symmetric-tail theorem
supplies the opposite inequality673 under (H). Thus the rank equals673
at every such center. QED.

Equation (7), with the fixed minor and recursion above, is an explicit
algebraic test, not an expanded polynomial or a claim that the first
nontrivial characteristic-zero coefficient occurs at order N. In
particular this note does not assert that
`E_N=0` is sufficient for exceptionality; it is a certified algebraic
*superset* of the exceptional-everywhere data.

## 4. Genericity for analytic data, without a hidden global assumption

**Theorem 2.** In the analytic Cauchy/profile data space of Section1, the
equilibria with at least one stage9 regular center are open dense. In
fact the open dense subset `E_N!=0` has such centers arbitrarily close
to the magnetic axis, as stated in Lemma1. Every equilibrium with no
regular center at any finite stage is contained in the proper finite
algebraic cylinder `E_N=0`.

Here the topology can be the topology of finite Taylor coefficients on
analytic germs. The density assertion also holds in any fixed-disk
analytic function norm on the Cauchy data and profiles, restricted to
the open conditions (2), in which sufficiently small finite polynomial
perturbations are allowed. The constructed solutions need only exist
on their individual sufficiently small toroidal neighborhoods; neither
a common large boundary nor a common minor radius is prescribed.

**Proof.** The complement of the zero set of `E_N` is open because it
depends continuously on finitely many coefficients. To prove density
near arbitrary analytic data, vary only the finitely many free
coefficients through degree `N+10`, holding all higher coefficients
fixed. These variations are finite polynomial perturbations and realize
an open ball in the finite coefficient space. A nonzero polynomial
cannot vanish on this whole ball. The perturbation can be arbitrarily
small, and the strict inequalities defining the data space persist.
Every perturbed datum remains analytic and has an actual CK solution
and small compact nested tori. In a fixed-disk analytic norm the finitely
many polynomial basis vectors have finite norms, so shrinking the
coefficient perturbation makes the perturbation small in that norm as
well. Lemma1 then proves density.

Having a regular center is itself open in the data topology in question
if the center is fixed in a common domain of analytic existence. For
the germ/finite-jet version, one may instead use the equivalent finite
nonzero spatial Taylor coefficient of a minor at the axis: such a
coefficient depends on finitely many data and remains nonzero nearby.
For a given equilibrium with a regular center, the corresponding minor
is not identically zero on its connected small analytic neighborhood,
so one of its axis Taylor coefficients is nonzero. Consequently the
union over all finite coefficient tests is open. Section2 guarantees
nearby guarded points, which converts a nonzero minor germ back into
regular centers. This proves the open statement as well as density.
Universal rank failure implies the vanishing of the fixed minor on
the open guarded set. Analyticity then gives Delta identically zero,
and in particular `E_N=0`. QED.

This theorem allows pressure/current profiles to vary. It does not
establish density within every arbitrarily fixed pair of profiles, at
fixed global boundary data, or in a globally prescribed torus. Such
restrictions may force the finite polynomial in (7) to vanish
identically on the restricted parameter set and require a new witness.

## 5. Exact algebraic exceptional sets in finite polynomial data families

There is a sharper description of the meaning of "analytic subset" when
the data space is finite-dimensional. Fix arbitrary maximum degrees for
f,g,P,I which include the witness (5): for example degree(f)>=4,
degree(P)>=1, degree(I)>=0, and any allowed degree for g. Let A be the
open semialgebraic coefficient set defined in Section1, with its strict
ellipticity and nonzero-profile conditions.

For every selected square minor Delta of the stage9 cleared Jacobian,
expand its centered value as an analytic function of both `(r,z)` at
the axis. All these Taylor coefficients belong to the localization

    R[all finite free data, R0, 1/R0, 1/P1],              (8)

with rational numerical coefficients; adding `1/I0` is harmless. They
belong to this fixed finite-variable ring even when the Taylor order
is arbitrarily high, since the profiles and Cauchy data have fixed
polynomial degrees and the entire CK recursion is rational.

Let I9 be the ideal generated by every such coefficient, for all
673-square minors and all spatial Taylor orders. Define Iall similarly,
including the relevant `n_L-(5L+13)`-square minors at every stage L>=9.
The ring (8) is Noetherian, so both ideals are finitely generated.

**Theorem 3.** On A, the set of equilibria without a stage9 regular center
is exactly the common zero set of I9. The set without a regular center
at any finite stage is exactly the common zero set of Iall. These are
proper relative real algebraic subsets of A. Their complements are
open dense on every nonempty open sign component of A.

**Proof.** If all coefficients of all relevant minors vanish, every
minor vanishes as an analytic germ, hence everywhere on a sufficiently
small connected meridional patch. There is no rank-regular center.
Conversely, if no regular center exists, every minor vanishes on the
nonempty open guarded part of that patch, by X18's symmetric rank upper
bound. Analyticity makes every minor identically zero, giving exactly
the indicated coefficients. The same argument, separately at each L,
proves the all-stage statement.

Noetherianity replaces the infinite coefficient list by finitely many
generators in (8). Clearing their permitted nonzero denominators gives
finitely many ordinary polynomial equations, proving relative
algebraicity. The witness proves that each set is proper. More
explicitly, both sets are contained in `E_N=0`, whose nonzero numerator
is a polynomial on this finite data space because the witness belongs
to it. The empty-interior polynomial argument used in Lemma1 supplies
density on every open sign component. QED.

The Noetherian statement is an existence theorem for finitely many
generators; this note does not compute those generators, give an
effective order at which the complete ideals stabilize, or classify
their real zero sets. The explicit necessary condition (7) is available
without that computation. Neither this theorem nor X25's propagation
lemma identifies universal finite-rank failure with the existence of
an actual non-Killing strain mode. The latter implication still needs
a separate compatibility/convergence theorem in the pressure case.

One may equally take `H(s)=I(s)^2/2` polynomial, instead of I polynomial.
Use the free parameters `I0!=0,h1,...,h_m` and put

    H(s)=I0^2/2+sum_(j>=1) h_j s^j,
    I(s)=I0 sqrt(1+2 sum_(j>=1) h_j s^j/I0^2).

The analytic square root is the branch equal to one at the axis. Its
Taylor coefficients are rational in these parameters with denominators
powers of I0, so the fixed finite-variable localization (8), with
`1/I0` adjoined, still contains every coefficient. The identical
Noetherian proof applies. The Hessian condition becomes
`d=-a-h1-R0^2 P1`. In particular this finite-dimensional version includes
Solov'ev-type polynomial fluxes with affine `I^2`, such as the additional
nonconstant-current examples certified in this lane.

## 6. Global no-nearby-QS consequence

For every datum outside `E_N=0`, select one of its stage9 regular points
from Lemma1. X18 gives a finite jet neighborhood at that point. X25's
global corollary then says: every analytic solution of the full
one-system on a connected domain containing that point, with its full
stage9 jet in the neighborhood and with a nonempty compact regular
pressure surface in that domain, is globally axisymmetric. The rotation
axis may move. The hypothesis concerns B,p and the C,D profile jets
after pressure recentering; alternatively closeness of the physical
B-jet through order10 is sufficient by X25's reconstruction formulas.

Compactness belongs to the perturbed equilibrium hypothesis and is not
deduced from finite-jet closeness. A finite-stage zero with nonsymmetric
highest coefficients is not an equilibrium germ. The proof of this
consequence uses X18's germ theorem, analyticity, and X25's compactness
argument; it does not treat finite nonsymmetric tails as fields.
