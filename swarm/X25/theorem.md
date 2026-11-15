# X25 proved results: compact tori and exceptional axisymmetric MHS data

All results below are proved in the cited X25 files. Evidence is written
analytic/formal proof unless exact arithmetic is separately specified.
There is no FOUND and no universal classification of toroidal exceptions.
In particular finite jets are not fields. We use

    F=|B|^2, G=B(F), U={G!=0,dF wedge dG!=0},
    V(B)={v: div v=0, (sym Dv)B=0}.

The MHS witness is flux-normalized before discussing Killing strain.

## Theorem A: global consequence of one regular seed jet

Let an analytic symmetric full one-system equilibrium have, at x*,
dp!=0,C!=0 and x* in U. If for some L its full stage Jacobian has
rank n_L-(5L+13), there is an open neighborhood of its stage-L jet such
that every analytic one-system equilibrium with a jet in this neighborhood
has a single nonzero affine Euclidean magnetic symmetry throughout its
connected domain. If the perturbed domain contains a compact regular
pressure surface without boundary, this symmetry is a pure rotation.
The resulting equilibrium is therefore globally axisymmetric, about a
possibly moved axis.

Stage-L closeness includes B through degree L-1, p through degree L,
C through profile degree L-1, and D through profile degree L-2 after
pressure recentering. Closeness of the physical B jet through order L+1
is a sufficient alternative, with pressure/profile jets reconstructed
from force balance and the parallel-current relation.

Proof: `global_corollary.md`, Theorem G. It applies X18 locally, continues
one affine Killing field by analyticity, and eliminates translation and
screw pitch by boundedness of complete orbits on the compact surface.
Without that last hypothesis the correct conclusion is Euclidean symmetry,
not necessarily rotation; an explicit nearby screw example is included.

## Theorem B: pressure propagation, with its exact logical direction

On a connected analytic symmetric background with F>0,C!=0 and
nonvanishing normalized Killing generator, one regular X18 center excludes
all non-Killing analytic/formal V(B) germs at every center, even target
centers where dp or U guards vanish. A cleared adjugate identity for the
full MHS Jacobian and normalized-strain row propagates analytically; X20's
local lifting theorem and integral-domain cancellation supply the conclusion.
The unknown mode itself need not extend to the certified center.

Proof: `global_corollary.md`, Theorem P. Consequently existence of a local
non-Killing mode implies failure of every regular-rank criterion everywhere
on the connected guarded background. The converse is NOT established:
universal finite-rank failure has not been proved to supply a compatible
analytic MHS mode. X23's spatial propagation alone proves no such iff.

## Theorem C: an actual toroidal regular example, and generic family

For a,c,R0>0,I!=0,

    psi=a(R^2-R0^2)^2+cR^2z^2,
    B=(2cRz,I/R,-4a(R^2-R0^2)-2cz^2) in (e_R,e_phi,e_z),
    p=-(8a+2c)psi+constant,

is an exact analytic axisymmetric MHS equilibrium. For
0<s<aR0^4 its flux surfaces psi=s are compact nested tori around the
regular circular magnetic axis (R0,0), with B_axis=(I/R0)e_phi.
Its current contraction is J.B=(8a+2c)I!=0.

At a=1,c=2,R0=I=1 and x*=(1,0,1/2),

    G=20, grad F cross grad G=(0,-560,0),
    dp=(-12,0,-24), C=-12,
    rank_Q J9=673, dim ker J9=58.

The rank is exact over Q: nonzero673-minors at40009 and40031 give the
lower bound; X18's proved58-dimensional symmetric-tail family gives the
matching characteristic-zero upper bound. A different assembler agrees
on all559215 matrix entries at both primes and reproduces the rank.

Therefore Theorems A-B apply: this seed has V(B)=Killing at every R>0
center, analytic and formal, and every analytic toroidal QS equilibrium
with sufficiently close stage9 jet is globally axisymmetric. Field strength
varies on the compact psi=1/2 torus because G(x*)!=0.

