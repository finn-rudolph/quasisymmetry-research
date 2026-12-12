# A binormal second-derivative test without an extremum

X140, R21. CLAIM pending review. This is a further consequence for
[b43e3abd]. None of the earlier results requires this file.

**Theorem.** Let $(B,u)$ be a [normalized vacuum pair](../../lean/statements/N.md)
along a closed embedded field line. Suppose $dG=0$ there and
$D^2G(e_2,e_2)=0$ somewhere there, for the Frenet binormal $e_2$.
Then the curve is a circle and the pair is rotationally invariant,
as in [circle.md §1](circle.md). In particular if $dG=0$ on the
axis of a nonrotational pair, the binormal quadratic never vanishes.
There is no hypothesis on invariant tori or the flux Hessian.

Scale to unit speed. The curvature is positive by the proof of (10)
in [moment.md](moment.md). If $W$ vanishes on a tube use
[extremum.md §§1–2](extremum.md). Otherwise use the analytic coordinates
(18) justified by extremum.md §3. They give $\Psi_2=\alpha X^2/2$ by
$dG=0$, and the squared-binormal coefficient vanishes precisely when
the pure $Y^3$ term of $\Psi$ vanishes. That condition is independent
of the point on the axis. For $\alpha\ne0$ apply [sign.md](sign.md).
For $G=O(\delta^3)$ apply [circle.md §2](circle.md). Thus it suffices
to exclude a noncircular axis for the system (30),(31) of
[mixed.md](mixed.md) with
$$
                         b\ne0,\quad\alpha=0 .
$$
Indeed all its derivations through (32) and the transport of $n$
use neither a sign nor division by $\alpha$. Use $w=k^2$, $u=1/w$
here for the scalar and all other notation from mixed.md.

## 1. Reduction to a pole of the energy

If $m$ is constant, periodicity of $E$ gives $m=0$, hence $y=0$.
At both extrema of $w$ one then has $w=4E$ with $E$ constant, giving
a circle. Likewise constant $E$ implies $m=0$. Thus $m,E$ are
nonconstant, and $r=x^2+y^2$ is nonzero as a germ on a real arc.

The state field of [algebraic.md](algebraic.md) is closed under
differentiation as there. If $u,m$ are dependent it again has
transcendence degree one. For $u$ constant use the first equation
for $d(m^2)/dy$ in that file. Otherwise use its $T,z,c_*,s_*$, where
$z=\sqrt{1+m_u^2}\,u'/(2u)$, $T_u=\sqrt{1+m_u^2}/(2u)$.
If $z$ were transcendental over $u$ we would have
$$
 (x,y)=(-c_*,s_*)z,\quad
 D=z\partial_T+[bmw/(2z)-w_T/8]\partial_z,\qquad
 S=(2s_*-\theta_T)z^3+ws_*z/4.
$$
These follow from $E=z^2+w/4$ and the definition of $S$.
Since $m$ varies, $s_*\ne0$. At $z=0$ the simple pole in $DS$
gives a third-order pole in $D^2S$. But $D(wmy-x)$ has at most
a simple pole, and the right side for $a'$ is regular. This proves
the dimension assertion.

In this one-dimensional field take a pole of $E$ and the meromorphic
time differential $\omega_*=dm/m'$ as in algebraic.md §2.
When this differential is holomorphic, the finite-time comparisons
there apply without change. In particular (33) gives $2bM^2=0$
with $M\ne0$, impossible. We treat the other places next. The
arguments at a pole with $m$ tending to a finite nonzero value
will be useful also for two independent variables.

## 2. A simple pole of the time differential

Differentiation preserves each nonzero leading power and $x$ is bounded.
Unbounded $m$ is impossible since then $y=m'w/2$ has the order of
$mw$ and $E\sim y^2$ would have too high a pole order for $E'=bmw$.
For bounded $m$ we must have a pole of $w$, $x\to X_0\ne0$ and
$y=O(\sqrt w)$ by the same energy equation. Write $y\sim L w^p$.
If $0<p\le1/2$, (35) gives $a\sim (p/2-1) X_0 w y$. Its derivative
has higher pole order than the right side of (31). Thus $y$ is bounded,
$E\sim w/4$, $m\to M\ne0$, $X_0=2bM$. Since $\mathcal B$ is bounded,
the constant term in $n'$ must vanish, so
$$
                              h_0=6bM^2.                          \tag{80}
$$

Rescale by $l=bM$ as in algebraic.md §3, using the same letters after
scaling. Thus $bM=1$, $b h_0=6$. Write
$$
 z=1/w,\quad X=x,\quad Y=y/b,\quad U=bm,\quad
 t=b^2,\quad C=c/b,\quad D=d/b^2,\quad G_*=g/b^3,\quad
 d_j=2X(j-z\partial_z).
