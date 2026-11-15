# An equivalent unit-u chart

**LEMMA (calculus and physical similarity).** Restrict to regular chart germs
with b0=|B0|^2=1, |u0|>0 and e_s0>0, e=|grad p|^2. The s-gauge slice
 e_s0=1, with |u0| free,
and the s-gauge slice
 |u0|=1, with e_s0 free and positive,
are smoothly bijective modulo positive physical similarities. At each finite
chart stage, they define equivalent solution jets. The stage-11 affine-fiber
least-squares value of X5's normalized objective on the first slice is exactly
the unweighted stage-11 value on the second slice, at fixed rho.

## Proof

For a constant k>0 set x'=kx, p'(x')=p(x'/k), B'(x')=B(x'/k),
u'(x')=u(x'/k)/k, C'=C/k, D'=D/k. Spatial derivatives acquire a factor 1/k.
Thus div B=0, curl B=-u-D B, B cross u=grad p, u.B=C and u(b)=0 are preserved.
The chart coordinates transform as p'=p, b'=b, s'=k^2 s. Indeed
 partial_s' X'(p',b',s')=(1/k) partial_s X,
where X'(p',b',s')=k X(p',b',s'/k^2). Origins, the rotation gauge and
X3(p,b,0)=0 are preserved. Moreover
 |u0'|=|u0|/k, e'=e/k^2, e_s0'=e_s0/k^4.

From the first slice take k=|u0|. Its image has |u0'|=1 and
 e_s0'=1/|u0|^4>0.
From the second take k=e_s0^(1/4). Its image has e_s0'=1 and
 |u0'|=e_s0^(-1/4).
These operations are inverse, since their scale factors multiply to one.
All transformations are smooth with smooth inverses on the stated open set.
They act on each finite jet without using unavailable higher coefficients.

A coefficient of X with s-exponent l is multiplied by k^(1-2l), while
beta,C,D (independent of s) are multiplied by 1/k. Differentiating the chart
identities, or substituting these formulas, gives the equation-row factors
 k^(-2l) for R1 and R2,
 k^(1-2l) for R3pb,
 k^(-1-2l) for R3ps and R3bs.
The constant term of R2=mu-1 is unchanged; its other terms obey the same
formula because mu is invariant. Closure-row deletion is also unchanged.
The removed e_s0=1 constraint is replaced by the fixed |u0| coefficient.

The factor k depends only on the low jet. Hence at fixed low data the
bijection on the high affine fiber is linear and invertible. Feasibility of
the high fiber is preserved, and its residual vectors are exactly the
row-weighted vectors in X5's NormalizedStage. Taking the minimum of their
Euclidean norm on the corresponding fibers proves equality of the values.
This proves all assertions. QED.

## Numerical application limits

The coordinate change does not improve physical approximation by itself.
It can improve conditioning because it removes the large spread of explicit
row weights. A trust region defined using Euclidean low coefficients changes
under the nonlinear gauge map, so Newton trajectories need not coincide.
At nonstationary points the Riemannian Hessians for these two coordinate
metrics need not even have the same inertia. At a stationary point they are
related by congruence, as required for an intrinsic local-minimum test.

The unit chart removes one low unknown and one low equation. The expected
structured ranks are therefore lo=197, M10=572, compatibility=46, fiber=233,
base dimension eight. These rank choices still require numerical gap checks.
The numerical code imposes e_s0>=1e-5 in addition to the common guards; this is
an explicit chart restriction and is not a universal lower bound.