An open dense subset of the stated four-parameter compact-torus family
has a regular stage9 center at R=R0,z=R0 sqrt(a/(2c)). This follows from
analytic nonvanishing of one minor and the guards on each parameter-sign
component. It does not prove the absence of exceptional parameter values.

Proof: `solovev_theorem.md`; proof audit `solovev_proof_audit.md`;
reproducers `solovev_certificate.py`, `audit_solovev.py`; certificates
`runs/solovev_rank.*`, `runs/independent_solovev_audit.*`.

## Theorem D: explicit complete angular equations and periodic lifting

For any axisymmetric GS data (psi,P,I), I!=0, write a mode as

    v=e^(i n phi)(a e_R+b e_phi+c e_z), r=psi_z,q=psi_R,
    T=b_R-b/R+i n a/R, U=b_z+i n c/R, d=a_z+c_R.

It belongs to V(B) exactly when

    a_R+(a+i n b)/R+c_z=0,
    2r a_R+I T-q d=0,
    r T+2I(a+i n b)/R-q U=0,
    r d+I U-2q c_z=0.

This is an explicit necessary-and-sufficient PDE criterion on the fixed
GS data, including all integer angular modes for global single-valued
fields. The complete Fourier argument, a two-unknown reduction for n!=0,
and invariant twist compatibility with its period conditions are in
`pressure_modes.md`, Sections1-2. No finite-frequency bound is claimed.

An invariant V mode tangent to psi is c0 partial_phi if I!=0 and G!=0
on a regular open patch. Hence the zero angular component of every FULL
globally periodic linearized normalized MHS solution is such a Killing
field: average partial_phi(delta psi)=-delta k(psi). The invariant
non-Killing modes of the known exceptions cannot have periodic full
lifts, though X20 supplies their local lifts. For n!=0, its explicit lift
is periodic whenever the mode is. Proof: the same file, Sections3-4.

These statements concern global modes. A local exceptional germ need
not extend single-valuedly around the torus; integer-mode exclusion alone
would not prove local regularity of all seeds.

## Theorem E: modes extending to a circular magnetic axis

Let a real analytic axisymmetric divergence-free field have the flux
representation with I0!=0 at R0>0 and grad psi=0. No force balance is
needed for the following assertions.

For each nonzero integer n, an analytic or formal V mode is determined
by its value at the poloidal null. Its complex dimension is at most2.
For n=+/-1 the two allowable axis values are spanned by the horizontal
Euclidean Killing modes; hence these whole mode spaces consist exactly
of Killing fields. Formal n=+/-1 modes therefore converge as well.
Proof and independent audit: `pressure_modes.md` Theorem4,
`pressure_modes_audit.md`.

If in addition Hess psi at the axis is definite, the invariant analytic
or formal space has dimension at most3: the two axial Killing fields
and at most one extra mode. A normalized extra mode is determined by
partial_R v_z at the axis. If psi_Rz at the axis is nonzero, there is no
extra mode. Proof: `toroidal_analysis.md` Theorem1; independent audit
`toroidal_analysis_audit.md`.

Combined with Theorem D, a globally periodic full linearized transverse
MHS mode extending analytically across such an axis can occur only at
|n|>=2, each sector of dimension at most2. Existence of those sectors,
convergence of arbitrary formal modes there, a bound on their frequencies,
and extension of off-axis local germs to the magnetic axis are unresolved.

## Theorem F: the entire positive Solovev shape family, invariant sector

For every c>0 in

    psi=(R^2-1)^2+cR^2z^2, I=1, P'=-(8+2c),

every rotation-invariant analytic or formal V(B) mode at the circular
magnetic axis is a constant combination of partial_phi and partial_z.
This excludes all meridional mode shapes in that sector, rather than
only X23's separated-component ansatz. Modes on a connected torus
neighborhood that extend analytically to the axis obey the same result.

Proof: Theorem E reduces a potential extra invariant mode to one
normalized axis shear. A finite degree7 polynomial Taylor system supplies
an explicit left-null identity forcing

    32c^2 f(c)=0,
    f(c)=7040c^3-35248c^2+32229c-9472.

