# The remaining extra directions on L=0 have constant third-transfer pivots

Evidence: exact rational polynomial identities, independently constructed
linearized rows, and the finite-level proof below. The computation is
`extra_third_on_divisor.py`; the certificates are
`runs/extra_third_L0_Q_n6.json`, `runs/extra_third_L0_Q_n7.json` and their
`.column.json`, `.tail.json`, and `.factors.json` companions. The initial
two computations took 0.894 and 1.313 seconds. They retain the entire Z5
chart before checking that no fifth-jet parameter remains in the answer.

## 1. Setting and conclusions

Use precisely X24's fixed generic rational second jet and its polynomial
29-parameter Z5 chart. Write

```
a=k3_6, b=k3_7, L=a-4b-42, W=216-8a+16b.
```

Throughout this note impose L=0, so a=4b+42 and W=-16b-120. No statement
for another second jet or for arbitrary level n is made.

**Theorem ET.** The additional second-transfer survivor v6 is killed by
its third transfer at stage nine by a nonzero constant row combination.
The additional survivor v7 is likewise killed at stage ten. Moreover,
at stage ten the completed level-six pressure column and the completed
level-seven extra column have a constant two-row left inverse after
quotienting the later first/second-transfer images. None of these steps
requires W or any new polynomial denominator.

Consequently the full fixed-second-jet L=0 stage-ten extension problem
has a presentation by **at most 27 polynomial equations in 23 effective
low variables over Q**. Its physical variable guard remains W!=0;
adjoining a W inverse gives 28 equations in 24 variables. These are
presentation sizes, not dimensions or an existence decision.

At every point of this Z5 slice with L=0, including points where the
inhomogeneous extension is inconsistent, the 795-column high block has
rank exactly 768, its 702-column tail block has rank exactly 675, and
its homogeneous kernel has dimension 27 and zero level-six projection.
These pointwise statements do not prove an ambient finite-type theorem
for germs on L=0; Section 6 explains the limitation.

## 2. Complete construction of the two columns

Use the cleared residuals and their product-rule variations (1) in
`direct_transfer_theorem.md`. The implementation reuses the full-Z5
product-rule engine from `pressure_fourth.py`. The relevant background
coefficient weight is at most three, hence the third transfer needs at
most Z4. Keeping the full Z5 data avoids assuming cancellation; every
output is checked to be independent of all k5 coordinates.

Let Sigma_j be the full constant symbol, K_j its kernel matrix, T_j
its first-transfer matrix, and J_j a kernel basis for T_j, in the
exact direct bases of Theorem DT. For n=6,7 the additional leading
direction on L=0 is

```
K_n J_n v_n,  v_n=(n(n-1)/2,n,1,0,0,0,0).
```

First solve its entire level-(n+1) symbol response with the constant
right inverse. Next compute the level-(n+2) compatibility. It belongs
to im T_(n+1), since M_n v_n=0 on L=0. Solve this constant image equation
and add the corresponding K_(n+1) correction. Then solve the full
level-(n+2) symbol response. All unprojected cleared linearized rows at levels
n,n+1,n+2 are verified to vanish after reconstruction. The saved tail
files give the resulting global Cart10 columns as exact polynomials.

At target level n+3 apply the complete compatibility map Ccal, obtaining
Phi of dimension 21 for n6 or 28 for n7. First quotient by the constant
image T_(n+2), of rank n+2. This gives 13 or 19 rows. The remaining
freedom beginning at n+1 has image M_(n+1); it has rank five on L=0.
Use its previously certified constant five-minor to quotient again.
The determinants are

```
n=6: -59880970911744000,
n=7: -2934167574675456000.
```

For a selected square A, the quotient row at an unselected index i is
`y_i-M[i,J] adj(A)y_I/det(A)`. The script verifies A adj(A)=det(A)I
and verifies that every resulting row annihilates all seven columns
of M, not merely the five selected columns. Rank five and the number
of independent rows show this is the full quotient by that image.

The final column dimensions are 8 and 14. Changes in earlier particular
responses alter these columns only by the later images just removed;
thus they are the complete third-transfer obstruction columns. This
also accounts for all possible later homogeneous corrections. The
pressure direction at n already extends through n+3 and contributes
zero there.

Every operation uses polynomial arithmetic and nonzero rational
constant inverses. The script additionally compares the exact product
rule with the full nonlinear `Model.residual` finite difference at the
rational chart point a=42,b=0, other parameters zero. The point check
is an independent implementation check, not the proof of a polynomial
identity. The latter retains all independent low parameters.

## 3. Explicit constant row identities

Write q_r for a final coefficient whose label in the saved
`quotient_rows` is r. These are original quotient row labels, not
zero-based positions in the shortened array. Set h=k3_9, z=k4_8 and

```
T=24k3_1-72k3_3+38k3_4 b+153k3_4+84k3_5 b+542k3_5,
C=T-1456b^2-11868b+8h+264z-7130,
A=3T-5232b^2-20868b+72h+2088z+149578,
B=11T-16592b^2-120724b+120h+3768z+35570,
D=T-304b^2-31516b-56h-1464z-235066,
E=7T-11056b^2-68340b+104h+3144z+121058.
```

