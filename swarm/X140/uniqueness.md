# The oriented axis determines the field when dG vanishes

X140, R21. CLAIM pending review. Another consequence for [b43e3abd],
independent of the long mixed-quadratic exclusion, including sign.md
and zero_shear.md.

**Theorem.** For a [normalized vacuum pair](../../lean/statements/N.md)
with $dG=0$ along a noncircular closed axis, the oriented axis alone
determines the germ of the pair once axis speed is fixed. In particular
the field inherits every Euclidean symmetry of the axis, with the
appropriate sign for reversal of orientation.

In the notation of [axis_moments.md](axis_moments.md) we prove more
about a noncircular axis. The functions $E,m$ are both nonconstant,
and the three functions
$$
                         1,\quad m,\quad m^2+\nu^2                \tag{85}
$$
are linearly independent over the constants. Consequently (81)
determines the three quadratic coefficients of $G$ uniquely for
a chosen additive constant of $m$. In particular no planar
noncircular curve qualifies.

## 1. The possibilities for a dependence

Use unit speed. If $W$ vanishes on a tube then
[extremum.md §§1–2](extremum.md) with $dG=0$ already gives a circle.
That particular proof needs only the two moments, the fourth-order
identity (27) and the closure test of constant_energy.md §4.
Otherwise use (81)–(83). The real periodic analytic function
$m$ is determined by the oriented axis up to an additive constant,
since (81) specifies $\alpha$ and $m'$. Adding a constant to $m$
is just replacing $Y$ by $Y+$ that constant times $X$ in (18).

If $m$ is constant then $y=-\alpha w/2$. At each extremum of $w$
we have $x=0$ and hence $E'=0$. By (81) the function
$a+2bm+c(m^2+\nu^2)$ must therefore vanish at both turning values.
If these values differ this makes $E$ constant. But at each extremum
$4E=w+\alpha^2 w^2$, strictly increasing in $w>0$. Thus $w$ is constant
and so is $y$. Closure of a constant-curvature constant-torsion
curve gives $y=0$ and a circle. This also deals with $y=0$ directly.

If $m$ varies, any real dependence of (85) gives, after shifting $m$,
$$
                       m^2+\nu^2=R^2,\qquad R>0 .
$$
A complex dependence would give a real one. Write
$$
 \begin{gathered}
 m=R\tanh(2z),\quad \nu=R\operatorname{sech}(2z),\quad
 w=\cosh(2z)/R,\quad t=z',\quad d=\alpha/R,\\
 x=t m/R,\qquad y=t\nu/R-\alpha w/2,\\
 E=t^2-dt+V(z),\qquad V=\alpha^2 w^2/4+w/4,\\
 E'=F_*(z)=w(A+b m),\qquad A=(a+cR^2)/2,\\
                 (2t-d)t'=F_*-V_z t .                           \tag{86}
 \end{gathered}
$$
These follow from $m'=2t\nu^2/R$ and (81). In particular $z$ is
a nonconstant real analytic periodic function.

## 2. Zero shear on the dependent locus

Let $\alpha=0$. At both extremal values of $z$ one has $t=0$,
so (86) gives $F_*=0$ there. This forces $A=b=0$, hence $E$ constant.
Differentiating off the turning points and extending gives
$$
 t'=-w m/(4R),\qquad t''=-wt/2,\qquad
 p=-wm^2/(4R^2),\quad q=-m/(4R^2),\quad S=t/(4R).
$$
For example $p+i q=t'(m+i\nu)/R$, since the logarithmic derivative
of $m+i\nu$ is $-2iy$. Thus $Lx+Ky=cRt$, and
$2\nu m(r+2p)+4\nu^2 q=2\nu m r-m$.
Equation (83) reduces to
$$
        t/(2R)+8cm=B_3/2+C_3m+3D_3 R^2/2+
                              c[n+2E\nu m-10m] .
$$
Each interior value of $z$ occurs with both signs of $t$ and equal
magnitude. Indeed $t^2=E-w/4$, whose two roots as a function of
$z$ are the minimum and maximum values. This immediately rules out
$c=0$. For $c\ne0$ we obtain
$$
              n=t/(2cR)+d_0+d_1 m-2E\nu m
