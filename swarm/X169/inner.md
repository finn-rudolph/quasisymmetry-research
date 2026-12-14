# Further restrictions on different pressure helicities

**CLAIM for review**, supplementary to [pair.md](pair.md). Here limits
refer to any sequence of asymmetric pairs in the neighborhood problem.
For a regular homogeneous $D_p$ mode write $W_p$ for the Robin signal
from [wide.md](wide.md), with nonzero normalization at the centre.
Let
$$
        P(r)=\{p\in\{1,2,3\}: W_p(r)=0\}.
$$
Here $W_p(r)$ means evaluation at log-radius $\log r$.
Then along a subsequence the inner line must be $D_p$ for a
$p\in P(1)$ outside the outer line. The size bound of pair.md must
fail with the scaled size divided by $\sqrt\sigma$ tending to infinity.

1. If the inner normalized radii tend to $R_*>0$, including one,
   there must be some $q\in P(R_*)$ with $q\ne p$. Thus a single
   outer crossing already prevents two arbitrarily close levels.
   If the outer line is QA and $P(1)=\{p\}$, this $q$ must also
   satisfy $p+1\mid q+1$. For $p=2,3$ that is impossible.
2. If the inner radii tend to zero, **$p=1$ is necessary**.
   Moreover the centre gradient of the oscillatory strength in
   every sufficiently high fixed time norm cannot be little-oh
   of the inner radius. The exclusion needs only smooth convergence
   and applies to single non-QA levels with no first section harmonic,
   without assuming another selected level.

In particular, if the limiting profile has no $D_1$ crossing at
the outer radius and at most one other crossing there, a QA outer
torus cannot coexist with any other angular QS torus unless the
field is rotational. The case of two different lines remains of
interest when both are non-QA and the two radii select different
Robin kernels.

## 1. Positive limiting radius and a discrete symmetry

The rescaling in [pressure §5](pressure.md) makes the inner circle
the outer boundary of a smaller chart. Its limiting profile has
slope $\lambda(R_*r)$. Its regular modes are the same ones evaluated
at $R_*r$, up to normalization. As the target is the non-QA line
$D_p$, by the one-circle test of [pair §1](pair.md) at least one
other $D_q$ must have zero Robin signal there. This proves the first
necessity even when the circles coalesce.

For the extra divisibility, suppose the outer line is QA and
$P(1)=\{p\}$. In (1) of estimate.md only the translation and $D_p$
anchors are needed, since all the other homogeneous kernels are zero
and the proof already uses the Fredholm estimate in such fixed modes.
Project onto Fourier indices with $j-n$ divisible by $p+1$.
The residual preserves this symmetry and its differential at
projected data preserves the corresponding cosets, by the QA
shift equivariance. All the anchors of the complementary variation
are zero. Thus the same interpolation as in (5) of pressure.md gives
**exact** invariance under $(s,t)\mapsto(s-\theta,t+\theta)$ with
$\theta=2\pi/(p+1)$. In physical space this is a rotation by
$\theta/m$. The $S$ levels are invariant, so the inner restriction
retains the symmetry. Indeed in the section $S$ has the same discrete
symmetry, its unique minimum is at zero and the mean relabeling,
radial graph, harmonic extension and removal of translation commute
with this shift. The translation in the cylindrical frame itself
has $j=n$. With an exactly symmetric inner chart the off-line
projection relative to $D_p$ and the subsequent limit in the
one-circle test retain this symmetry. A surviving $D_q$ has
$j-n=-(q+1)$ divisible by $p+1$, as required.

More generally with primitive generator $(-a,b_0)$ of the outer
line one can use any common divisor of $a+b_0$ and all $j+1$ for
$j\in P(1)$ in this argument. The explicit bending terms are
invariant under the shift and the outer target is fixed as well.
The projected comparison here is at the **actual** $\sigma$, since
the shift group is a subgroup of the QA shifts.

## 2. A small inner section with no first harmonic

Use the original scaled variables of [pressure §1](pressure.md),
with $\Pi Z=0$. Let $y_c$ minimize $S$, let $R\to0$ be the inner
normalized radius, and write a subscript $c$ for evaluation at $y_c$.
All little-oh statements about centre values in this section hold
with arbitrarily many fixed time derivatives when the first harmonic
is absent. For the extra $p=1$ conclusion it suffices to assume the
gradient smallness below with, for example, 150 time derivatives.

