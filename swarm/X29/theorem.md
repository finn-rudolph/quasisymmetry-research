# X29 proved statements and scope

## 1. Complete zero-strain second-jet projection over the reals

Use the invariant vacuum normalization

    B0=e_z, u0=(0,a,1),
    Hess chi=[[0,h,k],[h,0,0],[k,0,0]],
    Du=[[0,r,ah+k],[t,0,0],[-ah-k,0,0]].

Let s=(r+t)/2 and W=2kg, where grad G=(0,g,-ag), F=|B|^2,
G=B(F). The equations are Delta chi=div u=0, [u,B]=0, u.B=1,
with chi odd and u anti-invariant under (x,y,z)->(x,-y,-z).

**Theorem (characteristic-zero proof).** Every real second jet with s=0
extends to a real analytic invariant vacuum germ with an affine Killing
witness. A continuation with W!=0 exists if and only if k!=0 and
(a!=0 or h!=r). When a!=0, W can be prescribed arbitrarily. At a=0,
every stage-three jet, regardless of s, has W=4k^2(h-r).

Complete proof: `degenerate_analysis.md`, Lemma A and Theorem B. It uses
analytic flow coordinates for the affine Killing field, the analytic
Cauchy-Kowalevski theorem for the reduced elliptic harmonic equation,
and parity averaging. An explicit odd harmonic invariant cubic varies
W freely at a!=0. Four exact witnesses, including a polynomial one,
are in that file, Section C. These witnesses have Euclidean symmetry;
none satisfies the nonsymmetric nested-torus target.

**Exact rational point and local dimension.** On the specific second jet
(1,1,1,1,-1), `s0_point_theorem.md` proves a rational invariant L11 point
with W=-4 and a smooth nineteen-dimensional full fixed-slice solution
germ. All1166 original equations vanish exactly. The Jacobian on494
remaining invariant columns has exact-Q rank475: saved nonzero minors
at two primes give the lower bound, and an explicit19-dimensional
affine family gives the matching upper bound. Both modular active cores
contain a smooth7-dimensional coordinate family at the corresponding
point. The twelve omitted affine coordinates explain19=7+12. Other
components away from this point remain unclassified. High finite-jet
tails in this family need not extend to actual fields.

In particular, the full W!=0 invariant stage-eleven variety is not empty.
A proposed exclusion must restrict to nonzero strain or distinguish
the low nonsymmetric part. Zero strain at the base point alone does not
assert that every finite jet there has a Killing continuation.

## 2. Validity of the selected-parameter models

`parametric_model.py` retains the prescribed free low parameters during
every elimination. Its substitutions divide only by constants or
monomials whose inverse relations are explicitly present. Exact top
symbol row operations and their denominators are recorded. The a=0
symbol has the same dimension as the a!=0 symbol, by the separate
complete proof in `degenerate_analysis.md`, Section D.

The equivalence proof is the usual reversible linear elimination in the
localized polynomial ring: each solved equation is x-f=0 after dividing
by a unit, substitution gives an isomorphism of quotient rings, and
invertible row operations preserve the generated ideal. A compatibility-
only final stage retains the full symbol cokernel, hence is equivalent
to existence of a highest-level response. No unlisted polynomial is
inverted. These operations do not imply existence or emptiness by
equation counting.

Exact-Q stage-six audits for free s, free (h,s), and free a reconstruct
jets and verify all 196 full original equations identically, including
the rows excluded by parity. See `parametric_check.py` and
`runs/parametric_check_{s,hs,a}_p0.json`. Higher-stage results require
their separate computation records.

## 3. Finite-field results are claims, not real exclusions

The slice (a,h,k,r,t)=(2,1,1,1,2), W!=0, has invariant stage-eleven
unit ideal over F32003 and F32009 (exact msolve Groebner calculations).
This is a CLAIM restricted to those algebraic closures and that slice.
It gives no exclusion over Q or R without a characteristic-zero
certificate. `runs/sweep1.json` records the inputs and solver status.

The entire parameter line a=0,h=k=1,r=2,t=2s-2,s!=0 (W=-4) also
has unit invariant stage-eleven ideal over both algebraic closures.
Its exact-Q equations are in `runs/a0_s_Q_L11.json`; reversible
constant compaction gives `runs/a0_s_Q_L11_compact.json` (7variables,
33equations). Both msolve calculations complete in about5.5seconds.
This is still a finite-field CLAIM, not a Q/R exclusion. The separate
s=0 fiber has real analytic existence by Section1.

All final experiment scopes, resource limits, and open strata will be
collected in `result.md` when the lane ends.
