# X33 structural reduction: constant pivots before rational Schur complements

Author: X33 structure subagent. This is a written derivation from the accepted
M19 extension lemma and X24 transfer and pressure-tail lemmas. It is not a
computed stage-10 decision. No Python or CAS job was run for this note.

## 1. Setting

Fix X24's generic rational second jet:

```
p = x+x^2+2xy+3y^2-xz-yz-z^2 + higher,
B = (x+y+2z, -4x-2y+2z, 1+x+2y+z) + higher,
C = 2+p+higher, D=3+higher.
```

The normalization is B0=e_z, dp0=e_x, C0=2, G0=2, and normalized strain
H=[[4,-1,0],[-1,-4,0],[0,0,0]]. Thus magnetic symmetry is already excluded
for an actual germ on U with this second jet. The first-transfer factor in
X24 Theorem T2 is

```
(1+2*2^2)^2*4^2 + 4*2^2*(1+2^2)*(-1)^2 = 1376.
```

All statements below are over Q. They also apply over fields in which the
specific constant symbol and transfer pivots used in the construction are
invertible. Merely assuming characteristic greater than 11 is not sufficient
for every possible pivot choice: check its actual determinant modulo p.

Let K_n be the constant symbol kernel at level n. M19 gives dim K_n=n+7.
Let T_(n+1) be its first transfer to the degree-(n-3) compatibility polynomial
Phi_(n-3). X24 proves rank T_(n+1)=n and dim J_n=7 for n>=5 at this fixed jet.
Here J_n=ker T_(n+1). The rank is an exact-Q fact, not a sampled rank.

## 2. Polynomial model in 45 variables and 45 equations

X24's Z5 chart has 9 level-3 coordinates, 8 level-4 coordinates, and 12
level-5 coordinates. The level-3 and level-4 coordinates here are the
remaining coordinates after the earlier constant transfer eliminations.

At stage 6, split K5 as a 5-dimensional complement to J5 plus J5. Select
5 independent coordinate rows of T6. Solve those compatibility equations
for the complement coordinates, using only a constant invertible matrix.
Retain the one remaining compatibility equation. Then solve the level-6
symbol equations on fixed pivot rows, adding a free K6 vector.

Repeat this construction at stages 7,8,9,10. The counts are:

| New stage L | Previous kernel | Transfer rank | Junk | Compatibility rows | Rows retained |
|---|---:|---:|---:|---:|---:|
| 6 | 12 | 5 | 7 | 6 | 1 |
| 7 | 13 | 6 | 7 | 10 | 4 |
| 8 | 14 | 7 | 7 | 15 | 8 |
| 9 | 15 | 8 | 7 | 21 | 13 |
| 10 | 16 | 9 | 7 | 28 | 19 |

At the last stage it is unnecessary to retain J9, because it does not change
Phi6. It is also unnecessary to introduce K10: the complete compatibility
lemma guarantees that a level-10 solution exists once Phi6 vanishes.
The resulting variables are

```
j3 (9), j4 (8), j5 (7), j6 (7), j7 (7), j8 (7),
```

45 variables in total, with 1+4+8+13+19=45 polynomial equations. The lost
J9 and K10 directions are 7+17=24 free terminal directions. This count is
consistent with X24's additional two pressure tails below: they give two
further fiber directions inside the 45-variable model, so its count of
variables and equations should not be interpreted as evidence of finitely
many roots.

**Set-theoretic equivalence and the off-locus issue.** A symbol particular
solution formed from selected rows need not solve the other symbol rows at
arbitrary parameter values. Do not assert that those rows are polynomial
identities off the preceding compatibility variety. Inductively, at a common
zero of the previously retained equations, the lower jet is in Z_(L-1).
M19's complete extension lemma then states that the new level has a solution
if and only if Phi_(L-4)=0. The constant-pivot transfer elimination is
equivalent to exactly that condition. This proves the claimed equivalence
of zero sets by induction. Conversely, any genuine stage-10 jet decomposes
into the symbol particular solution and kernel at each stage and therefore
gives a zero of this model after its two terminal free groups are forgotten.
This argument alone does not identify the scheme-theoretic defining ideals.

When implementing with an off-locus Phi formula, its coefficient in the
newest K_n variables is the constant first-transfer map at the fixed second
jet. This follows directly from weighted order; no higher background
coefficients enter that derivative. It can also be checked explicitly by
differentiating the polynomial coefficient expressions. A safe implementation
should assert the constant-derivative and rank facts at every step.

## 3. Degree and affinity bounds

Give each remaining level-n parameter adjusted weight n-2, for n=3,...,8.
Thus the six blocks have weights 1,2,3,4,5,6. In the original jet equations,
give a level-n coefficient weight n-1, as in X24 core_design.md. A monomial
in a stage-L equation has original coefficient weight at most L-1. If it
contains r unfixed coefficients of levels n_i>=3, then

```
sum_i (n_i-2) <= L-1-r.
```

For a symbol solve at level L, all nonlinear monomials have r>=2 and adjusted
weight <=L-3; linear source terms are from lower levels and have weight
<=L-3 as well. The next-stage transfer equation can have adjusted weight
L-2, and solving its constant matrix preserves that bound. Induction gives
weight <=n-2 for every coefficient at level n after its next-stage absorbed
coordinates have been eliminated. The same weight accounting applies to
Phi: its degree-(L-4) coefficient has original coefficient weight <=L-1.
F0=1 makes inverse-series coefficients polynomial and preserves this bound.