The exact saved n6 column has

```
q7=-(30/17)A, q8=-30B, q9=-120C.
```

Expanding the displayed polynomials gives

```
2A-3B+27C=-64,
-136q7+12q8-27q9=-7680.                         (ET6)
```

The exact saved n7 column has

```
q7=(105/17)D, q8=-210E, q9=-840C, q14=(189/17)D.
```

Here expansion gives

```
3D+4E-31C=64,
408q7-16q8+31q9=53760,
5q14-9q7=0.                                    (ET7)
```

All monomial terms cancel in the first identities; the surviving
constants are respectively
`2*149578-3*35570-27*7130=-64` and
`3*(-235066)+4*121058+31*7130=64`.
The script checks the corresponding identities on the full polynomials
before recording their row weights and constant values. Therefore both
third-transfer columns are nonzero at every low-chart point on L=0.
The earlier output gcd=1 is unnecessary for this conclusion: the
explicit constant combinations prove that their coefficient ideals
are the unit ideal, not just that their coefficients are relatively prime.

## 4. Simultaneous pressure and extra-direction elimination

For n7 the row convention and constant M8 minor are identical to those
in `pressure_on_divisor_theorem.md`. The completed n6 pressure column g
in that quotient has, in particular,

```
g7=9600/17, g8=g9=0, g14=-15360/17.
```

Apply the two constant row functionals

```
R_pressure = -9 row7 + 5 row14,
R_extra = 192 row7 -16 row8 +31 row9 +120 row14.
```

Equations (ET7) give the exact two-column identity

```
                     [ g  q_n7 ]
R_pressure                 [ -9600     0 ]
R_extra                    [     0 53760 ].     (PAIR)
```

For instance R_extra is the unit functional in (ET7) plus
24 R_pressure. The latter kills q_n7 and subtracts its pressure
coefficient 230400. Thus the two columns remain independent at every
point, including any common-zero loci of individual displayed entries.
The script checks (PAIR) against the saved exact pressure certificate
and confirms the same row labels and determinant before comparison.

This addresses the caveat in the earlier pressure-only theorem: the
extra level-seven direction cannot cancel the pressure obstruction.
No new divisor or W denominator is needed to separate them.

## 5. Polynomial presentation and exact pointwise ranks

Begin with the previously proved L=0 presentation by 30 polynomial
conditions in 26 effective variables, after dropping the free terminal
n8 coordinate. Its variables consist of 23 low coordinates, two n6
survivors (pressure and extra), and one n7 extra survivor. All high
variables are jointly affine: each has weight at least five, whereas
stage-ten rows have weight at most nine. The polynomial tail changes
of coordinates above are triangular and use constant invertible leading
bases. They are legitimate globally on this entire branch.

At stage nine (ET6) solves the n6 extra coordinate with coefficient
-7680; the pressure coordinate and later freedom disappear from this
row by construction. Substitute that expression. At stage ten (PAIR)
solves the two remaining high coordinates with diagonal coefficients
-9600 and 53760. Complete each selected row functional to an invertible
constant row transformation before deleting its solved equation. These
operations preserve the extension problem and use only rational
constants, leaving at most 27 polynomial conditions on the 23 low
coordinates. Compatibility equations that vanish or become redundant
may be retained, which is why this is a presentation bound.

For the homogeneous high kernel, the first two transfers reduce its
possible level-six leading part to pressure and extra. Equation (ET6)
kills the extra at stage nine. At stage ten (PAIR) kills the remaining
n6 pressure and any n7 extra that could compensate it. Hence the
level-six projection of the full kernel is zero, and its level-seven
leading part is precisely the one pressure line that extends through
ten. Subsequent associated leading spaces have dimensions 2 at level
eight, 7 at level nine, and 17 at level ten, by Theorem DT and the
complete first transfer. All these tails exist, and their distinct
leading levels make them independent. Thus

```
dim ker M = dim ker A_tail = 1+2+7+17=27,
rank M=795-27=768, rank A_tail=702-27=675.
```

This proves the assertions for the homogeneous affine block at every
Z5 point on L=0, whether or not the inhomogeneous high extension is
solvable. Combined with the off-L theorem, the full high rank on this
fixed slice is exactly 769 off L and exactly 768 on L. The divisibility
of all restricted 769-minors by L remains as proved in Corollary PD of
`pressure_fourth_theorem.md`.

## 6. Exact scope and remaining computation

There is no new denominator guard, but the nonlinear 27-equation low
system has not been solved. The presently exported larger zero-branch
inputs remain valid; this theorem does not say that an existing exporter
has already implemented these constant combinations in its own row basis.
The identities are characteristic-zero statements; modular packages
must independently check that each used constant remains a unit.

Uniform rank on this fixed-second-jet slice does not imply a local
ambient finite-type theorem on L=0. Nearby variable-base jets may have
tail rank 676; persistence of a 768-minor alone then does not give the
required full-rank minus tail-rank difference 93. The off-L maximal-rank
argument uses a 769-minor and is different. No ambient regularity,
formal solution, MHS field, or compact nested torus follows here.
