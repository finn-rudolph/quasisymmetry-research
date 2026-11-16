# X33 proved statements and their precise scope

These statements concern M19's Cartesian MHS one-system at **X24's fixed
generic rational second jet**, as displayed in `structure.md`. They do not
decide existence of a stage10 jet, a solution germ, or nested flux tori.

## 1. Polynomial lifting with no lost high-matrix rank stratum

Over Q, the guarded stage10 locus at this second jet has a set-theoretically
equivalent polynomial lifting with45 equations in45 effective parameters.
Its equations have degree at most7;21 parameters occur jointly affinely.
The universal finite pressure tails permit the gauge c6=c7=0, giving43
effective parameters,19 jointly affine. Only constant nonzero pivots are
used in this lifting. The sole variable physical guard is W!=0; retaining
all high-matrix rank strata avoids any need to invert X24's769-minor.

Proof: `structure.md`, Sections1--4, gives the complete inductive construction
and degree proof; `audit_reduction.md` independently checks the zero-set
induction for denominator-cleared rows, the constant pivots, and the finite
tail gauges. At stageL=6,...,10 the first-transfer ranks are5,6,7,8,9 and
the unabsorbed counts are1,4,8,13,19. The final seven junk and17 symbol
coordinates are absent from all compatibility equations. Two additional
pressure-tail directions start at levels7,8; their leading profile
coordinates are14 and16, allowing the two triangular gauges. These are
finite-stage fiber translations, not a pressure relabelling symmetry of
MHS and not a gauge justified at stage11.

The polynomial model covers the full fixed-second-jet slice, including
Delta=0. Its emptiness would imply emptiness of X24's smaller minor chart.
A nonempty component does not by itself meet Delta!=0 or extend further.

## 2. A new exact second-transfer rank divisor

Write a=k3_6,b=k3_7 in X24's chart, and put

```
L=a-4b-42,   W=216-8a+16b.
```

The reduced level6-to-level8 second-transfer matrix has rank6 exactly when
L!=0, and rank5 everywhere on L=0. Its generic constant kernel is the
pressure direction `(1,0,0,0,0,0,12)`. On L=0 the independent additional
kernel vector is `(0,1,5/2,10/3,5/2,1,-2)` in the named junk coordinates.
The maximal-minor ideal is precisely `(L)` over Q.

Complete elementary proof, exact matrix, kernel identities and determinant
coefficient: `second_transfer_theorem.md`. Its saved exact-Q extraction is
`runs/second_transfer_Q.matrix.json`, with all28 maximal minors in the
corresponding `.minors.json`. Two are nonzero constants times L; the other26
vanish identically. The written row reduction proves there is no further
rank drop on L=0. The fixed-seed identity

```
4L = G0^2 - B0 dot (grad(p+F/2)_0 cross gradG0)
```

is also derived there. It is not asserted as a universal formula at other
second jets or levels. This theorem is **n=6 only**. It says nothing by
itself about the stage10 high-matrix rank or later survival of the new mode.

## 3. The divisor meets real earlier-compatible finite data

The third-chart slice a=42,b=0 with the other seven k3 parameters zero has
L=0 and W=-120. It admits a rational polynomial family of stage7 jets over
Q. Thus the new transfer divisor is not removed by the stage7 conditions
or by the real rank-two guard.

Proof by explicit polynomial construction: `degenerate_control.py` starts
from X24's exact Z5 chart, performs the full constant-pivot level6 and7
extension, and leaves no consistency equations. It then recomputes **all**
denominator-cleared residual coefficient polynomials through stage7 over Q
and verifies they vanish identically. F0=1 makes the cleared and original
systems equivalent. The coefficient polynomials and their reconstruction
are saved in `runs/sliceL0_Q_Z7.*`; `runs/degenerate_control.json` records the
identity check. Setting the remaining free parameters to zero gives a
rational point, proving nonemptiness. This is an exact polynomial identity
check, not floating-point evidence.

## Unproved computations kept separate

The two prescribed third jets with (a,b)=(0,0) and(42,0), other k3=0,
have no stage10 extension **over the algebraic closures of F_32003 and
F_32009**, according to safe-input msolve unit bases. These are restricted
modular CLAIMs for characteristic-zero purposes. No rational Bezout
certificate has been obtained: two bounded Singular attempts timed out.

The full43-parameter system is not decided locally. The generator and
interpretation of cluster results are in `cluster/README.md`. Random affine
sections alone do not certify a dimension bound, and finite jets do not
construct fields.
