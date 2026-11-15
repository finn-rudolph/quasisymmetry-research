# A compact toroidal Solovev equilibrium with an exact regularity certificate

Evidence: **LEMMA, written analytic proof plus exact rational rank**.
No nonsymmetric equilibrium is constructed. The theorem gives a concrete
compact toroidal class to which X18 local rigidity applies.

## 1. Family and compact surfaces

For real a,c,R0>0 and I!=0 let

    psi=a(R^2-R0^2)^2+c R^2 z^2,
    B=2c Rz e_R+(I/R)e_phi-[4a(R^2-R0^2)+2c z^2]e_z,
    p=-(8a+2c)psi+constant.

These fields are analytic on R>0. Put K=partial_phi. Direct differentiation
of psi gives B=(K cross grad psi+I K)/R^2. Moreover

    Delta_*psi=(8a+2c)R^2,
    curl B=(8a+2c)K,
    div B=0, B cross K=grad psi.

Hence J cross B=-(8a+2c)grad psi=grad p exactly. The original
one-system holds with u=-(8a+2c)K, C=-(8a+2c)I, D=0. In particular
C and J.B=(8a+2c)I are nonzero, so this is not the excluded
zero-parallel-current class. It is quasisymmetric by its rotational
symmetry.

For 0<s<aR0^4, set t=R^2. On psi=s,

    R0^2-sqrt(s/a) <= t <= R0^2+sqrt(s/a),
    z^2=[s-a(t-R0^2)^2]/(ct).

Both t endpoints are strictly positive. These two graphs join smoothly
at z=0: at their endpoints psi_R=4aR(t-R0^2)!=0. Away from those endpoints
psi_z=2cR^2z!=0. Thus the level is one smooth simple closed meridional
curve, and its rotation is a compact embedded torus. Equivalently the
sublevel is a disk in the (R,z) half-plane: for each t in the interval
its z-section is a single interval, and its boundary is the described
oval. The minimum is the unique point (R0,0), with positive definite
Hessian diag(8aR0^2,2cR0^2). Its rotation is the circular magnetic axis.
For any 0<s*<aR0^4, the closed sublevel psi<=s* is a solid torus, foliated
away from this axis by these nested regular flux tori. The magnetic field
on the axis is (I/R0)e_phi, hence nonzero.

This topology proof does not use numerical plotting or the finite-jet
rank certificate. It establishes actual compact surfaces.

## 2. A rational regular center

Specialize a=1,c=2,R0=I=1, and use the Cartesian center (x,y,z)=(1,0,1/2).
Here psi=1/2, strictly within the compact family; the pressure constant
is chosen to make p(center)=0. Exact differentiation gives

    B=(2,1,-1), grad p=(-12,0,-24), C=-12,
    F=6, G=B(F)=20, grad F cross grad G=(0,-560,0).

Thus all X18 guards dp!=0,C!=0,G!=0,dF wedge dG!=0 hold.
The full original MHS stage-9 system has 765 equations and 731 variables.
Its rational Jacobian J9 has

    rank_Q J9=673, dim ker J9=58=5*9+13.

Proof of the rank: X18 `tail_geometry.md` Lemma N supplies an actual
58-dimensional symmetric-tail manifold, hence the real/rational upper
bound673. `solovev_certificate.py` assembles the exact rational Taylor
series reduced modulo40009 and40031. Selected673-square minors have
residues18792 and28908, respectively. The denominators (from series of
1/R^2 and1/F) are units at both primes. Either nonzero minor proves a
rational lower bound673, matching the separately proved upper bound.
The certificate retains full selected row/column sets, matrix hashes,
all seed residual checks and three independent dual-number directional
checks at each prime. These are exact integer/modular computations,
not numerical estimates or an upper bound inferred from modular rank.

Files: `runs/solovev_rank.json`, `runs/solovev_rank.txt`.

## 3. Consequences and parameter scope

By X18 Theorem1, every actual analytic full one-system solution with its
stage-9 jet sufficiently close to this center's jet has a Euclidean
magnetic symmetry locally. The stage contains p through degree9, B through
degree8, C through profile degree8 and D through degree7; closeness means
ordinary finite-dimensional coefficient closeness after recentering p.
Profiles are allowed to vary. This is not a smallness condition only on B.

The fixed affine Killing field extends as a symmetry over any connected
analytic domain of the perturbed equilibrium. If that perturbed domain
contains a compact connected regular pressure-level component, the field
is a rotation, by the compactness argument in `global_corollary.md`.
Thus compact analytic QS equilibria with these close jets are globally
axisymmetric, possibly about a moved axis. The compactness hypothesis is
on the perturbed equilibrium; it is not inferred from jet closeness.

The certificate also gives a rigorous generic statement for the family
above. Use the center R=R0,z=R0 sqrt(a/(2c)); then psi=aR0^4/2 lies inside
the toroidal region. On each connected parameter component a,c,R0>0,
I>0 or I<0, all stage coefficients, guards and cleared selected minor
are real analytic functions. At the displayed positive-I example their
product is nonzero. The reflected negative-I example
also has the same nonzero rank and guards: reflection across a meridional
plane changes only I in the displayed family.
The MHS equations and rank criterion are invariant under this invertible
transformation. Therefore the product is not identically zero on either
component. The nonzero locus of a nonzero real analytic function on a
connected open set is open dense. Consequently an open dense subset of
this four-parameter compact-torus family has a regular stage9 center.

This proves genericity within this specified finite-dimensional family,
not the absence of exceptional parameter values and not genericity in
all tokamak equilibria. A nonzero analytic determinant does not have to
stay nonzero at every parameter. Such exceptional parameter values, and
other Grad-Shafranov profiles, remain unclassified here.

## Reproduction

    SW_TIMEOUT=900 swarm/sw run X25 swarm/X25/solovev_certificate.py \
        > swarm/X25/runs/solovev_rank.txt 2>&1
    swarm/sw run X25 swarm/X25/solovev_certificate.py --replay

All imports from X18/M19 are read-only, with bytecode disabled by the
wrapper. Every artifact is written in X25.

Independent validation: `audit_solovev.py` checks the whole parametric
force balance symbolically and reconstructs every cleared Jacobian entry
using `independent_assembly.py`, copied from X21 with output paths moved
to X25. Its monomial order and forward polynomial differentiation differ
from X18's rational first-variation assembly. All559215 entries agree
at EACH prime40009,40031. Independent673-minor residues are5826,10055;
indices/hashes are in `runs/independent_solovev_audit.json`. A separate
written topology/propagation/genericity review is `solovev_proof_audit.md`.
These checks have all completed successfully.