In the true normalized Cartesian coordinates of pressure §4,
$\mathscr F-S\to0$ smoothly. Its time mean is zero even after
the action origin change. On an angular torus of nonzero section
index and nonzero time index the section mean of the oscillation
vanishes at each time. If the first section harmonic is also absent
(as for $D_p$, $p\ge2$), the constant and both linear Taylor tests on
the circle give
$$
         QF_c=o(R^2),\qquad \nabla_y F_c=o(R^2).                  \tag{1}
$$
Indeed the constant is controlled by the second derivatives times
$R^2$, and the linear term by the third derivatives times $R^2$
since the quadratic polynomial has zero first harmonic. The
Cartesian label map has bounded derivative and inverse, and the
time correction contributes at most a bounded multiple of $T F_c$.
Here $dS_c=0$. The first assertion in (1) holds also for $D_1$.
We will use only $\nabla_y F_c=o(R)$ for the second assertion,
allowing this as an extra hypothesis in the $D_1$ case.

By the bulk equations $T b_c=0$. Differentiating the metric as in
[X148 collar (2)](../X148/pressure-collar.md) gives
$$
 \partial_i F=T(h b_i)-(\partial_\tau V)\cdot X_i/\kappa .
$$
Use $D,L$ of pressure.md and put
$$
 A=TD-\sigma L e_1,\qquad H=T(\sigma U_1+TZ)+\sigma D_1.
$$
The frame components of $TV$ are $(\sqrt\kappa A,\kappa H)$.
Consequently at the centre
$$
 U_y^t A+\kappa Z_y^t H=o(R),\qquad D\cdot A+L H=TF_c=o(R^2).
$$
Indeed $T(h b_i)=2\kappa b_i T F$ there, and
$m\epsilon=\sqrt\kappa$. The coefficient matrix is uniformly
invertible since $U_y\to R(t)$, the planar rotation, and $L\to1$.
So $A_c,H_c=o(R)$. Taking the mean of $A_c$ shows $\sigma=o(R)$.
This gives $T^2U_c=o(R)$ and hence
$$
       U_c=d+o(R),\quad d=\Pi U_c,\qquad D_c=o(R).
$$
Use the exact formula
$F=\sigma U_1+TZ+|D|^2/2+\kappa(\sigma U_1+TZ)^2/2$
at the centre. There $\sigma(U_{c,1}-d_1)=o(R^2)$.
The scalar function $s\mapsto s+\kappa s^2/2$ has derivative
near one, so $QF_c=o(R^2)$ implies $TZ_c=o(R^2)$ by inversion
and subtraction of the mean. Thus $Z_c=o(R^2)$.
Also $Z_y(c)=o(R)$: in $h b=U_y^t D+L Z_y^t$ the centre covector
$b_c$ is constant in time and $\Pi Z_y=0$. Solve by taking the mean
after division by $L$.

It remains to check that this smallness really suffices on a
shrinking disk. Translate vertically by $\epsilon d_2$ and divide
physical lengths by $l=1+\epsilon d_1$. In the chart at
$y=y_c+R z$ put
$$
 \epsilon'=\epsilon R/l,\quad \kappa'=\kappa R^2/l^2,\quad
 \sigma'=l\sigma/R,\qquad U'=(U-d)/R,\quad Z'=l Z/R^2.
$$
These satisfy the original parameter equations and both scaled
parameters tend to zero. The unscaled $U_y$ tends to the seed
rotation and $Z_{yy}\to0$, so by Taylor expansion and the centre
bounds $(U',Z')$ tend smoothly to the seed on the new disk and
a fixed small margin. With $S_d=(l^2-1)/(2\kappa)=o(1)$ the new
label is $S'=(S-S_d)/R^2$, and the new profile is
$a(S_d+R^2 S')$. For instance transform the physical field and
pressure by the factors $l,l^2$ respectively under this spatial
similarity, so $V'=V/l$, $h'=h/l^2$ and $B'=a V'/h'$. All angular
conditions are unchanged. The limiting profile is constant, with
no negative Robin kernels. Since $S-S_{\min}$ on the inner level
is $(S_b-S_{\min})R^2$ with $S_b-S_{\min}\to1/2$, the new section
is a small perturbation of the unit circle and can be regauged
as in pressure §1. The fixed-order one-circle estimate now rules
out a non-QA torus even by itself. This is the desired contradiction.
