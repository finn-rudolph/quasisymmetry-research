# Rotational controls for every finite slow order

**CLAIM, written proof, internally checked.** This checks the
nonvacuity and sharp orders in [finite_label.md](finite_label.md).
The constructed fields are rotational. There is no claim here of
a nonsymmetric example.

Use a unit core, $x=\rho-1$ and physical height $y$. For **every**
integer $k\ge2$ there is a real analytic solution on a small filled
solid torus with
$$
 K=\partial_\phi,\quad \Psi=v^k,\quad
 v=x^2+y^2+O_3,\qquad A=1,\qquad
 p=p_0-\frac{4k^3}{2k-1}v^{2k-1}.                            \tag{87}
$$
Thus even with pressure varying on the entire punctured interval
the primitive can have arbitrarily high finite order at the core.
The corresponding normalized relative phase speed vanishes to
order $k-1$ in toroidal flux by (84) and [Q5 §4a](../../rounds/R22/strategy/REVIEW.md).

## Equation and unique formal solution

The same construction works for analytic profiles $A(v),p(v)$
with $A(0)>0$, $A_v,p_v=O(v^{2k-2})$ and
$$
       G(x,v)=-\frac{A A_v+(1+x)^2p_v}{k^2 v^{2k-2}},
       \qquad G(0,0)=4k\alpha>0.
$$
In (87) this is $G=4k(1+x)^2$, $\alpha=1$. For the field
$$
 B=\frac{\Psi_y e_\rho+A e_\phi-\Psi_x e_y}{\rho}
$$
the force equation off the axis becomes
$\Delta^*(v^k)=k v^{k-1}G(x,v)$, as in (28). Equivalently
$$
             v\Delta v+(k-1)|\nabla v|^2
                          =v G(x,v)+v v_x/(1+x)              \tag{88}
$$
using the ordinary planar derivatives. Write $R=x^2+y^2$,
$v=\alpha R+w$, $w=O_3$, $\mathcal E=x\partial_x+y\partial_y$.
Then
$$
 \alpha\{R\Delta+4(k-1)(\mathcal E-1)\}w
   =v(G-4k\alpha)+v v_x/(1+x)-w\Delta w-(k-1)|\nabla w|^2.   \tag{89}
$$
The right side in degree $m\ge3$ only uses lower degrees of $w$.
In the variables $z=x+i y$, $\bar z=x-i y$, the multiplier on
$z^a\bar z^b$, $a+b=m$, on the left is
$$
                L_{ab}=4\alpha\{ab+(k-1)(m-1)\}>0 .
$$
This gives a unique formal solution, real by conjugation.

## Convergence

Use the sum of the absolute coefficients in $z,\bar z$ at each
degree for scalar series, with $t$ recording degree. This bound
is submultiplicative under power-series multiplication. Put
$$
 W(t)=\sum_{m\ge3}t^{m-2}\sum_{a+b=m} L_{ab}|w_{ab}|.
$$
For some $C$ depending only on $k,\alpha$, the respective coefficient
bounds for $w$, either first derivative and $\Delta w$ are dominated
coefficientwise by $C t^2 W,\ C t W,\ C W$. Indeed first derivatives
cost at most $a+b$, and the Laplacian costs $4ab$. Both are bounded
by a constant times $L_{ab}$. Let $G_+$ be the convergent absolute
coefficient series of $G(x,v)-4k\alpha$. Bounding the right side of
(89) and dividing the degree series by $t^2$ gives
$$
 W\preceq (\alpha+C W)G_+(t,t^2(\alpha+C W))
       +\frac{t(\alpha+C W)(2\alpha+C W)}{1-t}
       +(2k-1)C^2 W^2 .
$$
Here $\preceq$ compares coefficients. This right side has value and
$W$ derivative zero at $(0,0)$. Equality therefore has a convergent
solution with zero constant term by the analytic implicit function
theorem. Its coefficients are nonnegative and dominate those of $W$
by induction. This proves convergence of the constructed solution.

## Checks on the actual filled tube

The Hessian of $v$ is positive definite near the core. The small
positive levels are smooth nested ovals in the meridian, hence form
embedded tori. The azimuthal component of $B$ is nonzero and the core
is a closed field line. Direct cylindrical differentiation gives
$\operatorname{div}B=0$, $B\times K=\nabla\Psi$,
$$
   \operatorname{curl}B=-A'B+
                (\Delta^*\Psi+A A')K/\rho^2
$$
on the punctured tube, using primes in $\Psi$. Thus (88) proves
force balance, which extends to the axis by smoothness. In (87) the
current simplifies to $4k^2 v^{k-1}K$. The radial derivative of
$F=|B|^2$ at the core is $-2 A(0)^2$, so the two horizontal
intersections of every small torus have different strengths. The
primitive rotation acts on the Boozer coframe by translations and
is the geometric longitude in its marking. The strength is therefore
angular QA with one fixed primitive pair, as in
[Q5 §§1b,4e](../../rounds/R22/strategy/REVIEW.md).

## Smooth uniqueness at fixed profiles

This last check only uses rotational solutions. For smooth profiles
with the same assumptions near $v=0$, (89) still determines the
Taylor series of any smooth $v=\alpha R+O_3$. Two such solutions
give a difference $f=v_1^k-v_2^k$ flat at the origin. For $r^2=R$,
$$
             |\Delta f|\le C\{|\nabla f|+r^{-2}|f|\} .
$$
Indeed the derivative of $k v^{k-1}G$ with respect to $v^k$ is
$O(1/v)$ and both $v_i$ are comparable to $r^2$. Apply the
two-dimensional version of [continuation.md (12)](continuation.md)
to $f$ with an outer cutoff. In the polar measure $dr\,d\theta/r$
the conjugated multiplier of $r^2\Delta$ is
$(i\xi+t-|n|)(i\xi+t+|n|)$, which controls $t+|\xi|+|n|$ for large
half-integers $t$. The gradient term absorbs on a small disk and
the $r^{-2}$ term absorbs for large $t$. The same removal of the inner
cutoff by flatness and passage to large $t$ gives $f=0$ locally.
Thus the rotational germ, when it exists, has no extra smooth freedom
at fixed profiles in this label, orientation and normalization.