$$
for constants $d_i$. Compare its derivative with (82) at the two
signs of $t$, and take their mean. Only $t'/(2cR)$ survives on
the left, while the terms of (82) involving $S,y$ drop out. We get
$$
             -wm/(8cR^2)=6P_0+4cR^2m .
$$
This is impossible on the interval: $wm=m/\sqrt{R^2-m^2}$ is
not affine there. Thus zero shear is excluded on this locus.

## 3. Nonzero shear on the dependent locus

Let $\alpha\ne0$. If $F_*=0$ identically, at a turning point $t=0$
the equation $E=t^2-dt+V$ gives $t$ analytically as a function of $z$
since $d\ne0$. Uniqueness of the scalar ODE would make $z$ constant.
Thus $F_*$ is not identically zero. By periodicity it takes both signs.
In particular $b\ne0$ and $A\pm bR\ne0$, since $|m|<R$ on the real orbit.

Write $h=\exp(2z)$. All coefficients in (86) are rational in $h$,
and $h'=2ht$. First $t$ is algebraic over $h$. Otherwise work
in the rational function field of independent $h,t$. At $t=d/2$,
$t'$ has a simple pole: $F_*-(d/2)V_z$ is nonzero as a rational
function since $V_z$ has degree two and $F_*$ degree one at $h=\infty$.
In $S=xy'-yx'+(E+r)y$ the coefficient of $t'$ is
$x\nu/R-ym/R=\alpha w m/(2R)\ne0$, so $S$ has a simple pole.
Differentiation increases each positive pole order by two due to
$t'\partial_t$, with nonzero leading coefficient. The $S''$ term
in (83) therefore has pole order five. The other quantities there,
apart from $cn$, have pole order at most one by (86), including
$p,q$. This is impossible for $c=0$. Otherwise $n$ has order five,
contradicting (82), whose right side has at most a simple pole.
This proves algebraicity.

Now take a place over $h=\infty$ and use Puiseux degrees in $h$.
Write $s=\deg t$. The leading degrees of $w,F_*,V_z$ are $1,1,2$.
If $s>0$, the left side of (86) has degree $3s$ because
$t'=2ht\partial_h t$, and the right side has degree $2+s$.
This forces $s=1$. But then $2h\partial_h E=F_*/t$ has a nonzero
constant term, impossible for an algebraic $E$. For $s\le0$ the
left side is bounded, so $F_*$ and $V_z t$ must cancel at leading
degree, giving $s=-1$.

In this last case $x=O(h^{-1})$, $y\sim-\alpha w/2$,
$r\sim y^2$, $p\sim-2y^2$, $q=O(1)$. Arclength differentiation
lowers degree by at least one. Thus $S\sim 2y^3$, and the left
side of (83) is bounded. The right side, apart from $cn$, is
$O(h)$, and its only possible degree-one term comes from
$2\nu L(r+2p)$. If $c=0$ this term has degree one since $L=b\ne0$,
impossible. If $c\ne0$ then $n=O(h)$ and $n'=O(1)$, contradicting
(82) in which $-\nu^2(4S+8Ey)\sim-16\nu^2 y^3$ has degree one.
This proves (85).

If $E$ were constant on a noncircular axis, (81) and (85) give
$a=b=c=0$. Then $G=O(\delta^3)$ and
[circle.md §2](circle.md) forces a circle. This last consequence
uses the constant-energy argument and [409e2084]. It is unnecessary
for the independence or the uniqueness proof.

## 4. Identical quadratic data force identical fields

Compare two normalized pairs with $dG=0$ and the same oriented
noncircular axis, both of unit axis speed. They have the same
matrix $DB$ on the axis by [moment.md §2](moment.md). They also
have the same $\Psi_2$ in physical normal coordinates by (19).
Subtract constants so the primitives vanish on the axis.
The witnesses are analytic and their flows have identity time-$\mathcal L$
map by [extremum.md §3](extremum.md), with $\mathcal L$ the axis length.
Their first derivatives on the axis agree by
$Fu=B+\nabla\Psi\times B$.

