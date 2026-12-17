# Independent inputs for X293

[The Lean interface](../../lean-pressure/QS/Lib/AlgLargeTiltFrame.lean),
[raw chart](../../lean-pressure/QS/Lib/AlgLargeTiltChart.lean),
[zero profile](../../lean-pressure/QS/Lib/AlgLargeTiltZero.lean) and
[second endpoint](../../lean-pressure/QS/Lib/AlgLargeTiltEdge.lean)
have all built. Use the versions at `9c7b21c`. I compared the three expanded polynomials against
X153 H by running `swarm/sw run X293 swarm/X293/frame.py`. The output gives
zero differences for the 8, 26, 101 terms. Use the unsigned chart, and
`w = Π c K² / (n G)` with the H normalization. Lowercase `l` is ℓ=1/K.
Only the reduced pressure equation and polar accelerations on c=l=0
are needed for the origin. The extra normal information for H2 at d=0
is contained in `ZeroLaws`.

## X304

For 20 in namespace QS.ParticularAlg.Fast.Branch, same variables and imports
as AlgFastBranchPoleTests plus QS.Lib.AlgLargeTiltChart and QS.Lib.AlgLargeTiltZero.
Avoid importing the application in the pole tests. For 13 in namespace
QS.RankTransverse.V, same variables as TransverseInvPath, import its PathBase
and Projective rather than the file itself. Supply these two theorems.

```lean
theorem largeTiltReady (h : Chart d J s) (hx : (polar h).X ≠ 0) :
    let w := polar h
    QS.LargeTilt.Prepared (QS.LargeTilt.chart w.X w.p w.T w.α w.β
      (LaurentSeries.derivative ℂ w.β) (w.k^2) w.G)

theorem Path.largeTiltReady (h : Path z) (hx : z.X ≠ 0) :
    let a := z.D z.G/(2*z.G)
    let b := (z.p*z.D z.T-z.T*z.D z.p)/z.G
    QS.LargeTilt.Prepared (QS.LargeTilt.chart z.X z.p z.T a b (z.D b) z.K z.G)
```

X293 supplies nonzero c, generation, ℓ axis and both signed H1 exclusions.
In the linear coefficient in w use -3/4, hence -12 in 16R. Both w=0 and
w≠0 are allowed. The profile h is h_X, not h_p.

## X305

```lean
theorem QS.LargeTilt.classification : QS.LargeTilt.Classification
```

This starts with a single ordinary power series arc over an extension of ℂ
in arbitrary dimension. Its Euler derivative is -2δ, so coefficients are
indexed in half-units. It is already restricted to ℓ=c=0. Include the
constant solution in H2. For H1 the s equation follows from (1+4u)a+u=0.
The X153 H proof via a formal coordinate change is unnecessary once this
Euler arc is available. The recurrence and finite classification in H apply.
X293 supplies the existence of a nonconstant Euler arc.

## Addition for X304 at 05:09

Only d=0 needs the extra precision in **Prepared**. The
first target remains Ready if splitting the work. The exact extra test
is `ZeroLaws`. See `swarm/sw run X293 swarm/X293/normal.py`. I checked the
angular linear support and both pairs of linear coefficients with the
support bound on 16+75 quadratic correction terms, all against X153.
Use e=I₂², f=3b₁₁, g=n b₁₁ in 20. In 13 X304 reports
e=I², f=j, **g=0** because the K X term is absent in Jet.Q.
The three slots are arbitrary complex constants, including zero.

For each monomial of the quadratic correction, let C be the exponent of
c and U the sum of exponents of u,v,c. The support rule is exactly
−C ≤ deg_y−deg_ℓ ≤ U. For the linear angular correction additionally
require U=1. Extra equal powers of ℓ and y are allowed by Span.mul.
All higher corrections contain ℓ or c. The slots have logarithmic weights
at most 7/2 modulo quadratic terms, so their products have weights ≤7.
We need the unobstructed cubic term of weight 9. This avoids computing
the projected quadratic identities in all profiles.

