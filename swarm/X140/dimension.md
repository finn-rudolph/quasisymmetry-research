# Upper bound of three independent state variables

X140, R21. CLAIM pending review, with exact coefficient checks.
Continue [mixed.md](mixed.md), [algebraic.md](algebraic.md) and
[surface.md](surface.md). The necessary mixed system has a state field of
transcendence degree **exactly three**, algebraic over $w,m,E$.

For the upper bound we exploit the companion equation at large $\ell=E'$.
The variables here are chosen to keep its two highest coefficients simple.

## 1. Coordinates and derivation

Put
$$
 z=x+i y,\quad Z=x-i y,\quad r=zZ,\quad Y=i y,\quad w=1/u,\quad
 \ell=bm/u,\quad T=iS,\quad A=i a,\quad
 h=(T+\ell/2)/r,\quad f=A-\ell h .
$$
Here $h$ differs from the real $h$ of (30). Set $m=iM$, $\alpha=i\alpha_*$,
$b=-iB$, $c=iC$, $g=iG_*$ and $n=iN$. Thus $M=u\ell/B$, $B G_*\ne0$.
These letters for constants simplify real-coefficient algebra, even though
the constants themselves may be complex. In particular $B$ here is a scalar.
Use $D=d/dL$. Then (30) and (31) give
$$
 \begin{aligned}
 Du&=-2ux,& Dr&=\ell-wx/2,& Dz&=r-E z/Z+hz,\\
 D\ell&=2x\ell+B(\alpha_* w-2Y),\\
 Dh&=[f+\ell(2z-Z)+hw x/2+B(\alpha_*w/2-Y-3x)]/r,\\
 Df&=-w[C-dM-G_*(u^2-M^2)/2+B(ur/2+\alpha_*Y)]-hD\ell-\ell Dh .
 \end{aligned}                                                       \tag{38}
$$
We may use $Z=r/z$ throughout. Write $R=D\mathcal B+3B DN/4$.
We need $R=0$. Its degree in $f$ is two. For an explicit way of expanding
this constraint use
$$
 \begin{aligned}
 H&=2E^2+h^2r-h(\ell+wY/2)+w\ell z/(4r),\\
 DN&=-i h_0-6BM^2+u^2(4T+8E Y+2B),\\
 \mathcal B&=u[D(uH)+2uYA]-k_0+3CM-3dM^2/2+G_*M^3/2+(d-G_*M)u^2/2\\
 &\hspace{1em}+B[-13M/8+2Mur+2uM Dx-2u^2 DY+3\alpha_*u x].
 \end{aligned}
$$
In particular
$$
 R/u^2=2 f^2/r+2 f\ell^2/r^2-r(z-Z)h^3+
          O(h^2\ell,h^2,hf,h\ell^2,h\ell,h,f\ell,f,\ell^3,\ell^2,\ell,1).
                                                                    \tag{39}
$$
Here $O$ lists possible remaining monomials with coefficients rational
in $u,r,z$. The complete list is printed by
[complex_chart.py](complex_chart.py) in [complex_chart.txt](complex_chart.txt).
The script also verifies the formulas for $E',S,a,H$ directly in these
coordinates.

If $z$ is algebraic over $u,r,\ell$, then (38) or the original definitions
show all the other variables are algebraic there, since the derivatives of
$u,r,\ell$ are already algebraic. Assume to the contrary that $u,r,\ell,z$
are independent. If $h$ too were independent, take a place over $h=\infty$
with these four variables generic. Equation (39) gives
$f\sim L h^{3/2}$ with $2L^2=r^2(z-Z)$. But then $Df$ has a term of
degree $5/2$ from $z\partial_z L\ne0$ at fixed $r$, since $Dz\sim hz$,
$Dh=O(h^{3/2})$ and the other velocities are bounded. This contradicts
(38). So $h,f$ are algebraic over the four variables.

## 2. At $\ell=\infty$

Take a place over $\ell=\infty$ with $u,r,z$ generic and write $s=\deg h$.
Conjugation of this real trajectory exchanges $z,Z$, sends $h$ to
$\ell/r-h$ and $f$ to $-f-\ell^2/r$. Thus if $f\sim-\ell^2/r$ we can
change to the conjugate place to get $f=o(\ell^2)$. The comparisons below
are of rational powers in $\ell$.

If $s>4/3$, (39) gives $\deg f=3s/2$. For $s=4/3$ it gives
$\deg f\le2$ and at degree four all three terms shown in (39) are allowed.
In either case the coefficients of $h$ at $s$ and $f$ at $3s/2$ must
be independent of $z$. Indeed (38) gives $Dh$ of degree less than $2s$
and $Df$ of degree less than $5s/2$, whereas differentiation of a
$z$-dependent leading coefficient costs $s$ from $hz\partial_z$, strictly
more than all other coefficient derivatives. This is impossible in (39)
because of the factor $z-Z$.

