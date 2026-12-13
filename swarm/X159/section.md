# The section with bounded unscaled tilt

**Lemma S (CLAIM, internally checked over the rationals).** Use the
chart of [the preceding note](chart.md), with $X$ unscaled, $h=1/\xi$.
Assume the closure has dimension two, or has dimension three and the
value $X_0$ below lies outside $\{0,\pm in/\sqrt2\}$. The section
$\ell=h=0$, $X=X_0$ cannot contain any of the following points.
Coordinates in this table are $(Y,t,a,b,s,U,V)$ from (5) there.

| name | coordinates |
|---|---|
| $P$ | $(0,1,0,2,-4,0,0)$ |
| $D_*$ | $(0,i,0,0,0,0,0)$ |
| $B_\gamma$, $\gamma=1,2,3$ | $(-4,1,1,\gamma,\gamma(1-\gamma),0,0)$ |
| $Q_*$ | $(-4,1,1,5/3,-10/9,32/27,32/27)$ |

In the same section [Lemma F](fast.md) already excludes
$F=(-4,0,1,0,0,0,0)$. The proof below follows positive directions
from one equilibrium to another. It includes the changes to the
quartic, angular field, higher jets and the cubic-compatible residual.
No assumption on the relative phases is needed.

## Why a positive formal curve must exist

Here all listed points are equilibria in the full chart. At each
point there is an element $f$ of the local domain, vanishing there
but nonzero as a function, satisfying $\delta f=g f$ with $g$ regular
and $g_0>0$. At $P,D_*$ use $Y$, with $g_0=2$. At $B_\gamma,Q_*$
use $t-1$, with $g_0=2b_0$. The identity $1-t^2=G/p^2$ ensures
nonvanishing as a function.

