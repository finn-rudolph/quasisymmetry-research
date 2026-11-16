# Independent final audit of the L=0 extra transfers and modular elimination

Reviewed `extra_third_on_divisor.py`, its theorem and strengthened saved
n6/n7 certificates, `postprocess_extra.py`, its completed two-prime log,
and the relevant loader/substitution methods. No Python/CAS job was run
by this audit subagent. No mathematical blocker was found.

## Independent coefficient verification

The saved `.column.json` coefficient strings were parsed independently
as sparse polynomials. Multiplication by the common denominator 85
converted every coefficient to an integer. Exact integer accumulation
then verified, coefficient by coefficient, the six identities

```
n6: -136 q7 +12 q8 -27 q9 = -7680,
n7: 408 q7 -16 q8 +31 q9 = 53760,
n7: -9 q7 +5 q14 = 0,
n7: 192 q7 -16 q8 +31 q9 +120 q14 = 53760,
pressure: -9 g7 +5 g14 = -9600,
pressure: 192 g7 -16 g8 +31 g9 +120 g14 = 0.
```

The labels here are the saved original quotient-row labels. This
check uses the actual saved coefficient polynomials, not the summary
booleans, the claimed gcd, or a numeric evaluation. The n7 and pressure
files have the same quotient rows and the same constant five-minor.
Thus the simultaneous two-column diagonal identity is exact over Q.
The first displayed n7 identity and its pressure-separating companion
are both necessary: two separately nowhere-zero columns would not by
themselves prove their independence at every point.

## Construction and omitted freedom

The code constructs the additional leading vector in the exact direct
kernel basis, takes a complete first symbol response, cancels the second
compatibility by a solution in the constant next-first-transfer image,
then solves the entire next symbol system. It verifies all unprojected
cleared linearized rows after reconstruction. The constant solves check
every matrix row, not just pivot rows. The full-Z5 product-rule engine
retains enough base terms for these n6/n7 third transfers; remaining
coefficient weight is at most three. The observed disappearance of k5
is consistent with this bound and is not imposed by truncating them.

At stage n+3, differences between two extensions of the same leading
vector through n+2 start at n+1. Their leading coefficient must be in
the first-transfer junk, and their target image is precisely M_(n+1)
modulo T_(n+2). The implemented quotient removes both full images and
checks every M column is annihilated. Therefore the resulting column
is the complete third-transfer obstruction, without an omitted source
of later freedom. The pressure direction at the same leading level
already extends through this third generation and contributes zero.

The output label `earlier_original_rows_all_zero` should be understood
as unprojected **cleared** rows, as used by the implementation. For the
full homogeneous block over Z5, these have the same kernel as the
original E1,Q rows: F multiplication is triangular with F0=1, and
E1*dF,Q*dF have order at least nine for a variation beginning at level
six, beyond the degree-eight terminal E1,Q rows. This wording distinction
does not change any rank conclusion.

## Presentation and rank

On L=0, the already justified pressure gauges and omission of the
terminal extra n8 fiber leave 30 equations in 26 effective variables:
23 low, two n6 and one n7. The ET6 constant row eliminates the n6 extra
coordinate at stage nine. The pressure n6 column has zero rows through
nine, and later freedoms are removed by that stage-nine quotient.
Thus this first solve does not consume either of the stage-ten pair.
The two constant functionals at stage ten then solve pressure n6 and
extra n7 simultaneously. Complete these independent constant functionals
to an invertible row basis; three reversible unit solves remove three
equations and variables. The result is 27 polynomial equations in 23
low variables over Q, plus the independent W guard. No new polynomial
denominator occurs and no equation independence is implied.

For the homogeneous high block, ET6 removes the extra n6 leading part.
At stage ten the diagonal pair removes pressure n6 and any extra n7
which might otherwise compensate it. The n7 pressure line survives.
The subsequent associated leading spaces have dimensions two at n8,
seven at n9 and seventeen at n10, and all have complete responses to
the terminal stage. Distinct leading levels give independent tails.
Hence the full and tail kernels both have dimension
1+2+7+17=27, with zero level-six projection. The exact ranks are
795-27=768 and 702-27=675 at every Z5 point on this fixed slice.
No inhomogeneous stage-ten extension is assumed in this reasoning.

These rank identities are restricted to the fixed-second-jet L=0
slice. A persistent ambient 768-minor and the universal tail upper
bound 676 give only a possible difference 92, not the required 93.
Therefore the proof correctly withholds an ambient finite-type
conclusion on L=0. It also gives no zero-set dimension, stage-ten
existence or nonexistence, field, or torus.

## Modular postprocessor correctness

For a remaining high variable t, each input equation is verified
affine: e_j=a_j(z)t+b_j(z). The code coefficient-splits the a_j and
solves over F_p for constant multipliers lambda_j with
sum lambda_j a_j=1. It then checks this polynomial identity directly.
Consequently E=sum lambda_j e_j=t+r(z), and it verifies both the unit
derivative and vanishing of E after t=-r.

Choosing any j with lambda_j!=0 makes replacement of row e_j by E an
invertible constant row operation: its determinant is lambda_j. After
substitution E is zero and can be dropped. Conversely the other rows
and E recover the dropped original row by dividing by lambda_j. Thus
the procedure preserves the ideal/zero set with its affine solved
coordinate; it is stronger than merely retaining a consequence of
the original equations. Dropping any other identically zero substituted
rows is harmless. The code's selected dropped multiplier is an exact
nonzero residue at both primes.

`apply_one` substitutes the solution into every remaining equation and
the guard W. It checks that t has disappeared from all remaining
equations. The loader restores the completed zero-branch polynomial
system; no Laurent unit is introduced. The full input hashes and
exact row multipliers are retained in provenance. No reconstruction
of complete high jets is claimed by this terminal postprocessor.

The completed runs modulo 32003 and 32009 independently found and
verified the two constant combinations. Both outputs have 23 active
physical variables and 27 equations, maximum degree 13. Their solver
packages retain four guard auxiliary variables/equations, giving
27 variables and 31 equations as implemented; the minimal theoretical
presentation needs only the one variable W guard, giving 24 and 28.
The extra constant guard inverses do not change the physical zero set.

These exact finite-field export/elimination checks are distinct from
the rational structural theorem and from a Groebner decision. The
complete stage-ten zero set remains undecided unless a separate
completed solver certificate is obtained.