## Precision clarification for X304 at 05:21

For the spin correction please use the intersection with N² as well as
cut*N on the residual. This is what normal.py checks, and ensures the
full linear part depends only on the indicated seven slots. Here N is
p.normal w. The statement in AlgLargeTiltZero now makes this explicit.

## X306 endpoint arc recurrence, independent of X305

The second equilibrium dy=−12 gives a short, uniform alternative to lifting
the nonzero d branches in X153 L. The finite target is

```lean
theorem QS.LargeTilt.edgeClassification : QS.LargeTilt.EdgeClassification
```

See QS.Lib.AlgLargeTiltEdge, imported by QS.Proofs.AlgLargeTiltArc.
No moves assumption is needed since B=0 covers the constant arc.
First tests `swarm/sw run X293 swarm/X293/edge.py 10` and
`swarm/sw run X293 swarm/X293/edge_tail.py 18`. Use the signs and normal
variables of X153 hnormal.py. The independent linear slots are A at 2 in
j*v, B at 3 in −j*s+a₀(1+2a₀), C at 6 in u−j*v, W at 6 in w, with a₀=dy/12.
Set Y=−12/d. At weight 4 either A=0 or Y=16,−3/2. For the latter use
w=0 or u²+v²=0 to force WC=0, then compare the weight 6,8,10
residuals. For A=0 use multiples of 3 through weight 18. C=0 should
follow and W=−32B². All higher coefficients follow by regular recurrence.
These experiments suggest the tests and do not prove the classification.
X293 consumes the angular arc with a normal rank test. The final
elimination in AlgLargeTiltRank uses the leading coefficients from linear.py.

### Exceptional guards checked at 06:17

Run `swarm/sw run X293 swarm/X293/edge_guards.py` from the repository root.
It recomputes both series and checks the following finite eliminations
over the rationals. The [output](edge_guards.txt) uses the coefficients
of X153's R. Multiplying the row by 16 scales the determinants by 256.

* If A is nonzero, R₄ forces Y=16 or −3/2 and R₅ gives B=0.
  The coefficient of the norm at weight 8 is 2AC. Hence WC=0.
  The combination R₁₀/A²+(Y+14)R₈/(5A) cancels the profile h.
  This and R₆ form a nonsingular linear system in A³ and whichever
  of C,W was retained, for both Y values.
* If A=0, use R₆ to put W=−32B²−(28Y−176)C/9 throughout.
  For BC nonzero, R₉ gives Y=2332/173. Then R₁₂/C and R₁₅/(BC)
  have nonsingular coefficient matrix in B²,C.
* For A=B=0 and C nonzero, R₁₂/C² and R₁₈/C³ force the two
  coprime polynomials Y²+137Y−8 and
  71Y³−43788Y²+53232Y+1151360 to vanish. Thus C=0 in all cases
  with A=0. Only W=−32B² remains.

The script is a pilot for X306. Connecting this recurrence to
`Equations` and proving the regular tail in Lean remain X306's tasks.

## Final precision for X304 at 05:45

Please use the current AlgLargeTiltZero. The corrections must visibly
carry c or ℓ. In the revised statement `off` means c*N+ℓ*N², and
`offSlots S` consists of c,y*c,ℓ*c and µ*S with µ=ℓy. The angular
linear and both quadratic corrections now record which factor carries
the vanishing. For a quadratic with c put the slot c, yc or ℓc last.
For one without c there must be at least one µ, since there is an ℓ
and the excess y exponent is nonnegative. Put this µ on the last slot.
The same reasoning works for the angular linear correction. Membership
in c*N+ℓ*N² is automatic for the quadratic and higher corrections.
The logarithmic rate correction is −(cnℓ)²+(cn)²+2cnvℓ.
All checks in normal.py pass. This strengthens the Lean interface to
match precisely the same support computation already requested.
