# X144 · Brief writer's notes

**Closest work.** [X141 §8](../X141/proof.md) obtained resonant vacuum QA.
[X142](../X142/result.md) found a forced second-harmonic obstruction in a
two-trace problem. [X143](../X143/result.md) proved single-leaf rigidity in
specified circular-axis pressure families. [S5 §2](../../rounds/R21/strategy/strategy.tex)
proposed a closed-line force-free construction whose field stays axisymmetric.
Graph entries [91e264cc] and [7a162f01] concern the common-profile test and
an axial condition under stronger hypotheses. None supplies the example here.

**New angle.** Use action along closed lines as time in a force-free embedding.
Allow a nonplanar axis whose Frenet normal has nonzero linking, and separate
that linking from rotation of the transverse material frame relative to Frenet.

## First test by hand · CLAIM, internally checked

Let $\Gamma(t)$ be a real analytic embedded axis of length $2\pi$ with unit
speed, curvature $\kappa>0$, torsion $\tau$, tangent $T$ and normal pair
$P=(\nu,T\times\nu)$. Write $J$ for positive planar quarter-turn and $R$ for
rotation. Put $u=A(t)y$ with $\det A=1$ and try

$$
X=\Gamma+P(u+v_2)+T q_2+O(|y|^3),
$$

where $v_2,q_2$ are homogeneous quadratics. The leading terms are

$$
\begin{aligned}
h&=1-2\kappa u_1+O(r^2),\\
\det(X_t,X_{y_1},X_{y_2})&=1-\kappa u_1+
  \operatorname{div}_u v_2+O(r^2),\\
X_t\cdot d_y X/h&=d_y q_2+
  [A^T(A'+\tau JA)y]\cdot dy+O(r^2).
\end{aligned}
$$

Take $v_2=-\kappa u_1 u/3$ and use $q_2$ to subtract the symmetric
matrix part in the last line. The remaining skew part is independent of $t$
exactly when the matrix entry $21$ minus $12$ is constant, say $\lambda$.
This gives $\beta=\lambda(y_1dy_2-y_2dy_1)/2+O(r^2)$ in coefficient order.

For any $d>0$ set $a=d/\kappa$, $c=1/a$ and

$$
A=\begin{pmatrix}a&0\\c\sigma&c\end{pmatrix}R(mt).
$$

Then $1/h=1+2dr\cos(\alpha+mt)+O(r^2)$ and $\chi=t+O(r^2)$.
The skew condition is

$$
c^2\sigma'+2\tau+m(a^2+c^2+c^2\sigma^2)=\lambda .
$$

For $m\ne0$, putting $\sigma=z'/(mz)$ gives

$$
-z''-[m^2(1+a^4)+2ma^2\tau]z=-m\lambda a^2 z .
$$

The lowest periodic eigenfunction of this regular weighted problem is
positive. Indeed minimize the Rayleigh quotient at $\int a^2z^2=1$,
replace the minimizer by its absolute value, then use the ODE and uniqueness
at a possible zero. This supplies a periodic $\sigma$. For $m=0$ integrate
$\sigma'=a^2(\lambda-2\tau)$ after choosing $\lambda$ for zero mean.

### An explicit marking and symmetry check

Take the following curve before rescaling and reparametrizing by arclength,
with $n=5$ and $\delta=1/10$.

$$
\gamma(\xi)=R_0 e_R(\xi)+Z e_z,\qquad
R_0=1+\delta\cos n\xi,\qquad Z=-\delta\sin n\xi .
$$

It is embedded since $R_0>0$. In the oriented transverse plane
$(e_R,-e_z)$ project along $\gamma'$ to remove the azimuthal component.
The projected acceleration has components

$$
(-R_0,0)-n^2\delta(\cos n\xi,\sin n\xi)
  +2R_0'(-R_0',Z')/R_0 .
$$

The middle term has length $2.5$, exceeding
$1.1+2n^2\delta^2/0.9$. Thus curvature never vanishes and the projected
Frenet normal winds $+5$. The reference push-off along $e_R$ has zero
linking by reducing $\delta$ continuously to zero. The triangular part
of $A$ contracts to the identity. A line with $y$ fixed therefore links
the core $5+m$ times, and the QS phase has physical pair $(1,5)$.
These winding statements persist in a sufficiently close embedded tube.

For any exact extension keeping this jet, a Euclidean Killing field $K$
preserving $B$ annihilates $|B|^2$. On the axis its gradient is $2\kappa\nu$,
so $K\cdot\nu=0$ and $K\cdot T$ is constant by skewness of $DK$.
In the original parametrization this would give

$$
v\cdot\gamma'+w\cdot(\gamma\times\gamma')=
C\sqrt{R_0^2+n^2\delta^2}
$$

for constant $v,w,C$. The right side cannot be a trigonometric polynomial
unless $C=0$, since $R_0^2+n^2\delta^2$ has simple complex zeros.
In $\gamma\times\gamma'$ the radial, azimuthal and vertical components are
$-ZR_0,\ ZR_0'-R_0Z',\ R_0^2$. Only the radial component contributes at
$2n\pm1$, forcing $w_x=w_y=0$. Frequency $2n$ forces $w_z=0$, frequency
one forces $v_x=v_y=0$, and then $v_z=0$. Thus the leading data themselves
exclude continuous field symmetry, independently of label choices.

**Scope and likely failure point.** This test solves the embedding equations
through degree one and matches the first strength harmonic. It does not
construct a force-free field on a disk or make its boundary exactly QS.
Higher-degree corrections must solve the bulk equations and the entire
trace at one radius. In particular the label average of $h$ at fixed $\chi$
can acquire unwanted time dependence. Simply matching every radial Taylor coefficient
would impose stronger conditions than required. Allow radius-dependent
data. Controlling the high harmonics may be harder than finding low jets,
as [X143 §5](../X143/one_radius.md) illustrates in another system.

**Recommendation.** Launch. This first test removes a periodic solvability
question and a marking ambiguity for a single starting geometry meeting
both targets. The choice of a closed-line force-free branch is a proposed
route, with no restriction to it in the problem.