A second explicit polynomial identity modulo f has left-null product0
and inhomogeneous product1, excluding EVERY root of f. Together these
exclude the normalized shear for all c>0. The certificates are exact
polynomial/rational identities over Q and Q[c]/(f), not numerical ranks
or an inference of existence from surviving finite coefficients.

Complete proof: `toroidal_analysis.md` Section3. Reproducers and saved
left-null certificates: `invariant_axis.py`,
`runs/invariant_axis_degree7_certificate.json`,
`runs/invariant_axis_cubic_certificate.json`.
This is an invariant-sector theorem. The existence of off-axis local
modes without regular axis extension, and other angular sectors for
arbitrary c, does not follow from this finite obstruction calculation.

## Theorem G: all global modes in the normalized Solovev family are Killing

For every c>0 in Theorem F, every globally single-valued analytic member
of V(B) on a connected rotational neighborhood containing the full
circular magnetic axis is a Euclidean Killing field. In particular the
strain space on any such open solid torus has dimension exactly six.
This classifies ALL angular frequencies, with no ansatz on the mode.

Proof: Fourier completeness and Theorem E reduce the unresolved sectors
to |n|>=2. An unrestricted degree4 meridional Taylor matrix, with all45
coefficients retained, gives four polynomial row identities in the three
axis values. The first is a0+lambda b0=0. The three remaining rows yield
three2-by2 minors in c,t=lambda², after removing the nonzero factors
lambda²(lambda²+1)². A nonzero mode would make all three reduced minors
vanish. Their pairwise resultants in c have gcd t^4 H18(t), with H18
an explicit primitive integer degree18 polynomial. For t=-n² and
n!=0, their common vanishing forces H18(-n²)=0 over characteristic zero.
But its residues modulo7, for n=0,...,6, are

    2, 6, 4, 4, 4, 4, 6.

Thus no integer frequency |n|>=2 survives. The polynomial constraints
hold at every c, including rank-singular parameter values, because the
saved row identities have polynomial coefficients. No bivariate-gcd
claim, numerical root calculation, or Fourier cutoff enters this proof.
The invariant sector is Theorem F and n=+/-1 is Theorem E. Their sum
is exactly the six-dimensional Killing algebra.

Evidence: exact Q[c,lambda] polynomial identities and exact Q[t]
resultants/gcd, plus exhaustive seven-residue arithmetic. Independent
assembly checked all315 column identities; a second exact implementation
recomputed the resultants as Sylvester determinants and verified gcd
Bezout identities. Files: `solovev_nonzero_modes.py`,
`runs/nonzero_normal_D4.json`, `runs/nonzero_elimination_D4.json`,
`audit_nonzero_modes.py`, `audit_nonzero_elimination.py`, corresponding
independent-audit outputs. Detailed written theorem and consequences:
`solovev_modes.md`.

This is a GLOBAL single-valued mode theorem for fields extending to the
magnetic axis. It does not assert that every off-axis local germ extends
there or around the rotation circle. It therefore does not replace
Theorem C's separate finite-rank neighborhood theorem by a universal
finite-rank assertion for every c. General GS profiles remain open.

## Corollary H: all parameter contact orders in this toroidal family

For every c>0 in Theorem G, a formal parameter family of normalized
MHS/QS solutions on a fixed common solid torus, with globally
single-valued analytic spatial coefficients and this zeroth-order seed,
has identically zero normalized-witness strain coefficient by coefficient.
Indeed the first putative nonzero strain coefficient is a member of
V(B0), which Theorem G makes Killing. Induction removes every order.
A jointly analytic parameter family is therefore Euclidean-symmetric;
its compact regular pressure tori persist for small parameter, so it is
axisymmetric. Free pressure/current profiles are allowed.

Proof: `solovev_modes.md`, Corollary2. This does not assert a finite-jet
neighborhood theorem at every c, convergence of a formal parameter
series, or a result for wholly formal spatial/local nonperiodic germs.