Use the generalized eigenspace construction of
[X153 S](../X153/boundary.md#why-another-branch-must-exist), with
one extension for a section of dimension two. In the completed local
ring take lifts of a generalized eigenbasis of the cotangent space in
the corresponding generalized eigenspaces of all finite maximal-ideal
quotients. This works by surjectivity on these eigenspaces. Kill the
lifts with eigenvalues of nonpositive real part. The ideal so obtained
is invariant, since in finite quotients monomials span and their
generalized eigenvalues add. In particular a monomial of nonpositive
real part and positive total degree involves a killed generator, and
one passes to the limit by closedness. The quotient has positive
dimension. Otherwise finitely many monomials span it, so multiplying
those by arbitrary products of the killed generators spans each finite
quotient of the original completion by induction on powers of the
killed ideal. All eigenvalues would have real parts bounded above.
But the first nonzero maximal-ideal graded piece of $f^k$ has eigenvalue
$k g_0$ for every $k>0$ since the local domain injects into its completion.

Pass to the reduced quotient, preserving dimension and invariance.
Here $\ell=0$ by its negative logarithmic derivative $-2$ at the
point, by taking the first nonzero graded piece if necessary. Thus
$r=x=W=0$. Since $\delta X=\delta h=0$ on this section, $X=X_0$
and $h=0$ by the positive weights. The remaining coordinates have the
field and two scalar rows (5), (4) of [the chart](chart.md).
Their possible positive eigenvalues are positive integers by the
table below. Indeed their tangent space is invariant under the
Jacobian and is annihilated by both linear residuals and their iterates.

In this strictly positive quotient the generalized eigenspaces stabilize
in each degree and give a positive grading, as in Lemma F. On its graded
affine cone the derivation is the Euler field plus a weight-preserving
locally nilpotent derivation $L$. There is a nonzero complex point fixed
by $\exp(w L)$. To see this, start at any nonzero point and evaluate
a finite list of homogeneous generators along this additive action.
The values are polynomials in $w$. Take $m$ the largest ratio of
polynomial degree to weight among the nonzero polynomials. As
$w\to+\infty$, apply weighted rescaling by $w^{-m}$. There is a finite
nonzero limit, fixed by the additive action since replacing $w$ by
$w+c$ gives the same limit for any fixed $c$. The scaling curve of this
fixed point gives a nonconstant formal solution in the given variety,
with $\delta$ acting by the Euler derivation. The construction works
also when the full section has additional directions or center variables.
It does not assume linearizability of the full field.

## Exact recurrence

Let $M$ be the matrix of the field on the seven variables, $L_0$ the
two linear rows $\mathcal R,\mathcal H$ at a point. Intersect the
kernels of $L_0 M^j$ for $0\le j<7$. The positive eigenvalues of $M$
on that intersection, with multiplicities, are as follows, computed
in [tilt.py](tilt.py), [transcript](tilt.txt) using the lines labelled H.

|point|positive spectrum|slots used|
|---|---|---|
|$P$|$2,2,4,4,6$|$Y_1,B=s_1,T_2=t_2,A=a_2,V_3$|
|$D_*$|$2$|$Y_1$|
|$B_1$|$2$|$t_1$|
|$B_2$|$1$|$V_1$|
|$B_3$|$2,4,6$|$Y_1,V_2,t_3$|
|$Q_*$|none|none|

Normalize $\delta z=2z$ except at $B_2$, where $\delta z=z$.
Subscripts denote coefficients in $z$, independent of the earlier $z$
of the fast proof. These integral exponents suffice since all positive
weights have the indicated common divisor. Equivalently a first
nonintegral exponent would require an additional admissible eigenvalue.

Use the coefficient matrix $M-\mu m\,\mathrm{Id}$ at order $m$, where
$\mu=\delta z/z$, augmented by the two scalar rows and the slots in
the table. Solve on a full rank subsystem, keeping all unused equations.
This uniquely specifies the coefficients given the slots, also beyond
the finite checks since no larger admissible eigenvalue remains.
[positive.py](positive.py) implements this recurrence with exact
polynomial coefficients. [classify.py](classify.py) verifies the small
bases over the rationals ([transcript](classify.txt)).

* At $B_2$ the fourth-order residual is $-4529 V_1^4/92160$.
  At $B_3$ through order six the specializations $Y_1=1$ and
  $Y_1=0,V_2=1$ both give the unit ideal. Thus only $t_3$ can remain.
* At $P$ include orders through twelve. First use the exact identity
  in the ideal of unused equations
  $$
                   V_3^4(Y_1^3+54V_3)=0 .                       \tag{6}
  $$
  [membership.py](membership.py) uses monomial multiples at weight
  15, with weights $1,1,2,2,3$ for $Y_1,B,T_2,A,V_3$. Two primes
  are used separately to choose pivots. Both solves are over the
  rationals and include direct product verification with the original
  polynomials ([transcript](membership.txt)). Equality of ranks under
  specialization is unnecessary.
* Normalize any nonzero $Y_1$ to one. At $V_3=-1/54$ we get
  $A=-1/16,B=-2/3,T_2=0$. At $V_3=0$ first $(16A+1)^8=0$, then
  $T_2(16T_2-B^2-B)=(2B+1)(16T_2-B^2-B)=0$. If $Y_1=0$ then
  $V_3=0$ and $B=1$ gives $A=0,T_2=1/16$. For $Y_1=B=0$ neither
  $T_2=1$ nor $T_2=0,A=1$ is possible. All normalizations use
  weighted homogeneity.

## Following the curves

At $P$ the slots with $Y_1=1,T_2=0$ give exactly four possibilities,
which have the following invariant curves. Put
$$
 t=1,\qquad a=-Y/4,\qquad b=2+\theta Y/4,\qquad
 s=\delta b+(a-b)b,\qquad \delta Y=2(1+Y/4)Y .
$$
For $\theta=-1,0,1$ take $U=V=0$. For $\theta=1/3$ take
$U=V=-Y^3/54$. The slots are $A=-1/16,B=-(1+\theta)/2$ and the
values of $V_3$ above. Direct substitution is checked in tilt.py.
The curves admit the stated series since $Y=z/(1-z/4)$. Uniqueness
identifies the formal solutions. Since they are nonconstant and the
ambient image closure is algebraic, it contains the whole corresponding
curve, in particular $Y=-4$. This gives one of $B_1,B_2,B_3,Q_*$.

The other possibilities lie on [the angular graph](../X153/boundary.md#the-angular-graph)
with $U=V=0$. In our notation this graph is
$$
 a=-Y/4,\quad s=(Y/4-2)b-t(Y^2/16+Y),\qquad
 16(b-2t)^2=(3Y^2+16Y+32)t^2-2(Y+4)^2 .                         \tag{7}
$$
It is invariant and kills both rows, as rechecked in tilt.py.
At $P$ use the smooth parameters $b-2t,Y$, with linear part twice
the identity. The free first coefficients give
$16T_2=B(B+Y_1)$ and $A=-Y_1^2/16$ exactly as for X153. Thus each
remaining tuple occurs in this graph by nonresonant recursion there,
and uniqueness again puts the formal curve on it.

If $Y=0$ identically this is the irreducible conic
$16(b-2t)^2=32(t^2-1)$ and reaches $D_*$. At $D_*$ the unique
positive vector with $Y_1=1$ has $t_1=i/4$. It is the positive
direction within the smooth graph, where the two eigenvalues are
$-2,2$. Thus again by uniqueness the curve from $D_*$ lies on (7)
and both $Y,t$ vary.

For a branch with both varying take its algebraic closure on (7).
It is invariant by differentiation of identities and $X,h$ remain
fixed. If it is two-dimensional it contains the full irreducible graph
(the right side of the quadratic is not a square in $\mathbb C(Y,t)$)
and hence $F$. Otherwise choose a place of the normalized algebraic
curve above $Y=-4$. As in X153, $\delta\log(Y+4)\to-2$, so logarithmic
derivatives are bounded there. A pole of $t$ would give $b/t\to1$ or
3, impossible by $\delta t=b(t^2-1)$. For finite $t$, $b$ tends to
$t$ or $3t$ in limiting values. The possible limits of $t$ are
$0,\pm1$ since its derivative tends to zero. At $\pm1$ the logarithmic
derivative of the difference would have positive limit 2 or 6 whereas
a zero at this place has negative limiting logarithmic derivative.
Thus $t,b,s$ tend to zero, giving $F$.

Finally $B_1$ and the remaining $B_3$ slot give exactly the lines
$Y=-4,a=1,b=\gamma t,s=(3-3\gamma)t,U=V=0$ on (7) for
$\gamma=1,3$ respectively. Indeed $\delta t=\gamma t(t^2-1)$
gives the admissible leading term and the recurrence is unique.
Their points $t=0$ are $F$. The points $Q_*,B_2$ allow no positive
curve. This proves all the exclusions.

Reproduce sequentially from the root.

~~~sh
for script in tilt membership classify
do
    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X159 -u "swarm/X159/$script.py" || exit 3
done
~~~