For $1<s<4/3$, (39) first gives $\deg f\le2$ with its degree-two coefficient
either zero or $-1/r$. Choose the conjugate if necessary. Then
$\deg f=3s-2$ by the balance of $f\ell^2$ with $h^3$. Once again both
leading coefficients must be independent of $z$, since $Dh,Df$ have
degrees strictly below $2s,4s-2$ respectively. The same factor forbids
the balance.

Consequently $h=O(\ell)$ and, after the same choice, $f=O(\ell)$.
Write $H_1,F_1$ for their respective coefficients at degree one. On
coefficients of Puiseux series the leading action, after division of $D$
by $\ell$, is
$$
                 \mathcal D=\partial_r+H_1 z\partial_z .
$$
Equation (38) gives $\mathcal D H_1=0$. This implies $H_1$ algebraic over
$u$ alone. Indeed if it depends on $z$ then $z$ is algebraic over
$u,r,H_1$ with these three independent. With $u,H_1$ constant, the
logarithmic derivative $\mathcal D z/z=H_1$ is impossible since an algebraic
function has logarithmic derivative $O(1/r)$ at infinity. Independence
of $z$ gives independence of $r$ by the same equation.

## 3. The next two coefficients

Write $F=F(H_1,u,r,z)$ for the value of $F_1$ forced by (39) at degree
three, using the full expression for $R$ above. With $J=G_*u/B^2$ it is
$$
 \begin{aligned}
 F={}& z[H_1^3r^3/2-H_1^2 r^2+H_1r/2-2-w/(4r)]\\
 &+z^{-1}[-H_1^3r^4/2+H_1^2 r^3/2+5H_1r^2/2-w H_1r/8+r/2]
                    +J(H_1r^2/2-r/4).
 \end{aligned}
$$
Now $\mathcal D F$ equals the coefficient at degree two of $Df$ in (38),
namely
$$
        -(Z+z)(1+w/(4r))H_1-F/r-(2z-Z)/r-J/2 .
$$
The constant coefficient in $z$ of the difference is $3J H_1 r/2$.
Thus $H_1=0$. Even for $G_*=0$ the same conclusion holds, since the
coefficient of $z$ is $H_1^2 r(H_1^2 r^2+2H_1r-5)/2$ and $H_1$
is independent of $r$.

Put $s_*=\max(0,s)<1$, $L=F(0,u,r,z)$. For the following expansion let
$M_*(h)$ be defined by a single coefficient of the displayed rational
formula for $R$,
$$
      M_*(h)=-\frac{r^2}{2u^2}[\ell^2]R\big|_{f=\ell L},
$$
where $h$ is held fixed. It is affine in $h$.
Then
$$
          f=\ell L+M_*(h)+O(\ell^{2s_*-1}).                        \tag{40}
$$
Indeed $R$ has derivative in $f$ asymptotic to $2u^2\ell^2/r^2$ for
$f=O(\ell)$. The trial value on the right without the remainder has
residual of degree at most $1+2s_*$ by (39) and the two coefficient
cancellations, proving (40) by subtraction.

Form
$$
 Q=\left[D(\ell L+M_*(h))-Df\right]_{f=\ell L+M_*(h)}
$$
using (38). It is polynomial in $\ell,h$, with $\ell$ degree one and
constant-in-$\ell$ part of $h$ degree at most two. Its $\ell$ coefficient
$Q_1(h)$ is affine with slope $r(16+3J z)/(2z)$. These identities can be
computed before any substitutions of rational expressions for $h$.
The differentiated remainder in (40) has degree at most $2s_*$, as $D$
costs at most one. Replacing $f$ by the trial value in the brackets costs
no more, since their dependence on $f$ is linear with coefficient of
degree at most one. Thus $Q=O(\ell^{2s_*})$. If $s_*>0$ its term of
degree $1+s_*$ contradicts the nonzero slope. So $h$ is bounded, with
constant coefficient $h_*$ satisfying $Q_1(h_*)=0$.

By (38), $\partial_r h_*=-1/(2z)-w z/(4r^2)-J/4$. Hence
$$
           h_*=wz/(4r)-r/(2z)-J r/4+K(u,z).
$$
After inserting this in $Q_1$ the coefficient of $r^2$ at fixed $u,z$
is
$$
                  \frac{6-73J z-6J^2 z^2}{8z^2},
$$
independent of $K$. This cannot vanish identically, proving the upper
bound. Together with [surface.md](surface.md) this proves the claim.

[chart_edge.py](chart_edge.py) expands the indicated coefficients in §3
by rational arithmetic. Its variable rho is $r$ at fixed $z$, and its G
is $G_*$. See [output](chart_edge.txt). Both scripts run via
`SW_THREADS=1 swarm/sw run X140 swarm/X140/<script>.py`. These are internal
exact checks of the displayed calculations.
