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

## Exact rank-guard level sets

On a feasible s-chart, mu=1 implies beta Delta=1. Since
 grad p cross grad b=X_s/Delta
and grad beta=beta_p grad p+beta_b grad b, it follows that
 E=|grad b cross grad beta|/|u0|^3=|beta beta_p|/|u0|^2.
In the unit-u slice this is simply |beta beta_p|. Thus a run along a positive
fixed E level can impose the single smooth low equation beta beta_p=sign*E.
This keeps rank two while testing descent tangent to the artificial guard.
The code includes this equation in the exact reduced Lagrangian Hessian;
it does not merely project an unconstrained Hessian. The low base then has
seven directions; high elimination/fiber ranks remain unchanged.

## Sign of e_s: reflection equivalence

**LEMMA.** In this chart and force-balance normalization, the sectors e_s0>0
and e_s0<0 are equivalent by a reflection, with C and D changing sign. Thus
allowing both signs of C while searching the positive e_s sector loses no
reflection class with e_s0!=0. The e_s0=0 sector is not covered by this claim.

**Proof.** Let R=diag(1,1,-1), set x'=Rx and define
B'(x')=R B(Rx'), u'(x')=-R u(Rx'), p'(x')=p(Rx'), C'=-C, D'=-D.
For an improper orthogonal R, curl B'=-R curl B and
(Ra) cross (Rb)=-R(a cross b). Consequently
curl B'=-u'-D'B', B' cross u'=grad p', div B'=div u'=0,
u'.B'=C', and u'(|B'|^2)=0. These are exact identities with p unchanged as
a flux coordinate and C',D' still functions of p.

In chart variables use s'=-s and
X'(p,b,s')=R X(p,b,-s'), beta'(p,b)=beta(p,b).
Then Delta'=Delta at corresponding points, mu'=mu, nu'=-nu, and u'=X'_s'.
The standard rotation gauge and X3(p,b,0)=0 are preserved; in particular
X3_s(0)>0 stays positive because both signs cancel. Also
e'(p,b,s')=e(p,b,-s'), so e'_s0=-e_s0, while |u0| and b0 are unchanged.

The coefficient of s^l of R1,R2,R3pb acquires sign (-1)^l; that of R3ps
and R3bs acquires sign (-1)^(l+1). The e_s gauge row changes sign if its
prescribed value is reflected too. The unknown-coefficient transformation
is diagonal with signs: (-1)^l on X1,X2, (-1)^(l+1) on X3, identity on beta,
and minus identity on C,D. It is an involution preserving every finite stage,
closure-row deletion, affine high fibers, and Euclidean residual norms.
Physical rank-cross and magnetic Killing singular ratios are invariant under
this orthogonal transformation. This proves the equivalence. QED.

## A physical meaning of the held-e_s constraint

**LEMMA.** Let p be C^2 and u be C^1, with u(p)=0, and set
e=|grad p|^2, S=sym(grad u). Then
u(e)=-2 S(grad p,grad p).
At a point where B cross u=grad p, |B|=1, |u|>0, and grad p!=0, let
S_perp be S minus its Frobenius projection onto sym(u tensor grad p).
Writing C=u.B and e_s=u(e), one has

    ||S_perp||_F/|u|^2 >= (|e_s|/|u|^4)/(2(1-C^2/|u|^2)).

**Proof.** Differentiating u(p)=0 gives
Hess(p) u=-(grad u)^T grad p. Therefore
u(e)=2 grad p dot Hess(p) u=-2 S(grad p,grad p).
Since u dot grad p=0, sym(u tensor grad p)(grad p,grad p)=0;
subtracting any multiple of that tensor leaves the contraction unchanged.
Cauchy--Schwarz yields |e_s|<=2||S_perp||_F |grad p|^2.
Finally |grad p|^2=|B cross u|^2=|u|^2-C^2, proving the stated bound. QED.

Thus holding positive normalized e_s and the regular pressure margin keeps
the normalized non-flux strain nonzero. This is not a lower bound on the
finite magnetic Killing singular-value ratio K4, which is a different quantity.