$$
Here $d_j Q=z^j (z^{-j}Q)'$. Let $X_0=2,U_0=1,Y_0=V$.
With subscript $*$ for scaled variables use
$$
 \begin{aligned}
 r&=X^2+tY^2,& E_*&=1/4+zr,\\
 S_*&=z(Xd_0Y-Yd_0X)+(E_*+zr)Y,&
 A_*&=d_1 S_*-3UY+3zX,\\
 H_*&=2E_*^2+1/16-z^2[(d_0 X-2tY^2)^2+t(d_0Y+2XY)^2].
 \end{aligned}
$$
These are $zE,zS/b,za/b,z^2H$ in order. The first equations are
$$
 d_0U=2tzY,\quad d_1E_*=U,\quad
 d_1A_*=C-DU-G_*(U^2+tz^2)/2-zr/2 .
$$
The constant term gives $C=D+G_*/2-8V$. At positive exponent $i$
solve successively for $U_i,X_i,Y_i$ with pivots
$-4i,1/2,4(i-1)(2+i)$ in the left minus right differences.
The compatibility at one leaves $Y_1$ free. This again excludes any
fractional exponent. The final equation is $d_0 B_*+3N_*/4=0$ where
$$
 \begin{aligned}
 B_*={}&d_1H_*-2ztYA_*-3CU+3DU^2/2+G_* U^3/2+
        tz^2(D+G_* U)/2\\
       &\qquad-13U/8+2zUr+2zU d_0 X+2tz^2 d_0Y,\\
 N_*={}&6-6U^2-tz(4S_*+8 E_*Y+2z).
 \end{aligned}
$$
These are $\mathcal B+k_0$ and $bn'$ from (31).

Here are the finite elimination details. At order one the compatibility
and final equation give
$$
 tV(D+G_*)=9tV^2+4,\qquad tV(48V+1)=64 .
$$
Eliminate $t,D$, so $D+G_*=12V+1/16$. At each rational substitution
$p/q$ in a polynomial of degree $j$ in that variable multiply by $q^j$.
Use denominator $V(48V+1)$ for $t$ and denominator one over the rationals
for $D$. Use each linear equation $a z_0-c_0=0$ to substitute $c_0/a$
without first simplifying it. At orders two and three the respective
pivots for $Y_1,G_*$, up to nonzero numbers, and their gcds with the
numerators are
$$
 \begin{array}{c|c}
 V(48V+1)(192V+7)&V\\
 V^3(48V+1)^2(192V+7)^2(64V+1)(384V+5)&V^3(48V+1)^2.
 \end{array}
$$
Thus both pivots must be invertible at any solution. At orders four and
five the gcd is proportional to
$$
 V^7(48V+1)^4(192V+7)(2048V^2-288V-7).
$$
Modulo the last quadratic the two substitutions give
$Y_1=2$, $G_*=12V+1/16$, hence $D=0$.
[zero_shear.py](zero_shear.py), [output](zero_shear.txt) checks this
over the rationals using ordinary power series modulo $z^6$ and
the indicated pivots. The Euler derivative preserves the truncation ideal.

The whole solution of the first three equations is now forced:
$$
       X=2U,\qquad Y=V+2z,\qquad U^2=1-tVz-tz^2,\qquad U_0=1 .
$$
Indeed $r=4+tV^2$ is constant and $d_0U=2tzY$ directly. Then
$S_*=2zrV+V/4+z/2$, $A_*=-2VU$, and
$d_1 A_*=-8V+4tV^2 z$ as required. Uniqueness of all coefficients
proves these identities in the function field.

Both possible roots $V$ are real and give $t>0$: the positive root
is clear, and the negative root is strictly below $-1/48$ by
substitution. Returning to the unscaled variables, $M^2$ is real by
(80) and $t=b^2/(bM)^6>0$, so $M^2>0$. The scale was real.
But at both extremal values of positive nonconstant $w$ we have $X=0$.
This would require two positive roots of $1-tVz-tz^2=0$, impossible.
This excludes every simple time pole at a pole of $E$.

## 3. A higher pole of the time differential

As in algebraic.md §2 take a scaled negative power $v$ of a uniformizer
with $v'\to1$. Orders below are degrees in $v$. In particular $x=O(1/v)$.

**Unbounded $m$.** If $m\sim Mv^p$ with $p>0$, $w\sim K v^j$, then
$E$ has degree $j+p+1>0$ by $E'=bmw$. Hence $E\sim y^2$ and $j+p=3$,
$y$ has degree two. Formula (35) gives $a'=o(v^4)$ since $j<3$.
In (31) the $-by^2/2$ term is dominant unless $g\ne0$ and $p\ge1$.
For $p>1$ the $-gm^2w/2$ term then dominates. At $p=1$ the two
leading equations at $s=-2$ in algebraic.md §2 give
$4gM^2=-b^2 M$ and $2gM^2=9b^2 M$, impossible.