Suppose the harmonic potentials first differ in transverse degree $j+1$,
$j\ge2$, and let $Q$ denote that homogeneous difference. Then
$Q$ is planar harmonic, $B-\widetilde B=O(\delta^j)$,
$F-\widetilde F=O(\delta^{j+1})$ and
$$
              G-\widetilde G=2k\,\partial_s Q+O(\delta^{j+1}) ,
                                                                    \tag{87}
$$
where $s$ is physical normal distance in direction $e_1$ with sign.
Indeed both reference fields have transverse velocity of order at least
one, and the Frenet tangential derivative preserves degree, exactly as
in [symmetry.md §1](symmetry.md). The displayed leading coefficient
is nonzero as a germ and harmonic of degree $j$.

We claim $\Psi-\widetilde\Psi=O(\delta^{j+1})$. Otherwise let its
first nonzero term have degree $i\le j$, so $i\ge3$. By (10),
$G=-Z\Psi$ with $Z=B\times\nabla F$ and
$Z-\widetilde Z=O(\delta^j)$. Thus the degree-$i$ difference of the
primitives is independent of the binormal coordinate, since
$Z=2k e_2$ on the axis. Also it is invariant under the leading
magnetic transport, since $B\Psi=0$ for each pair. By (15) it is
$d_* X_1^i$ for a **constant** $d_*\ne0$, with $X_1=ks$.

In the periodic coordinates $(\chi,X,Y)$ of the first pair, the
degree-$(i-1)$ difference of the two witnesses consequently has
transverse part
$$
                         (0,-i d_* X^{i-1}).
$$
Indeed $Fu=B+\nabla\Psi\times B$, and on the axis $dX,dY$ on
the normal plane are $k\,ds$ and $dt/k+mk\,ds$ for binormal coordinate
$t$. The first witness has zero transverse velocity identically.
The second, with the opposite displayed leading term, has displacement
over time $\mathcal L$ to this degree equal to $\mathcal L$ times that
term. During a bounded time the transverse position changes by
$O(\delta^{i-1})$, and substitution in this polynomial costs degree
$2i-3>i-1$. This contradicts its identity time map, proving the claim.

Hence $u-\widetilde u=O(\delta^j)$.
Since $uG=\widetilde u\widetilde G=0$ and $dG=d\widetilde G=0$
on the axis, we have $u(G-\widetilde G)=O(\delta^{j+1})$. Therefore
the first term in (87) is one fixed homogeneous polynomial
$P_j(X_1,Y_1)$ with $Y_1=t/k+mks$. Harmonicity in the physical plane
requires
$$
      (\partial_X^2+2m\partial_X\partial_Y+
                    (m^2+\nu^2)\partial_Y^2)P_j=0
$$
at every arclength. By (85) every second derivative is zero, impossible
for $j\ge2$. Thus the fields agree and the witnesses agree by
$Wu=\nabla F\times\nabla G$ and continuity.

For an isometry $R$ with orthogonal part $O$ acting on the axis by
an arclength sign $\epsilon$ and shift, apply uniqueness to the
pulled-back pair $\epsilon O^t(B,u)\circ R$, meaning the same
operation on each vector field. This proves the asserted inheritance.

## 5. Consequences using the longer binormal test

By [zero_shear.md](zero_shear.md) a noncircular axis in this theorem
must have $c\ne0$. Indeed $D^2G(e_2,e_2)=4c\nu$ in the notation
here. Thus **no isometry can reverse the arclength orientation** of
this axis. Such an isometry would take $G$ to $-G$ by uniqueness
while preserving the binormal line, contrary to the strict common
sign of this second derivative. In particular ordinary stellarator
symmetry acting by reversal on the axis is excluded in this case.

Also when $dG=0$ and the axis is noncircular the functions $W,G$
vanish to orders exactly one and two there. Indeed $W=Z G$ and
$Z=2k e_2$ on the axis, so $D_{e_2}W=8c/k$.
The surface $W=0$ is regular there. This distinguishes the remaining
normalized problem from a field with nonvanishing $W$ on a punctured
tube.
