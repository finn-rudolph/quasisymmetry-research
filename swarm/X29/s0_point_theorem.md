# X29: an exact rational point and local dimensions on the s0_1 slice

**Setting.** Fix the normalized invariant second jet

    (a,h,k,r,t)=(1,1,1,1,-1),  B0=e_z,  u0=(0,1,1).

All assertions below concern this fixed second-jet slice. They do not
classify other second jets, global components, or nonsymmetric fields.
The affine Killing witness is

    u=(y+2z,1-x,1-2x).

## 1. Exact rational stage-eleven point

**Proposition 1.** The file `runs/s0_1_rational_point.json` gives an exact
rational invariant stage-eleven solution over this slice, with W=-4.
All 1166 original witness rows vanish. The potential is harmonic by its
exact harmonic expansion; a separate polynomial-dictionary derivative
check verifies harmonicity, div u=0, u.grad chi=1 through degree ten,
and [u,grad chi]=0 through degree nine. The parity also holds exactly.

Proof / reproducible exact construction. `s0_point.py` starts from
chi_1=z, chi_2=x(y+z), fixes the displayed affine u and sets all its
higher coefficients to zero. At each degree n=3,...,11 it solves

    (partial_y+partial_z) chi_n
        =-((y+2z)partial_x-x partial_y-2x partial_z) chi_(n-1)

in the invariant harmonic degree-n space. The right hand side is
harmonic because the infinitesimal rotation commutes with the
Laplacian. The linear map on the left has a one-dimensional kernel
on that parity subspace. Exact rational row reduction finds a solution;
the sole free harmonic coordinate is chosen zero at every degree.
The full recorded coefficients reproduce all original rows exactly.
At degree three the result is

    chi_3=(5/2)(x^2 y-yz^2)+(1/2)(x^2 z-z^3/3)
          -(1/3)(y^3-3yz^2).

Consequently grad F=(2,0,0), grad G=(0,-2,2), and W=-4. The saved
full coefficient list and independent differentiation are a direct
certificate, independent of any nonlinear solver. QED.

The same harmonic/Killing CK reduction used in `degenerate_analysis.md`
realizes any such finite compatible jet by an actual analytic symmetric
germ, by choosing Cauchy data matching this finite Taylor list. No
nonsymmetric or toroidal example is claimed.

## 2. The exported finite-field active cores

**Exact computational result.** Both saved models
`runs/s0_1_p32003_L11.json` and `runs/s0_1_p32009_L11.json` have a point
obtained by setting all active kernel coordinates to zero and

    rankW=-4,     iv_rankW=-1/4.

There are twelve active variables and seventy-one equations including
the inverse relation. Evaluation verifies every equation at both
primes. Thus both ideals are non-unit, irrespective of solver timeouts.
These reductions are points over the prime fields themselves, not only
over their algebraic closures. The rational point of Section 1 is also
a real characteristic-zero point of the original stage-eleven system.

More strongly, at each of these two primes the entire coordinate family

    k3v2=k3v3=k4v1=k4v3=0,
    rankW*iv_rankW=1,

with k4v0,k5v0,k6v0,k7v0,k8v0,k9v0,rankW otherwise free, is contained
in the active core. The script verifies this polynomial identity by
specialization and exact reduction of the inverse relation. It is a
smooth seven-dimensional family. The active-core Jacobian at the saved
point has rank five at both primes, hence tangent dimension seven.
The local dimension is therefore exactly seven and the core is smooth
there. Its germ at that point equals the germ of the displayed family.

Proof of this last inference. The family gives local dimension at least
seven. The Jacobian gives tangent dimension seven, bounding local
dimension from above. The local ring is consequently regular of
dimension seven; since the contained family has that same dimension,
its ideal and the core ideal agree after localization at this point.
Alternatively, use an invertible five-by-five Jacobian minor to solve
five variables, and compare with the already contained smooth family.
This is a local conclusion. Other components away from this point have
not been classified. QED.

No characteristic-zero claim about the **exported modular coefficient
lists** is inferred. The characteristic-zero conclusion below uses the
original rational equations directly.