**Nonzero finite limit of $m$.** Put $m\to M\ne0$, $w\sim K v^j$.
Now $E$ has degree $j+1>0$, $E\sim y^2$, say
$y\sim L v^{(j+1)/2}$ with $(j+1)L^2=bMK$. Since $m'=2y/w$
has degree below $-1$, $j>3$. Formula (35) gives
$$
 a\sim (1-3j) K L v^{(3j-1)/2}/8 .
$$
Comparison with $a'\sim-by^2/2$ gives $j=5$, $L=49K/(2b)$.
Also $\mathcal B\sim-2 L^4 v/K^2$, since $H\sim-2y^4$ and the only
other contribution at degree one is $2bmr/w$.
Thus $b h_0=(6+2/27)(bM)^2$.

Use the scaling and constants of §2 with $bM=1$, now $b h_0=164/27$.
Write $z=(1-bm)/49\sim v^{-1}$, $U=1-49z$ and
$$
 w=\frac{6b^2}{147^2}z^{-5} W,\qquad
 y=\frac b{147} z^{-3}Y,\qquad W_0=Y_0=1,
 \qquad d_j=(Y/W)(j-z\partial_z).
$$
Here $d_j Q=z^{j-1}(z^{-j}Q)'$. Keep coefficients through order two,
including any Puiseux powers. Put
$$
 \begin{aligned}
 X&=x/z=d_5 W/(2W),& R&=Y^2,&
 E_*&=R+3 z W/2,\\
 S_*&=(E_*+R)Y,& A_*&=W(d_3Y/4-XY),&
 H_*&=2E_*^2+9z^2W^2/4-4R^2 .
 \end{aligned}
$$
Here $E_*,S_*,H_*$ scale $E,S,H$ by powers two, three and four of
$147z^3/b$, respectively, and $A_*=147^3 z^7 a/(6b^3)$ by (35).
Terms omitted in these expressions have order at least seven, since
$x=O(z)$ and differentiation raises order by at least one.
To the required orders the equations are
$$
 \begin{aligned}
 d_6 E_*&=6WU,\qquad d_7 A_*=147z W(C-DU-G_* U^2/2)-49R/4,\\
 B_*&=d_7(H_*/W)/(36W)-zY A_* /(3 W^2)+U R/(3W)\\
 &\hspace{4em}+z(-3CU+3DU^2/2+G_*U^3/2-13U/8),\\
 N_*&=164/27-6U^2-49z(4S_*+8E_*Y)/(12W^2),\qquad d_1 B_*+3N_*/4=0 ,
 \end{aligned}
$$
where $B_*=z(\mathcal B+k_0)$ and $N_*=bn'$.
For the first two residuals (second multiplied by four) the coefficient
matrix in $Y_i,W_i$ at exponent $i>0$ is
$$
 \begin{pmatrix}18-2i&-12\\ i^2+7i-49&49+14i-2i^2\end{pmatrix}.
$$
The determinant $4i^3-52i^2+238i+294$ is positive since its derivative
is positive. Thus there are no fractional terms through order two.
Order one in the last equation forces
$C-D-G_*/2=-570189/392$, but order two then gives
$-40058047/8=0$. [high_time.py](high_time.py) checks these two steps
and the separate definition of $a$ ([output](high_time.txt)).

**Zero limit of $m$.** Write $m\sim Mv^{-p}$, $p>0$, $w\sim K v^j$.
Then $E$ has degree $j-p+1>0$ and
$y\sim -p M K v^{j-p-1}/2$. For $p<1$ we have $E\sim y^2$ and
$j=p+3$. Formula (35) gives $a'$ of degree at most $j<4$, whereas
$-by^2/2$ dominates at degree four. For $p>1$ the relation $E=o(w)$
requires $y^2\sim-w/4$, $j=2p+2>4$. Hence $S\sim-wy/4$ and $S''$
strictly dominates both $(wmy-x)'$ and the right side of (31).

It remains to consider $p=1$, when $0<j\le4$. For $j<4$ one has
$E\sim w/4$, $bM=j/4$, $y\sim -MK v^{j-2}/2$. From (31),(35),
$$
 \begin{aligned}
 a&=M K^2(j+2)v^{2j-3}/8+3b x+o(v^{2j-3})\quad(j\ge1),\\
 \mathcal B&=-k_0-(3c+7b/8)M/v+o(1/v)+O(v^{-2j}),\\
 n'&=h_0+(-6b M^2+3M/2)v^{-2}+o(v^{-2})-2b w^{-2}.
 \end{aligned}