Consequently the final stage-10 equations have adjusted weight at most 7.
They have ordinary degree at most 7 and block degrees at most

```
(7,3,2,1,1,1) in (j3,j4,j5,j6,j7,j8).
```

In particular all 21 variables in j6,j7,j8 enter **jointly affinely**: a
product of two of them would have weight at least 8. The nonlinear part
therefore has 24 variables (j3,j4,j5). This is a degree bound, not a prediction
of exact term counts, which should be recorded from the exporter.

These bounds recommend a block order with the affine variables first in an
elimination order, followed by j5,j4,j3, and auxiliary saturation variables
last or in an explicit elimination block depending on the solver. Ordinary
degrevlex may be better for F4; compare actual basis sizes before committing
to a large cluster computation.

## 4. Two further constant-pivot finite-tail gauges: 43 variables

X24 Lemma R proves that for n>=5 the leading vector

```
delta p_n=x^n, delta c_(n-1)=n*C0, delta B_(n-1)=delta d_(n-2)=0
```

extends homogeneously through levels n+1,n+2,n+3 on a stage-four background.
At stage 10, all variables starting at level 6 enter affinely. Hence the
tails with n=7 and n=8 act by exact affine translations on every nonempty
stage-10 fiber over the fifth jet. These are finite-jet tail translations,
not pressure-relabel symmetries of the full MHS equations.

For n=7 the leading profile change is delta c6=14. Use it to set c6=0.
The n=8 tail has delta c7=16 and does not change c6, so next set c7=0.
Every nonempty stage-10 fiber has a representative in this joint gauge.
The operations preserve levels <=6, W0, and every fixed-second-jet guard.
At each gauge, the relevant coefficient is affine in that level's junk
coordinates and has at least one nonzero constant derivative, since the
leading pressure-tail vector belongs to J_n and changes it by n*C0. Thus
one coordinate of j7 and then one coordinate of j8 can be eliminated using
only constant pivots. One can use the actual profile coefficients c6,c7,
rather than reconstructing the entire tail formula, provided the relevant
constant derivative is verified and the stated order is followed.

This yields 43 variables and the same 45 compatibility equations, of which
19 variables are jointly affine and 24 are nonlinear. The weight and degree
bounds above survive: solving the level-n gauge replaces a weight-(n-2)
coordinate by a polynomial of weight at most n-2.

The model before these two gauges has two-dimensional affine fibers over
the gauge quotient (with the two triangular tail actions). The retained
finite-type minor can depend only on the fifth jet, so these gauges also
preserve whether the X24 minor is nonzero. No assertion is made that any
finite jet in these models extends to an actual field.

## 5. Relation to the 29-variable Schur model and guards

The polynomial model retains auxiliary affine coefficients instead of
expanding the 769-by-769 determinant and its rational Schur complements.
Its construction uses constant pivots only, so it covers all stage-10 jets
over the fixed second jet, including the determinant-zero complement of
X24's finite-type chart. The only nonconstant physical guard is W0!=0.
G0 and the normalized-strain guard are fixed nonzero constants here; they
can still be included as explicit Rabinowitsch equations to meet the
requested export convention.

If the specific 29-variable finite-type patch is required, additionally
retain Delta!=0 for X24's selected minor. Do not silently replace that
minor by a different sampled rank assertion. However, a unit ideal for
the larger polynomial model saturated only by W0 is a stronger restricted
exclusion: it excludes the entire fixed-second-jet U slice and therefore
also the Delta!=0 patch. A nonunit ideal in the larger model does not show
that its components meet Delta!=0; test the minor or saturate afterward.

The normalized strain entries are already nonzero constants. Over complex
or finite fields, a norm-square saturation can discard nonzero isotropic
tensors in a variable-second-jet problem. That issue is absent at this fixed
jet for primes not dividing its specific norm square, but should not be
forgotten when generalizing the exporter.

## 6. Dimension probes and interpretation

Randomly fixing coordinates or adding random affine hyperplanes gives
useful restricted computations. A unit ideal for one such specialization
proves only that specialization is empty. It does not by itself bound the
dimension of the unspecialized affine variety: a nongeneric affine
hyperplane can miss a positive-dimensional component. The standard bound
dim V <=k-1 from empty intersection with k hyperplanes requires that those
hyperplanes be generic for V, or a suitable independently certified
genericity statement. Random finite-field trials supply evidence for that
premise rather than a proof.

For an exact generic-section computation, introduce algebraically
independent coefficients for the hyperplanes and work over the rational
function field, or use a dimension algorithm on the unspecialized ideal.
One should also remove the two pressure-tail directions before interpreting
random-section dimensions, or explicitly restore their two-dimensional
fibers when reporting the ungauged model.

A unit ideal modulo two primes establishes emptiness in those finite
characteristics. Its implication for characteristic zero remains CLAIM
level unless an exact-Q certificate or a valid integral lifting argument is
supplied. Empty fixed-second-jet slices do not settle other second jets,
and finite jets never by themselves construct local or toroidal fields.
