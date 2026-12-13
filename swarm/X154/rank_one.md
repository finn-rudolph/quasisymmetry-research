# The missing rank-one orientation

**CLAIM. Written proof, internally checked.** Together with
[continuation.md](continuation.md) this treats every nonzero primitive
Hessian. The proof here uses no assumption on the order of the minimum
in the null direction and no hypothesis excluding rational plateaus.

## Statement and setup

Assume the hypotheses of the brief. Use the notation, identities
(2)–(7) and conventions of [continuation.md](continuation.md).
Suppose the transverse Hessian of $\Psi$ has rank one and its kernel
is the binormal $L$ of the circle. We prove $K=R$ near the core.

Use the field-line frame $T=B/b$, $b=|B|$, $N$ the unit vector in
the direction of $c-(c\cdot T)T$, and $L=T\times N$. Set
$c_n=c\cdot N>0$. These are smooth close to the circle, whose inward
normal and constant binormal agree with the frame there. At the core
$c=c_n N$ and $Dc$ is tangent to the circle. We have $dp=0$ there by
the first-integral hypothesis (or [S6's bound](../../rounds/R22/strategy/strategy.tex#L772)).
Thus $\nabla F=2c$ there. In the frame $(N,L,T)$ at every core point
the transverse block of $M=\nabla B$ is
$$
               \begin{pmatrix}0&0\\ \delta&0\end{pmatrix},
                        \qquad \delta\ne0.                      \tag{13}
$$
Indeed $\nabla\Psi=B\times K$, $K=(A/b)T$, and both $\nabla_N K$
and $\nabla_L K$ are tangent there since the first jet of $K$ agrees
with the rotation. The transverse Hessian therefore has rows $A/b$
times the $L$ row and $-A/b$ times the $N$ row of that block.
Also $T\cdot M L=0$ from $LF=0$, and $L(DH)=0$ at the core.

In the smooth disk quotient by the free action, replace $\Psi$ by
$\pm(\Psi-\Psi_0)$ for labeling only, choosing the sign of the
nonzero eigenvalue. Denote the result by $h$. On a small transverse ray
in the nondegenerate direction the radial derivative is positive.
Every sufficiently small leaf projects to a simple circle encircling
the origin and meets this ray. Since $h$ is a function of the regular
label off the core, it is regular on all these circles, strictly increasing
outward and positive. To see monotonicity, the derivative along the ray
never vanishes and nested circles have ordered first intersections.
Take smooth disk coordinates $v,w$ with $h=v^2+g(w)$ by solving
$h_v=0$ for the center at each $w$ in initial coordinates, then
absorbing the smooth positive quadratic factor by a square root.
Here $g(0)=0$ and $g$ is strictly increasing away from zero on either
side since $h$ is regular off the core. This includes a flat $g$.
The filled sublevels $E_\epsilon=\{h\le\epsilon\}$ are compact small
solid tori invariant under $B,K$. Every point joins the core by a path
of length $o(1)$ in $E_\epsilon$, uniformly as $\epsilon\downarrow0$.
Use first $v\to0$ then $w\to0$ at fixed longitude in a smooth product
chart.

## Uniform differential estimates and the limiting forms of the jets

Fix $m=5$. We will use
$$
 |\nabla^{m+1}u|+|L(\nabla^m U)|\le C |j^m(U,V)|.              \tag{14}
$$
For the scalar estimate freeze coefficients in homogeneous degree
$m+1$ as in (8)–(9) of continuation.md. Equations (2), (4), (7)
give the three operators $B\cdot\nabla$, $\Delta$,
$(c\cdot\nabla) S$ on $u_{m+1}$ modulo the indicated right side.
At the core their common kernel is zero. A homogeneous element depends
only on the two transverse polynomial variables $x,y$ and is harmonic.
By (13) the third condition is $\partial_x^2\partial_y u_{m+1}=0$.
On the span of $(x\pm i y)^{m+1}$ this map is injective. Thus a bounded
left inverse persists on a neighborhood of the core. The same estimate
holds with $m$ reduced by one. To see the second bound in (14), write
$U=(u/c_n)N+z L$. The divergence equation in (2) expresses $Lz$ in
terms of first derivatives of $u$ and zero-order data $U,V$. Differentiate
$m$ times and commute $L$ past the derivatives. The new commutator
costs only $j^m z$, proving (14).

Suppose that $U,V$ do not vanish on any neighborhood. Divide their
values and all derivatives by
$$
                  C_\epsilon=\sup_{E_\epsilon}|j^m(U,V)|>0 .
$$
We keep the same letters for the divided unknowns $U,V,u,d$ below.
All equations are homogeneous in them with the original smooth
coefficients unchanged. Lower jets $j^{m-1}(U,V)=o(1)$ uniformly by
the short paths and vanishing on the core. We claim that uniformly
on $E_\epsilon$,
$$
 \nabla^m U=e\,L\otimes (N^\flat)^{\otimes m}+o(1),\qquad
 \nabla^m V=f\,L\otimes (N^\flat)^{\otimes m}+o(1),          \tag{15}
$$
where $e=L\cdot(\nabla^m U)(N,\ldots,N)$ and similarly $f$ for $V$.
To prove this, take any converging subsequence of points and normalized
$m$-jets with $\epsilon\to0$. The frozen equations at the limiting core
point hold exactly on the top homogeneous polynomials since lower jets
vanish. The estimate (14) with $m$ reduced by one gives $u_m=0$ in the
limit. Equation (2) therefore gives independence from the third polynomial
variable for both vector polynomials, both transverse divergences zero,
$U_m$ along $L$ and $(V_m)_T=0$. Thus $U_m$ is proportional to $L x^m$.
Now $d_m=c_n(V_m)_N$ and $\Delta d_m=0$ by (5). In (6),
$T_{V_m}=\delta\partial_y(V_m)_N$, $P$ is tangent to the core and
$S d_m=c_n\delta\partial_x\partial_y(V_m)_N$. Hence
$$
 G\cdot\Delta U_m-4c_n\delta\partial_x\partial_y(V_m)_N=0.
$$
The first term is proportional to $x^{m-2}$ and the second harmonic.
As $m-2\ge2$, both vanish. The mixed derivative is injective on the
two-dimensional space of harmonic polynomials of degree $m\ge3$.
Thus $(V_m)_N=0$ and divergence gives $V_m$ proportional to $L x^m$.
Compactness proves (15) uniformly.

## Propagation along magnetic lines

We next show
$$
                        De=f+o(1),\qquad f=o(1) .             \tag{16}
$$
In differentiating $e$ along $B$, the derivatives of the moving unit
vectors make $o(1)$ terms by (15) and unit length. By (2) the leading
terms of $D\nabla^m U$ are $M\nabla^m U+\nabla^m V-
(K/A)\otimes\nabla^m u$, minus the action of $M$ on each argument
slot of $\nabla^m U$. In components the slot rule comes from
$[D,\partial_j]=-(\partial_j B_i)\partial_i$. The terms containing
$M$ in the selected component vanish in the limit by (13) and (15).
This proves the first relation.

Use the trace $f_*=L\cdot(\nabla^{m-2}\Delta V)(N,\ldots,N)$.
It equals $f+o(1)$ by (15). Then $D f_*=o(1)$. Indeed the same
slot rule applies to $\nabla^m V$ with output term $-M\nabla^m V$.
The traced slots contribute only $N\cdot M N$ times a bounded factor
in the limit and the output term uses $L\cdot M L$. The remaining
term is the chosen component of
$-\nabla^{m-2}\nabla\Delta u=2\nabla^{m-2}\nabla T_V$ by (4).
Its leading part vanishes since $T_V$ contracts the limiting tensor in
(15) with $N\cdot M L=0$. This computation never differentiates an
$o(1)$ remainder.

Both $e$ and $f_*$ are bounded on the compact invariant set. Integrate
$De=f_*+o(1)$ along a magnetic line for any fixed time $T_0>0$.
Since $D f_*=o(1)$, this bounds $|f_*|$ uniformly by
$2\sup|e|/T_0+o_{T_0}(1)$. Let $\epsilon\to0$ first, then let
$T_0\to\infty$. This proves (16).

## Periodicity and a level of total pressure

There is a uniform bound $|Le|\le C$ by (14). The function $H$ has
nonzero differential on the disk near zero, so use $H$ itself and
a coordinate $y_0$ there chosen so $L y_0>c_*>0$ throughout a small
tube. This is possible since $L$ projects at the core to a nonzero
direction independent of longitude in a product chart using the action.
Indeed the action has the first jet of the rotation there.
We have $LH=KH=0$. In each closed interval component of a disk slice
$H=\mathrm{const}$ in $E_\epsilon$ there is a point with
$\partial_{y_0}h=0$, by equal boundary values of $h$ and Rolle's
theorem. A singleton component also has zero derivative, since a
nonzero derivative would give an interval on one side. Flow along
$\pm L$ from the original point to such a fiber. The length is
$o(1)$ uniformly by the shrinking disk and the lower bound on
$L y_0$. The value of $e$ changes by $o(1)$.

On that entire $K$ circle, $DH=0$. In fact at the disk point $dh$
is proportional to $dH$, and $B$ kills $h$ (at the core $DH=0$
directly). Hence $K=(A/F)B+(K\cdot L)L$ there and $K\cdot L=o(1)$.
By (16) and the $L$ bound, $Ke=o(1)$ around the whole circle.
It remains to justify that $e$ has mean $o(1)$ there.

Let $\Phi_t$ denote the flow of $K$, and $\theta$ the geometric
longitude with $R\theta=1$. Put $q=(1-a)/C_\epsilon$, using the
original $a$. Then
$$
 (K-R)/C_\epsilon=U+q K,\qquad
 Kq=-\operatorname{div}U,\qquad
 \left\langle q K\theta+U\theta\right\rangle_K=0 .          \tag{17}
$$
The last identity follows by winding once. Equation (2) makes
$\operatorname{div}U$ of order zero in the divided variables. Integrate
$Kq$ from the starting point up to each $t\in[0,2\pi]$ and use the
last identity to solve for the starting $q$, since
$\langle K\theta\rangle_K=1$. The bounded derivatives of this fixed
flow on the small tube thus give $j^m q=O(1)$ and $j^{m-1}q=o(1)$.
Let $L_0$ be the fixed axial unit vector agreeing with $L$ on the core.
The $K$ average of $(K-R)\cdot L_0$ vanishes exactly by periodicity
of height and $R\cdot L_0=0$. Differentiate that average $m$ times
in the initial $N$ direction (a constant vector at the selected point)
and divide by $C_\epsilon$. Lower terms tend uniformly to zero by
(17), as does the top $q$ term because $K\cdot L_0=o(1)$. Further,
$d\Phi_t N=N\circ\Phi_t+o(1)$ uniformly for the bounded times,
since this holds exactly on the core. Thus (15) gives
$\langle e\rangle_K=o(1)$ as required.

The small variation around the selected circles and along the short
$L$ segments now gives $e=o(1)$ everywhere. Together with (15)–(16)
this contradicts the normalization. Consequently $U=V=0$ in a
neighborhood, and (17) or the least periods give $K=R$ there.