$$
For the second line use $H\sim3w^2/16$ and $x\sim j/(2v)$,
so that $w^{-1}(H/w)'\sim3x/8$. For $j<1$ the possible $3b x$
in (35) contributes only $O(v^{-j-3})$ through $w^{-2}ya$.
The last equation of (31) after differentiation gives $h_0=0$,
then excludes $j<1$ by the term in $w^{-2}$ in $n'$.
For $1\le j<4$, $c=0$ from $a'$. At degree $-2$ the companion gives
$$
       b M(2-9j/8)-{\bf1}_{j=1}\,3b^2/(2K^2)=0 .
$$
For $j>1$ this would give $j=16/9$. Then $d=0$ by comparison at
degree $j-1$ in $a'$, and at degree $2j-4$ we get
$(j+2)(2j-3)=-bM$, impossible. For $j=1$ we get $K^2=48b^2/7$,
$M^2 K^2=3/7$. Thus $d=g=0$ by comparison at degrees zero and
$-1$ in $a'$. At degree $-2$ the equation is
$3M K^2+12b=b(1+M^2 K^2)$, including the contribution of $3b x$,
again impossible.

At $j=4$ put $J=M^2K/4$, $Z=bM=4J+1$, the latter from $E'$.
Now (35) gives $a\sim 3MK^2 v^5/4$ and $a'$ gives
$c/b=15J/Z+J/2$. In (31) the coefficients of $v^{-1}$ in
$\mathcal B$ and $v^{-2}$ in $n'$ are respectively
$$
           8J(J+1)-Z(2J+7/8)-3cM,\qquad
           -6b M^2+(8J+3/2)M .
$$
Indeed $H/w^2\to-2J^2+J+3/16$ and $-2ya/w^2\sim 3J/v$.
The companion then gives $84J^2-37J+5=0$. Its roots are nonreal
and $\operatorname{Im}(15J/Z+J/2)=(15/|Z|^2+1/2)\operatorname{Im}J$
cannot vanish. This contradicts the reality of $c/b$.

Thus there is no pole for the nonconstant $E$, proving the
independence of $w,m$.

## 4. Two and three independent variables

If the state is algebraic over $w,m$, use [surface.md](surface.md)
with $X=\deg_w x$, $Y=\deg_w y$. In the fast case $X>Y-1$ the same
formal substitution $m(\xi)\to M$ generic works since the $\alpha$
term is absent. The time differential is
$-N\,d\xi/(2\xi x)$ for $w=\xi^{-N}$. When $X>0$ the finite-time
contradiction of surface.md §1 applies. When $X\le0$, $D$ does not
raise degree, so $E'=bmw$ implies $E$ has a pole. For $X=0$ the
time differential has a simple pole, contradicting (80) since $M$
is generic. For $X<0$ it has a higher pole, excluded by the calculation
in §3 at nonzero finite $M$. Only the initial relation
$b h_0=(6+2/27)(bM)^2$ is needed here.

For $X\le Y-1$ and $Y<1$ the derivative raises degree by at most
$Y-1$. The equation for $E'$ gives $\max(1,2Y)+Y-1\ge1$, so $Y\ge2/3$.
Then (35) gives $a'$ of degree at most $3Y-1<2Y$, impossible because
$-by^2/2$ dominates on the right. For $Y\ge1$ use the weight proof
(36),(37) of surface.md directly. If $p=1$ there, a leading term of
degree zero for $x$ would now give $60 w x^3=0$ at the leading degree
upon differentiation of (37). But $x=o(1)$ is also impossible by
(37) itself since $b\ne0$ and $\alpha=0$. Thus the state is not
algebraic over $w,m$. Their independence with $E$ follows as in
surface.md §4.

Finally [dimension.md](dimension.md) uses no nonzero $\alpha$,
with the coefficient of $z$ in §3 also covering $g=0$.
The three-dimensional exclusion of [energy.md](energy.md) through
(45) applies directly. At a nonzero double root $v_0$ in (45)
we still have $A_1=0$ by the coefficient of $m^2$. Therefore
$(s_0-h_c)(v_0-4)=0$ since $D_c=4(s_0-h_c)$. The first factor
vanishes only for $h_c^2=2$, whose only double root is zero.
But $Q(4)=-16s_0^2\ne0$. This replaces the step there using
$\alpha\ne0$. The remaining case $v_0=0$ works unchanged.
The argument in [angle.md](angle.md) is also unchanged, including
the tie where $\alpha=2b m^2$ is impossible. This excludes the
last dimension and proves the theorem.