## 3. Full fixed-slice local dimension nineteen over Q and R

**Proposition 3.** At the rational point of Section 1, the original
invariant stage-eleven system with its entire second jet fixed has
Jacobian rank 475 on its 494 remaining invariant columns over Q.
Its solution germ over R is smooth of dimension nineteen. Its algebraic
local ring over Q is regular of dimension nineteen. All these dimensions
refer to full finite jets, including top-level affine tails.

Proof: upper rank bound and a contained affine family. Fix the displayed
affine Killing u. Harmonic potentials solving u(chi)=1 through stage
eleven, with their first two degrees fixed, form an affine space of
dimension nine: there is one homogeneous free coordinate at every degree
three through eleven in the recurrence of Proposition 1.

There is also a twelve-dimensional exact affine tail space supported in
levels ten and eleven. The level-eleven invariant symbol has dimension
eight. The level-ten symbol also has dimension eight, and at s=0,k!=0
its first-transfer rank is four (the stream image in X27's transfer
proof). Thus four independent level-ten directions have level-eleven
responses, by completeness of the compatibility equations and parity
averaging. Together with the eight pure top-level directions they give
twelve independent tail directions.

The nine-dimensional Killing-potential space meets this tail space in
exactly its two highest-degree harmonic freedoms. Their sum therefore
has dimension 9+12-2=19. Moreover this sum is an exact affine family of
stage-eleven solutions. The equations are bilinear, a pair of levels
i,j first coupling at level i+j-1. A tail variation has level at least
ten, while any other varying coefficient starts at level three, so
all cross-products between these variations occur at level twelve or
higher. Products of two tails occur still later. The retained equations
are therefore exactly affine on this nineteen-dimensional sum.
This family passes through the saved point, so its tangent is contained
in the full Jacobian kernel. Hence rank over Q is at most 494-19=475.

Proof: matching lower rank certificate. The script assembles the original
rational Jacobian at the saved rational point, retaining every invariant
column of levels three through eleven and all original equation rows.
Every rational entry is reduced explicitly modulo 32003 and 32009.
At both primes its rank is 475. The output saves, for each prime,
475 original row indices, 475 original column indices, and a nonzero
determinant residue of that square minor. Thus the corresponding rational
minor is nonzero, proving rank over Q at least 475. Combined with the
proved upper bound, the rational rank is exactly 475.

Finally, choose those 475 equations and columns. The implicit function
theorem gives a local smooth nineteen-dimensional zero manifold for
them. It contains the exact nineteen-dimensional affine family just
constructed, so locally that manifold is precisely this affine family.
All remaining equations vanish on it. This proves the real local
statement. Algebraically, let J be the ideal of the affine family and
I the original equation ideal. Then I is contained in J. The rank minor
says that I generates the 475-dimensional conormal space J/mJ at the
rational point; Nakayama's lemma gives I_m=J_m. This proves the statement
about the rational local ring as well. QED.

Finite-stage meaning: this local family includes transient top-tail
coefficients in u. Such coefficients need not extend to all orders.
The result does not construct non-Killing germs or prove rigidity of
an open set with the second jet allowed to vary.

## 4. Reproduction and artifacts

From the repository root:

    SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/s0_point.py > swarm/X29/runs/s0_1_point_audit.txt 2>&1

The run takes a few seconds and invokes no nonlinear solver. Outputs:

* `runs/s0_1_rational_point.json`: complete nonzero original coefficients,
  expanded harmonic chi, W, low data and exact original-row check.
* `runs/s0_1_point_audit.json`: both modular model evaluations, active-core
  family checks, Jacobian ranks and explicit nonzero raw-minor certificates.
* `runs/s0_1_point_audit.txt`: concise reproduction log.

Evidence: exact rational identities plus exact finite-field nonzero
minors, with the characteristic-zero upper bound and dimension arguments
proved above. This is stronger than merely observing a solver's non-unit
output, but remains a result on one fixed second-jet slice and one local
finite-jet component.
