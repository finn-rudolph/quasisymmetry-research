# A further polynomial elimination on the L=0 branch

Evidence: exact rational polynomial identities and the finite-level
linear-algebra proof below. The computation is `pressure_on_divisor.py`;
its completed certificate is `runs/pressure_on_divisor_Q.json` (0.241
seconds). This theorem concerns X24's fixed generic second jet only.

This is a valid intermediate reduction. The later
`extra_third_on_divisor_theorem.md` resolves the two remaining directions
and strengthens the result to 27 polynomial equations in 23 low
variables. Its simultaneous diagonal certificate also resolves the
possible pressure/level-seven cancellation discussed below. No ambient
finite-type conclusion on L=0 is inferred by either result.

## Statement

In X24's Z5 chart put a=k3_6, b=k3_7 and impose

```
L=a-4b-42=0, so a=4b+42 and W=-16b-120.
```

**Theorem.** The stage-ten extension problem on this branch has a
presentation by at most **29 polynomial equations in 25 effective
variables over Q**. The only variable guard is W!=0. Adding its inverse
coordinate gives 30 equations in 26 variables. These are presentation
counts, not dimension claims or a decision of the zero set.

The new step solves the level-six pressure coordinate using a nonzero
constant coefficient. The extra level-six and level-seven directions
remain. In particular this theorem does not assert that the full high
kernel has zero level-six projection or that the L=0 branch is finite
type.

## Exact coefficient calculation

Use the completed level-six pressure tail of
`pressure_fourth_theorem.md`, normalized by delta p6=x^6 and delta
c5=12. Its exact linearized residual vanishes through stage nine on
the entire 29-parameter Z5 chart, including L=0. Let Phi be its saved
28-component stage-ten compatibility column. Let Q be the same
19-by-28 constant left quotient of the rank-nine first-transfer
matrix T9 used in that theorem. Put y=Q*Phi and let M8 be the saved
19-by-7 second-transfer matrix in this same row convention.

Substitute a=4b+42 before taking any inverse. By Theorem DT the matrix
M8 has rank five at every b. Choose

```
I=(0,1,2,3,4), J=(0,1,3,4,6), A=M8[I,J],
d=det(A)=-2934167574675456000.
```

This determinant is a nonzero rational constant on the entire branch.
For the remaining row indices i=5,...,18 define

```
N_i=d*y_i-M8[i,J]*adj(A)*y_I,
g_i=N_i/d.
```

The script checks A*adj(A)=d*I and checks that this quotient annihilates
**every** column of M8, including the two redundant columns. These
identities and rank five prove that the quotient is exactly the
quotient by the full M8 image, rather than a test against five
arbitrarily selected columns. Its exact result is

```
g=(138240,76800,9600,0,0,0,0,0,
   24576,-15360,-20480,-7680,-1536,-128)/17.
```

For example the first numerator is the constant
`-23859960324890296320000`, equal to d*(138240/17).
Every entry has been computed over Q with all independent low-chart
coordinates retained in the saved Phi. This audit separately checked
all fourteen saved numerator/minor ratios by exact integer multiplication.
Consequently the augmented
matrix [M8 | y] has rank six at every point of L=0: M8 has rank five
and its quotient takes y to the nonzero constant vector g. A
nonvanishing gcd or a sample evaluation is unnecessary here; the
individual first coordinate is a unit in the coefficient ring.

This is a separate calculation with a constant five-square minor.
It does not cancel the off-L determinant and then specialize a
rational formula at its pole. In particular it makes no invalid
use of the off-L 13-component quotient on L=0.

## Polynomial elimination and count

The direct second-transfer theorem gives 30 polynomial equations in
27 retained variables on L=0, after the two finite pressure gauges.
The extra level-eight second-transfer kernel is a free terminal
fiber coordinate and can be omitted, leaving 30 equations in 26
effective variables. These divide as

```
23 low coordinates + 2 level-six survivors + 1 level-seven survivor.
```

Choose one of the two level-six coordinates to be the pressure
coordinate t with leading delta p6=x^6. Its completed response
through nine is the one used to construct Phi. This is a polynomial
choice over the branch: all prior inverses have nonzero constant
determinants there, and the displayed pressure tail and its symbol
responses are polynomial in the low chart. The needed change of
higher coordinates is triangular with constant invertible diagonal.
If the two raw profile gauges require adjustment, add the level-seven
and level-eight pressure tails; these extend through ten and hence
do not change the stage-ten coefficient column.

All earlier compatibility equations are independent of t because
the chosen tail solves every row through nine. After quotienting
the late images at stage ten, the final fourteen equations have
the form

```
g_i*t+r_i(z,s,v)=0.
```

Here z denotes the 23 low coordinates, s is the remaining level-six
direction, and v is the additional level-seven direction. In
particular r_i is allowed to depend on v. The high block is jointly
affine, so the computed coefficient g is unchanged by the other
higher coordinates. Since g_0=138240/17, the first equation solves

```
t=-(17/138240)*r_0(z,s,v).
```

Substitution removes one variable and one equation using only a
nonzero rational constant. Thus the result is polynomial over Q
with 25 effective variables and 29 equations. The remaining
coordinates may be taken as 23 low coordinates, one level-six extra
direction and one level-seven extra direction. Earlier equations
may be redundant or vanish identically; retaining them validates
the stated upper bound on the number of equations. All operations
are reversible for the extension/existence problem after forgetting
the previously identified terminal fibers. W is unchanged. QED.

An exporter using a different row or junk basis must implement the
stated transformations or directly verify a nonzero constant pivot
in its own equations. This theorem does not authorize dividing an
arbitrary raw coefficient merely because the abstract column is
nowhere zero.

## Scope of the quotient

The additional level-seven survivor on L=0 can have a nonzero
stage-ten image. It was intentionally not removed in this probe.
That does not obstruct the affine solve above: its coefficient
enters r_i and stays as a variable on the right-hand side. It does
prevent interpreting g as the complete fourth-transfer obstruction
after all possible later corrections. A combination of pressure
and the level-seven extra direction might still lie in the full
homogeneous kernel. The extra level-six direction also remains
unanalysed at its later transfers by this pressure-only computation.
The subsequent extra-transfer theorem removes the n6 extra at stage
nine and supplies a constant two-row left inverse for the n6 pressure
and n7 extra columns at stage ten, so this possible cancellation is
now excluded by that additional certificate.

Therefore no full high-block rank, finite type, stage-ten emptiness,
formal extension, real field or compact flux surface follows from
this theorem alone. The characteristic-zero polynomial proof is
separate from subsequent modular exports and solver attempts.
