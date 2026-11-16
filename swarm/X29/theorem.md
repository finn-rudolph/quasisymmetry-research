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
(a!=0 or h!=r). When a*k!=0, W can be prescribed arbitrarily. At a=0,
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

## 3. A fixed nonzero-strain second jet is excluded in characteristic zero

**Theorem (exact rational certificate).** In the normalization above, the
second jet (a,h,k,r,t)=(0,1,1,2,1) admits no invariant stage-ten completion
over any characteristic-zero field. In particular there is no stage-eleven
completion or real analytic germ on this slice. Here s=3/2 and every
stage-three completion would have W=-4, so the rank-two guard is automatic.

The source-to-certificate proof is `rational_exclusion.md`; the abstract
linear-algebra argument is `dual_certificate.md`. The five-variable,
ten-equation exact-Q model `runs/a0_alt_Q_L10.json` is a reversible fiber
of the a=0 parameter-line model. Its fixed multiplier matrix has 2765 rows
and 3457 columns. A 2614-square minor has determinant 5180 modulo32003.
All151 independent rational left relations have been reconstructed and
verified exactly against every column; they also annihilate the constant
right-hand side. Consequently the rational matrix has rank2614 and the
constant is in its image: 1 belongs to the rational equation ideal.
This is a characteristic-zero certificate, not an inference from unit
ideals at several primes. The saved certificate passed a separate
`--verify-only` run. It excludes this fixed second jet only.

## 4. Finite-field results are claims, not real exclusions

The slice (a,h,k,r,t)=(2,1,1,1,2), W!=0, has invariant stage-eleven
unit ideal over F32003 and F32009 (exact msolve Groebner calculations).
This is a CLAIM restricted to those algebraic closures and that slice.
It gives no exclusion over Q or R without a characteristic-zero
certificate. `runs/sweep1.json` records the inputs and solver status.

All six seeded rational generic slices in `runs/random_sweep.json` also
give the unit ideal at both primes (twelve completed calculations).
The exact tuples and individual statuses are saved there. They provide
finite-field claims on those fibers, not a classification of the generic
second-jet locus.

The entire parameter line a=0,h=k=1,r=2,t=2s-2,s!=0 (W=-4) also
has unit invariant stage-eleven ideal over both algebraic closures.
Its exact-Q equations are in `runs/a0_s_Q_L11.json`; reversible
constant compaction gives `runs/a0_s_Q_L11_compact.json` (7variables,
33equations). Both msolve calculations complete in about5.5seconds.
This is still a finite-field CLAIM, not a Q/R exclusion. The separate
s=0 fiber has real analytic existence by Section1.

The final experiment scopes, resource limits, and open strata belong in
`result.md`; the working evidence ledger is `restart_summary.md`.

On the umbilic fixed second jet (1,0,1,1,1), the additional W=-2 fiber
has unit L11 ideal at both primes, after exact constant-affine compaction
to62 equations in12 variables. See `runs/h0_Wm2_p32003.json` and the
corresponding32009 model and solver answers. This is a finite-field
CLAIM only. The complementary W+2!=0 chart is explicitly localized;
`h0_split_analysis.md` and `h0_unit_check.py` prove and independently
audit its stage-seven reduction. No final-stage conclusion is implied
by that lower-stage audit.

The restart strengthens this same **W=-2 fiber** to a stage-ten
finite-field CLAIM at both primes. The early-fiber exact-Q source
`runs/restart_cert_h0_Wm2_Q_L10.json` has seven variables and twenty-two
equations. `restart_h0_fiber.md` and `runs/restart_h0_chain_audit.json`
check the rational affine-elimination chain and actual reduced solver
inputs. The completed two-prime unit computations still do not prove
emptiness over Q or R. The full umbilic second jet is not excluded.

## 5. Restart: exact representation reductions and necessary final rows

The preprojected/dynamic-context exporter changes representation only.
`restart_reduction.md` proves that scalar symbol row combinations can
be applied to the bilinear coefficient dictionary before polynomial
evaluation, and that deleting variables absent from every reconstructed
coefficient and residual preserves the polynomial system. Protected low
coordinates and units are retained; later kernel coordinates are restored
in their original order. Exact checkpoints preserve the field, parameters,
guards, reconstructed jet and residuals. Independent checks in
`restart_audit.py` verify all196 original unfiltered stage-six equations
over Q and equality of the original/compacted/resumed stage-seven cores.
These are exporter/equivalence results, not exclusions of parameter loci.

`restart_genuine.md` proves a separate **necessary-condition lemma**:
with B0=e_z, harmonic chi, e_dot=u.grad chi-1 and e_br=[u,grad chi],
every invariant stage-L completion annihilates the odd degree-(L-4)
coefficients of Delta(partial_z e_dot+e_br,z). The level-L unknowns cancel
identically: their contribution is 2(u0.grad)partial_z Delta chi_L=0.
At L11 there are20 such coefficients. No rank or strain hypothesis is
needed. `restart_genuine.py --audit` checks the literal operator-times-
symbol product exactly over Q. Its exported models are explicitly marked
NECESSARY ONLY: a unit ideal excludes completion; a nonunit ideal alone
does not construct a completed jet.

## 6. Umbilic scope correction

The finite-field exclusion reported in Section4 for (1,0,1,1,1) is
restricted to **W=-2**. The complementary W*(W+2)!=0 model has not been
decided. Its old solve was interrupted, and the restarted p32003 solve
timed out after180seconds. The unqualified umbilic wording in the
orchestrator's pre-restart X29 referee summary is therefore too strong;
a correction was posted on the bulletin. No full umbilic exclusion is
used in this lane's conclusions.

## 7. Exact generator reduction in the W=-2 fiber

`restart_h0_redundancy_proof.md` proves a separate ideal-equivalence
lemma for the exact-Q stage-ten source of Section4. All eight quartic
generators are affine polynomial combinations of its two retained cubic
generators. The literal rational identities are saved in
`runs/restart_h0_redundant_reduced.certificate.json` and passed a second
execution. Deleting them reduces twenty-two generators to fourteen,
preserving the ideal over Q and at both recorded good primes. It also
preserves every degree-D Macaulay column span for D>=4, using the fixed
Q-source degree bounds also in finite fields, because the
replacement multiplier has degree at most one. No coordinate is fixed
and no new polynomial is inverted.

This lemma is a representation result, not a new exclusion. Bounded
Macaulay computations over F32003 found ranks 1999 versus 2000 at D8
and 4608 versus 4609 at D9 after adjoining the constant column. Thus
these supports do not contain an identity over that prime. Neither a
nonunit ideal nor a characteristic-zero conclusion follows. The known
finite-field unit computation can require a higher-degree identity.
