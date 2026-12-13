# X156 · A zero primitive Hessian forces a circular axis

**Yes, CLAIM pending independent review.** Under the smooth Euclidean
[angular filling hypotheses](BRIEF.md), a zero normal Hessian of
$\Psi$ forces $\Gamma$ to be a Euclidean circle. This includes the
nonzero quartic of either sign, with null directions allowed initially.
By [X154, items 1–2](../X154/REVIEW.md#relation-to-the-graph) and
[X155, items 2 and 4](../X155/REVIEW.md#relation-to-the-graph),
the same rotations then preserve the field and every given torus
**throughout the filling**, including across regular zeros of
$A=B\cdot K$. The latter continuation was accepted during this lane.

## Evidence and proof

1. **Two moments with current, CLAIM.**
   [moments.md (1)–(8)](moments.md) gives the frame derivation, starting
   from [Q5 §§2–3](../../rounds/R22/strategy/REVIEW.md#2-appendix-c-extension-and-slow-phase).
   Normalize core strength to one. Write $w=k^2$ for squared curvature,
   $x=k'/k$, $y=\tau-\lambda/2$ and $m=-s_c$, so $m'=2y/w$ with
   periodic $m$. Both $\lambda$ and $E=x^2+y^2+w/4$ are constant on
   the core. In addition to the binormal derivative take the derivative
   $N/k-m kL$ in the other conserved direction. In the convention
   $S=-S_{\rm S6}/2$ the result is

   $$
   \begin{aligned}
   S''&=w\{p_1+2p_2m+p_3(m^2+w^{-2})\}-\alpha,\\
   \mathcal T'&=w\{p_0+2p_1m+p_2(m^2+w^{-2})\}-\beta ,
   \end{aligned}
   $$

   where $(p_0,p_1,p_2,p_3)=3(b_4,c_4,d_4,e_4)/A_0$ in the brief's
   quartic. Both means are retained. The current changes $\mathcal T$
   by $-(\lambda S+\lambda^2 E/2)/w-(\lambda-\gamma/2)y$ relative
   to the vacuum formula in the shifted variable $y$, where
   $\gamma=(N/k)\lambda$ is constant along the core.

2. **Intrinsic rigidity, CLAIM.** [rigidity.md](rigidity.md) proves
   $x=y=0$ for every periodic solution, with both means and the
   current coefficients arbitrary. If $(c_4,d_4,e_4)\ne(0,0,0)$
   this already holds locally for the moment system, once its
   constants and energy are fixed. We require neither a definite
   label nor a restriction on the quartic coefficients.

   On an arc with $xy\ne0$ and $(c_4,d_4,e_4)\ne(0,0,0)$, the
   right side for $\mathcal T'+mS''$ is a polynomial of degree
   one to three in $m$. The proof extends
   [X62](../X62/lane/result.md#algebraic-dimension-of-the-fixed-moment-equations).
   The two terms of highest weight in (6) give a bound of two on
   the transcendence degree. Assuming $m,w$ algebraically independent,
   expand at $m=\infty$ with algebraic coefficients in $r=E-w/4$.
   The affine leading terms are excluded by differentiating a quadratic
   expression in $Y=2wy$ and $dY/dr$ in (12). For the square-root
   leading term the current can cancel a pole used in the vacuum
   argument. Even then (15) gives $2/7$ at $r=\infty$ against $2$
   or an unbounded term. Thus $m,w$ are algebraically dependent.
   On the resulting compact curve $S$ has no pole. The differentiated
   comparison (17) treats every root multiplicity together. Now the
   first moment places the arc on a circle or line incompatible with
   its speed, or requires $w$ constant. Section 5 includes the other
   directions and the periodic argument with stops for a constant
   polynomial. Only the ordinary differential equation on a moving
   arc is used to obtain analyticity there.

3. **Spatial closure and symmetry, CLAIM from 1–2 and accepted inputs.**
   Since $x=y=0$, both $k>0$ and $\tau=\lambda/2$ are constant.
   The vector $\tau T+kL$ is fixed by the Frenet equations. Its dot
   product with the integral of the unit tangent around the closed
   core is zero and equals $\tau$ times the length. Hence $\tau=0$.
   The binormal and the center $\Gamma(l)+N(l)/k$ are fixed, so the
   image is the circle of radius $1/k$ in the plane normal to $L$.
   This is the Euclidean closure step. The accepted circular-axis
   criterion cited above applies with precisely the given marking,
   also on pressure plateaus. No numerical return or embedding test
   enters this implication.

   For a nonzero quartic [X154, item 4](../X154/REVIEW.md#relation-to-the-graph)
   further gives a smooth definite label
   $\sqrt{\epsilon(\Psi-\Psi_0)}$ after choosing the sign.
   In physical orthonormal Frenet displacements the quartic is a
   nonzero constant times $(a_1^2+b_1^2)^2$. Thus a quartic with a
   null direction is actually impossible. For vanishing quartic
   the same circle and symmetry conclusions already follow from
   Q5 and X154–X155.

4. **Internal algebra checks, exact.**
   [check_geometry.py](check_geometry.py) uses connection matrices,
   the Cartesian curl and the physical transverse Laplacian, including
   the coefficient $24$ and the [two signed rotational controls](moments.md#rotational-controls-for-both-signs).
   [Output](check_geometry.txt).
   [check_rigidity.py](check_rigidity.py) verifies the polynomial
   leading terms in all three degrees, the chart identities with free
   jets and the principal-part coefficients of the pole comparisons.
   [Output](check_rigidity.txt). Both passed and reproduced byte for
   byte. The analytic and valuation arguments are written proofs.
   These checks are internal and do not constitute referee review.

From the repository root, with the assigned cores from the lane wrapper,

~~~sh
set -eo pipefail
export SW_MEM_GB=2 SW_THREADS=1
swarm/sw run X156 swarm/X156/check_geometry.py | cmp - swarm/X156/check_geometry.txt
swarm/sw run X156 swarm/X156/check_rigidity.py | cmp - swarm/X156/check_rigidity.txt
~~~

## Scope, limitations and next steps

* **Structure, heuristic.** The second conserved derivative restricts
  the shape of the axis even if the current can absorb both averages.
  The important feature is the common polynomial in the shear and its
  derivative. Both signs occur in rotational equilibria by the
  exponent-two control. The moments alone admit a stationary solution
  with the subtractions chosen to cancel their right sides for any
  quartic. Roundness uses the additional equilibrium information of X154.
* **Limits of simpler tests.** Dropping either mean can reject an actual
  rotation in a shifted shear coordinate. Also, the unmatched double
  pole of X62's last square-root comparison alone would leave
  $J_0(E)=0$ in (15). The comparison at infinity removes that exception.
  I did not need the pilot's profile restrictions, a sign argument
  from the first moment alone, or a numerical search.
* **Open scope.** The general pressure question still has nonzero
  Hessian ranks. The estimate $\xi,\nabla p,T\lambda=O_3$ and the
  unshifted identity $m'=2y/w$ for the conserved coordinates are
  important inputs here. They cannot be presumed for rank one.
* **Next.** I would allocate a referee about two hours, one core
  and 2 GB for an independent reconstruction of the companion and
  the two expansions, especially (12)–(17). For a separate rank-one
  study I would first derive the changed trace in a smooth disk and
  test whether its highest shear coefficients still enter as a
  polynomial and its derivative. A half day of symbolic work on one
  core with 2 GB should diagnose that possibility. No claim for that
  rank is made here.
* **Runs.** No unfinished runs or pending cluster requests.
