# X33 proved statements and their precise scope

These statements concern M19's Cartesian MHS one-system at **X24's fixed
generic rational second jet**, as displayed in `structure.md`. They do not
decide existence of a stage10 jet, a solution germ, or nested flux tori.

## 1. Polynomial lifting with no lost high-matrix rank stratum

Over Q, the guarded stage10 extension problem at this second jet has a
set-theoretically equivalent polynomial lifting with45 equations in45
effective parameters: it preserves the extension/existence locus after
forgetting terminal free coordinates, rather than identifying the entire
stage10 jet variety with that smaller zero set.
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
The ideal of its6-by-6 minors is precisely `(L)` over Q. Its7-by-7 minors
all vanish, since the matrix has rank at most six.

Complete elementary proof, exact matrix, kernel identities and determinant
coefficient: `second_transfer_theorem.md`. Its saved exact-Q extraction is
`runs/second_transfer_Q.matrix.json`, with all28 six-minors after deleting
the redundant pressure-kernel column in the
corresponding `.minors.json`. Two are nonzero constants times L; the other26
vanish identically. The written row reduction proves there is no further
rank drop on L=0. The fixed-seed identity

```
4L = G0^2 - B0 dot (grad(p+F/2)_0 cross gradG0)
```

is also derived there. It is not asserted as a universal formula at other
second jets or levels. This theorem is **n=6 only**. It says nothing by
itself about the stage10 high-matrix rank or later survival of the new mode.

An independent direct calculation now proves the **same pointwise ranks at
n=6,7,8**, all the second-transfer levels needed through stage10. The full
proof is `direct_transfer_theorem.md`: each matrix has a constant pressure
kernel, a six-minor equal to a nonzero constant times L, two independent
constant kernels on L=0, and a five-minor that is a nonzero constant there.
All210 affine-basis evaluations against the complete nonlinear equations
passed over Q, certifying the linearized operator identities by the proved
affine third-jet degree bound. There is still no assertion for arbitrary n.

Consequently the entire W-guarded problem splits exactly into two smaller
intermediate presentations: **27 rational equations in25 physical variables
on LW!=0**, and **30 polynomial equations in27 variables on L=0,W!=0**.
On the latter branch one terminal affine coordinate is absent from all
conditions, giving **26 effective variables** after forgetting that fiber.
Inverse guards
add one variable and equation each. These are presentation counts, not
dimensions or independence claims; both branches must be decided for a
full fixed-second-jet exclusion. The proofs and count bookkeeping are in
Sections5--6 of `direct_transfer_theorem.md`. The full stage10 finite-type
minor has not been assumed nonzero in either branch.

## 3. Exact fourth obstruction and uniform finite-type rank off L

The surviving level-six pressure direction, normalized by delta p6=x^6
and delta c5=12, has a constant nonzero fourth-transfer column at stage10
after quotienting the K9 first transfer and J8 second transfer on L!=0.
The first coefficient is15360. Every saved adjugate numerator equals the
verified determinant times its stated rational constant; no gcd inference
or sampled nonvanishing argument is used.

Complete proof and explicit13-vector: `pressure_fourth_theorem.md`;
independent source and identity audit: `pressure_fourth_audit.md`.
`pressure_fourth.py` retains the full29-parameter Z5 chart and checks every
linearized row through9 overQ; its stage10 coefficient extraction and
independent full-Model checks are in `runs/pressure_fourth_Q.*`.

It follows that the offL problem has **26 rational conditions in24 low
coordinates**, with denominators only powers ofL and nonzero constants.
This solves for the last pressure coordinate without a new guard.
Moreover EVERY Z5 point over this fixed second jet with L!=0 has full
stage10 homogeneous rank769, tail rank676, kernel dimension26, and zero
level-six kernel projection. This statement needs noW guard for its linear
algebra. It does not assert that X24's particular named769-minor is
nonzero everywhere, only that some maximal-rank minor is nonzero at each
point. The appropriate ambient-minor continuity gives the finite-type
germ implication as explained in the proof; a fixed-base chart must not
be differentiated as though second jets remained frozen under translation.

No inhomogeneous stage10 solution is established by these rank results.

There is now an exact description of the maximum-rank-drop locus on this
fixed-second-jet chart: **it is precisely L=0**. On that divisor, independent
tails beginning at levels7,8,9,10 have dimensions at least1,2,7,17, so the
high kernel has dimension at least27, full rank at most768, and tail rank
at most675. The later extra-transfer theorem below proves equality in
these bounds everywhere on the divisor. Every769-minor is a polynomial overQ in the polynomial Z5
chart and vanishes identically after a=4b+42; polynomial division therefore
shows that each minor is divisible byL. In particular X24's named
Delta!=0 patch is contained in L!=0, though that one minor can have
additional zeros offL. Complete proof: `pressure_fourth_theorem.md`,
Section6.1.

On L=0 the same explicit pressure representative has a constant nonzero
column after quotienting by T9 and the rank-five M8 image: its first entry
is138240/17. Although the extra level-seven mode remains in these rows,
one can still solve for the pressure coordinate using this constant
coefficient. Thus the effective complementary branch improves to
**29 polynomial conditions in25 variables**. No additional guard is used.
This is an affine elimination, not a claim that pressure cannot be canceled
by the extra mode or that the branch is finite type.
Proof: `pressure_on_divisor_theorem.md`; all14 coefficient identities and
matrix-annihilation checks are in `runs/pressure_on_divisor_Q.json`.

The remaining extra level-six and level-seven directions have now also
been resolved exactly. Their third-transfer columns admit constant row
combinations -7680 at stage9 and 53760 at stage10. At stage10 the
completed level-six pressure and level-seven extra columns admit a
constant two-row left inverse with diagonal entries -9600 and 53760.
Thus all three remaining effective higher coordinates can be eliminated
polynomially onL=0, with **27 polynomial conditions in23 low variables**
and no additional guard. Both modular inputs have now been explicitly
postprocessed with verified constant row operations to this23-variable
form; larger intermediate inputs remain available for lower-degree solves.

The same identities prove full high rank exactly768, tail rank exactly675,
kernel dimension27, and zero level-six kernel projection at EVERY Z5
point onL=0 over this fixed second jet. Together with the offL theorem,
the full high rank is exactly769 offL and768 onL. These pointwise
fixed-base ranks do not establish an ambient finite-type germ theorem
onL=0: nearby tail rank can increase to676. Proof and explicit constant
identities: `extra_third_on_divisor_theorem.md`; exact symbolic certificates
and all unprojected cleared-row checks: `runs/extra_third_L0_Q_n{6,7}.*`.

## 4. The divisor meets real earlier-compatible finite data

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

The full43-parameter system and both smaller branches are not decided
locally. The generators and interpretation of cluster results are in
`cluster/README.md` and `cluster/README_reduced.md`. Random affine
sections alone do not certify a dimension bound, and finite jets do not
construct fields.
