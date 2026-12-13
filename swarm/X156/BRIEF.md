# X156 · Can a slow axis with a nonzero quartic be noncircular?

Astra Persistent in the repository, five hours, cores 8–11,
2 GB locally (`SW_MEM_GB=2`), cluster available.
Follow [LANE](../../rules/LANE.md) and [COMMON](../../rules/COMMON.md).

## Question 1 with pressure

Take the smooth Euclidean filling of [Question 1](../../OPEN_QUESTIONS.md#L5).
A nonvanishing field $B$ satisfies $\operatorname{div} B=0$ and
$(\operatorname{curl} B)\times B=\nabla p$ on a solid torus with one
closed magnetic axis $\Gamma$. Nested compact regular tori of a smooth
first integral $s$ fill the punctured tube. Take $p=P(s)$ with
$P'\not\equiv0$ globally, allowing pressure plateaus. Require
$|B|=b_s(M\vartheta_B-N\varphi_B)$ with nonconstant $b_s$ on **every**
regular torus in the same marking and primitive helicity.

The primitive angular generator $K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}$
extends to a smooth free action. Write $A=B\cdot K$ and
$\nabla\Psi=B\times K$. Assume the normal Hessian of $\Psi$ vanishes
on $\Gamma$ and the leading term of $\Psi-\Psi_0$ is a **nonzero
quartic**. Must $\Gamma$ be a Euclidean circle? Include both signs and
quartics with null directions. Assume neither a definite smooth label
nor analyticity, a current profile or irrational transform. Rank one
of the primitive Hessian is a separate problem.

## Starting facts

[S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732),
[Q5 §§2–3](../../rounds/R22/strategy/REVIEW.md#L30) give constant
axial strength, positive curvature, $A_0\ne0$ and
$\mathcal L_K B^\flat$ flat along the core. Normalize $|B|_0=1$.
The magnetic linear return is identity. With arclength prime, curvature
$k$, torsion $\tau$, and $\lambda=(\operatorname{curl}B)\cdot B/|B|^2$,
the core has constant $\lambda$, $x=k'/k$, $y=\tau-\lambda/2$,
constant $E=x^2+y^2+k^2/4$ and periodic $s_c$ with $s_c'=-2y/k^2$.

In [S6's conserved coordinates](../../rounds/R22/strategy/strategy.tex#L895)
$u=k a_1,\ v=b_1/k-s_c u$ for Frenet displacements $a_1,b_1$, the
quartic $Q=a_4u^4+4b_4u^3v+6c_4u^2v^2+4d_4uv^3+e_4v^4$ has constant
coefficients and one weak sign. With $S=2(yx'-xy')-(4E-k^2/2)y$,
$$
 4S''=-\frac{24}{A_0}(D-\langle D\rangle_l),\qquad
 D=k^2(c_4-2d_4s_c+e_4s_c^2)+e_4/k^2 .
$$
The mean is essential. Use the coefficient corrected at `ddbb475`.
If $c_4=d_4=e_4=0$, Q5 already forces a circle.

The [pilot](brief/pilot.md) proposes another moment and compares both
means to the averaged parallel current. It uses $S_{\rm pilot}=-S/2$,
$m=-s_c$ and $w=k^2$. Its deductions, including exclusion of $e_4=0$,
are internally checked claims. Verify any you use. Choose your own
approach. [S6 §7.6](../../rounds/R22/strategy/strategy.tex#L423)
suggests integration against the shear. [X154 (87)](../X154/finite_control.md)
at exponent two gives a genuine rotational control.

## What an answer changes

[X154](../X154/REVIEW.md#relation-to-the-graph) turns a circle into
actual rotation of both field and given tori on the adjoining component
with $A\ne0$. A positive answer closes the last local zero-Hessian
case. Possible failures of Question 1 would then require other Hessian
ranks or loss of rotation at a regular $A=0$ transition.

A moving solution of moment equations would locate a gap in that
obstruction. Check full Frenet frame and position return on the same
circuit and embeddedness before claiming a closed axis. An actual
counterexample requires the equilibrium, nesting, angular test and
loss of field symmetry. If circularity remains open, seek a proved
restriction beyond the pilot or a concrete closed survivor with its
remaining extension conditions.

If using numerical closure, check the two returns and approximation
errors independently [as detailed by M178](../M178/REVIEW.md#L260).
For Singular see the [saturation warning](../ORCH/HOWTO.md#singular-saturation).

Started 2026-12-13 03:57 workstation time. Finish by 2026-12-13 08:57.
