# X35 theorem and evidence status

**Current status: the all-eta mode-2 exclusion is conditional, not proved
over Q in this lane.** A reversible lower-degree model and exact certificate
criteria are proved. The transformed ideal is unit modulo32003; no exact-Q
unit certificate has yet been produced.

## 1. Proved algebraic reduction

Let I be the seven-generator rational ideal defined by
`swarm/X30/runs/generic_h.ms`, with saturation `s*g-1`, where

```
g=x*y*D1*D2*D3*Z,
D1=2*y-1-w, D2=2*y-2-w, D3=y-1-w,
Z=x*(y-1)*(3*y-2*w)-y.
```

The saturated quotient algebra is isomorphic over Q to the one defined by
`toric_generic_Q.ms`, by

```
X=1/x, Y=y, W=w, H=h/x, P=p*y^2/x^2, t=s*x^3.
```

Its nonsaturation generator degrees are12,11,11,15,17,18 instead of
17,16,16,21,23,24. The new guard is

```
G=X*Y*(2*Y-1-W)*(2*Y-2-W)*(Y-1-W)
  *((Y-1)*(3*Y-2*W)-X*Y).
```

No additional divisor is inverted, including `E=y-1-3*w` or `y-1`.
Thus the two ideals are unit simultaneously; real physical positivity
`x,y>0` is equivalent to `X,Y>0`.

Evidence: complete proof in `toric_equivalence.md`; independent exact
coefficient/saturation identities in `toric_audit.py`, passed. The full
upstream source/module audit was replayed in `source_audit/` and passed.

## 2. Proved certificate criteria, not yet fulfilled for the target

Any exact identity `sum A_i*f_i=1` for the toric saturated generators proves
I=(1). The cluster exporter and two independent arithmetic backends verify
such an identity against the original, hash-bound input. Smoke tests are
pipeline validation, not evidence of a target identity.

The guard-power variant asks for `G^k` in the ideal of the six nonsaturation
generators. If `G^k=sum a_i*f_i`, then

```
1 = sum_i t^k*a_i*f_i - (t*G-1)*sum_{j=0}^{k-1}(t*G)^j.
```

This is an exact original-input Bezout certificate. A failed search for one
fixed power gives no conclusion for higher powers.

There is also a sufficient rank-two module criterion. In
`A=Q[P,W,X,Y]`, write the five H-affine equations as `u_i*H+v_i`, and the
remaining equation as F. Form rows `(u_i,v_i),(F,0),(0,F)`. If their
A-span contains `(0,G^k)`, multiplication by `(H,1)` gives the preceding
guard-power identity. This uses no pressure-leading-coefficient guard.
Complete proof and independent verifier: `rank2_method.md`,
`rank2_audit.py`. The criterion is not claimed necessary.

## 3. Conditional all-eta mode-2 theorem

Assume the ideal I above is the unit ideal over Q. Normalize the finite
formal near-axis P5 hierarchy at a unit circular axis by

```
B0=g=kappa0=1, psi=r^2/2, sigma0=0.
```

Impose stellarator symmetry, real `eta*nu != 0`, and the phi-independent
particular beta branch through radial degree3. Let the first curvature and
torsion variations be `(a,b)*cos(2*phi)`, for a nonzero real pair `(a,b)`.
Then there is no extension through second order in the axis-amplitude
parameter satisfying that finite formal hierarchy, even allowing arbitrary
second-order axis corrections and the scalar-profile variations retained
in X30's complete reduction.

### Conditional proof

If a=0, b!=0, X30's independently audited all-eta pure-torsion theorem
excludes the extension (`scope_torsion_global_theorem.md`). If a!=0,
normalize a=1, rescale the torsion amplitude accordingly, and put
`x=nu^2`, `y=eta^4`, `w=eta^2*(b/a)/nu`. Then x,y>0. X30's exact chart
cover excludes D1=0, D2=0, D3=0 (including its rank drops), and Z=0,
with all geometry/profile rank-loss cases retained. Every remaining
extension would give a zero of I, contrary to the assumed Q unit identity.
These alternatives exhaust the physical parameter set. QED conditionally.

The E=0 and eta=+-1 theorems are already established separately, but they
are not required as extra complements to a certificate for the original
generic-h ideal: that ideal does not invert E or y-1. A future certificate
restricted by either factor must explicitly use the corresponding
complementary theorem. `scope_audit.md` gives the complete reference map.

The same conclusion extends to finite first Fourier support |m|<=2 with a
nonzero top mode-2 curvature/torsion pair, by X30's highest-mode argument:
the quadratic mode4 receives first-order quadratic forcing only from the
top pair. It does not cover an infinite Fourier tail.

### Hypotheses that must stay attached

The particular beta branch is forced by periodicity when m*nu is not an
integer for m=1,2,3. At resonances the statement still concerns that chosen
branch; extra periodic homogeneous beta data in a standalone truncation
are outside it. No future magnetic shear assumption is inferred from a
finite truncation. Nonzero sigma0/asymmetric bases, eta=0, nu=0, and
arbitrary mixed or infinite Fourier support are not settled.

These are formal coefficient equations. Even compatible formal coefficients
would not establish convergence, an embedded closed axis, compact nested
tori, or a magnetic field. Conversely, this restricted obstruction would
not be universal quasisymmetric-field nonexistence.

## 4. Present evidence for the missing premise

The original ideal is reported unit at32003 and65521 by the cluster;
the pressure-reduced variant is unit at32003. X35's exact equivalent toric
input is unit at32003 by a local msolve run (131.55s,4GB limit), with
arbitrary-precision coefficient reduction and independent literal input
checks. These are exact finite-characteristic **CLAIMs**, not Q proofs.

The local toric exact-Q `liftstd` reached its180s bound without a certificate.
Its timeout supplies no evidence of consistency or inconsistency. The
cluster package requests a larger proof-producing run and requires exact
external multiplication before promoting the premise to a theorem.
