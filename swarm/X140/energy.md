# Three independent variables, at large energy

X140, R21. CLAIM pending review. Continue [dimension.md](dimension.md).
Here the field is algebraic over $w,m,E$, which are independent. We will
exclude that possibility using equations [(29)–(31)](mixed.md) alone.

## 1. Scaling

Take a place over $E=\infty$ with $v=w/E$ and $m$ independent in the
coefficient field. Write
$$
 e=E^{-1/2},\quad R=1-v/4,\quad X=e x,\quad Y=e y,\quad X^2+Y^2=R,
 \quad l=bm,\quad D=d/dL,\quad \partial=eD .
$$
We use Puiseux expansions in $e$ over the algebraic closure of $\mathbb C(m,v)$.
In particular all the leading coefficients below are algebraic in $m,v$.
Recall $r=x^2+y^2$ and put
$$
 s=e^3 S,\quad h=(s-vY/2)/R,\quad A_*=e^4 a,\quad
 H_*=e^4 H,\quad C_*=e\mathcal B .
$$
Direct rescaling of (30),(31) gives
$$
 \begin{aligned}
 \partial v&=2vX-e l v^2,\qquad
 \partial e=-e^2 l v/2,\qquad
 \partial m=e\alpha+2e^2Y/v,\\
 \partial X&=(2Y-h)Y-v/4+e l v^2 X/(8R),\\
 \partial Y&=(h-2Y)X+e l v^2 Y/(8R),\\
 \partial s&=A_*+ e l v(3Y-3s/2)-3b e^3 X,\\
 \partial A_*&=-2e l v A_*-e^2 b\alpha vY+
              e^3[v(c-dm-gm^2/2)-bR/2]-e^7g/(2v),\\
 H_*&=2-hs+ e l v^2(X-e l)/(4R),\\
 C_*&=\frac{\partial H_*+(2e l v-2X)H_*-2Y A_*}{v^2}+e B_*,\\
 \partial C_*&=-e l v C_*/2-3b e^2 n'/4,\qquad
 n'=h_0-6b m^2-e(4s+8Y)/v^2-2be^4/v^2 .
 \end{aligned}                                                      \tag{41}
$$
Here
$$
 \begin{aligned}
 B_*={}&-P(m)+(d+gm)e^4/(2v^2)\\
 &+b[-13m/8+2mR/v+2m(\partial X+e l v X/2)/v
       +2 e^2(\partial Y+e l v Y/2)/v^2+3\alpha e X/v].
 \end{aligned}
$$
For the line with $H_*$ one can substitute (30) in $p^2+q^2$ to get
$H=2E^2-[(S-wy/2)/r]S+bw^2m(x-bm)/(4r)$, also checked in
[rankone_system.py](rankone_system.py). We will use
$$
 \partial s-R\partial h
      =e l v^2[(h-2Y)/4+vY/(16R)]                                  \tag{42}
$$
by the definition of $h$ and the first three motion equations. The order
of any series refers to its first exponent in $e$. Equivalently its degree
in $1/e$ is the negative of that order.

## 2. Bounded $x$

If $x$ is bounded, write $x=x_0+o(1)$, $y/\sqrt w=C+o(1)$ and
$J=C^2=1/v-1/4$. The leading action of $D$ on coefficients is
$$
 \delta=\alpha\partial_m+[b m-2(J+1/4)x_0]\partial_J .
$$
In particular the leading action on a coefficient multiplied by $w^j$
is $\delta+2j x_0$. As in §2 of [surface.md](surface.md), the coefficients
of $w^{3/2}$ in $S,a$ are
$C(2C^2+1/4)$ and $(\delta C-3x_0 C)/4$. The equation for $a'$ gives
$$
              \delta^2 C+(4b\alpha-3\delta x_0-9x_0^2)C=0.
$$
Using $2C\delta C=\delta J$, this gives
$$
 \delta x_0=\frac{64J^2\alpha b+8J\alpha b-4b^2m^2+4 b m x_0
               -(128J^2+1)x_0^2}{4J(16J+1)} .                       \tag{43}
$$
The coefficient of $w^2$ in $H$ is $-2J^2+J+3/16$. Thus the degree-zero
equation from the companion is
$$
 \delta[4J(J+1)x_0-bm(2J+7/8)-P(m)]+3b(h_0-6bm^2)/4=0 .
$$
Indeed $\mathcal B$ is bounded and its constant coefficient is the bracket
by (31). Insert (43). The equation times $-8(16J+1)$ is quadratic in
$x_0$ with regular coefficients at $J=0$, where it reads
$$
 24x_0^2-72b m x_0+7\alpha b+24\alpha c-24\alpha d m
        -12\alpha g m^2+84b^2m^2-6b h_0=0 .
$$
Take a place over $J=0$ with $m$ generic. The quadratic forces $x_0$
bounded. The operator $\delta$ has bounded coefficients there, so
$\delta x_0$ cannot have a simple pole by Puiseux differentiation.
Equation (43) then gives limiting value $2b m$ for $x_0$. The last
quadratic forces $\alpha g=3b^2$ by the coefficient of $m^2$, impossible.
[bounded.py](bounded.py) checks the polynomial expressions by exact algebra,
including an alternative resultant test ([output](bounded.txt)).

## 3. Unbounded $x$ with $X\to0$

Write $x\sim e^{-p}X_0$ with $0<p<1$. At leading order $D$ costs $p$
degrees, acting on coefficients by $2v X_0\partial_v$. Now $Y\to Y_0$
where $Y_0^2=R$, and
$$
 s\to s_0=(2-v/4)Y_0,\qquad
 H_*\to2+v^2/16-4R^2=-2+2v-3v^2/16 .
$$
This follows directly from $S$ and $H$, since $x'$ has degree at most
$2p$ and $y'$ at most $1+p$. The coefficients of $a$ at degree $3+p$
and of $\mathcal B$ at degree $p$ are respectively
$$
      2vX_0\partial_v s_0,\qquad X_0(4/v^2+2/v-3/4).
$$
For the second, $u(uH)'$ contributes $2X_0(2/v^2-3/16)$ and
$-2u^2y a$ contributes $-4X_0Y_0\partial_v s_0/v$. These coefficients
are nonzero. Both must be constant in $v$, since $a'$ has degree at most
three and $\mathcal B'$ at most zero by (31). But their ratio is a nonzero
rational function of $v$ times $\sqrt{1-v/4}$, impossible.

## 4. $X$ of order one

Subscript zero now denotes a constant coefficient in $e$, with $X_0\ne0$.
All scaled quantities in (41) are bounded, by their definitions, and
$\partial$ acts to leading order by $D_0=2v X_0\partial_v$. Put
$A_0=(A_*)_0$, $C_0=(C_*)_0$. We have
$$
 D_0 A_0=D_0 C_0=0,\qquad
 D_0 s_0=A_0=R D_0 h_{[0]},
$$
where $h_{[0]}$ is the leading coefficient of $h$, distinguished from the
constant $h_0$ of (31).

Suppose $A_0\ne0$. Use $t=s_0/A_0$ as time, so $D_0=d/dt$ and $v$ is
algebraic in $t$ over the field of coefficients algebraic in $m$. At
$t=\infty$, $X_0=v_t/(2v)=O(1/t)$. Bounded $v$ would give bounded $Y_0$
and $s_0$ by the formula
$s_0=X_0 D_0 Y_0-Y_0 D_0 X_0+(1+R)Y_0$. Thus $v$ grows, and
$Y_0^2\sim-v/4$, $s_0\sim-v Y_0/4$ give $v$ degree $2/3$ in $t$.
Now $(H_*)_0\sim-3v^2/16$, from the original formula for $H$. In
$C_0=v^{-1}D_0((H_*)_0/v)-2Y_0 A_0/v^2$ the two terms are each
asymptotic to $-1/(8t)$. This contradicts constancy.

So $A_0=0$, $s_0,h_{[0]}$ are constant in $v$ and so is $(H_*)_0$.
Write $h_c=h_{[0]}$. Using $s_0=R h_c+vY_0/2$ gives
$2Y_0=h_c+D_c/v$, with $D_c$ constant in $v$. Then $X_0/v^2$ is
nonconstant by the norm, so $C_0=-2X_0(H_*)_0/v^2$ forces
$(H_*)_0=C_0=0$. Consequently
$$
 h_c\ne0,\qquad s_0=2/h_c,\qquad D_c=8/h_c-4h_c,\qquad
 (2v X_0)^2=Q(v)=-v^3+(4-h_c^2)v^2-2h_c D_c v-D_c^2.              \tag{44}
$$

### Two algebraic primitives

The cubic has discriminant
$256(h_c^2-2)^2(3h_c^4+52h_c^2-108)/h_c^4$ and no triple root.
Indeed at the inflection point its derivative is
$(h_c^4+16h_c^2-32)/3$, nonzero at the discriminant zeros
([calculation](scale_cubic.py), [output](scale_cubic.txt)).
If $D_0 f=a_1+a_2 v$ with $f$ algebraic in $v$ and $a_i$ constant in
$v$, then the following alternatives apply.

* For squarefree $Q$, both coefficients vanish. The trace and odd-part
  argument after (28) in [constant_energy.md](constant_energy.md)
  gives $Q L'+Q' L/2=a_1+a_2 v$ with rational $L$. There are no finite
  poles, and a nonzero polynomial $L$ gives degree at least two.
* At a double root $v_0$ one needs $a_1+a_2 v_0=0$, since otherwise the
  differential has a nonzero simple-pole residue, which remains nonzero
  on a finite cover.

In particular a nonzero constant has no algebraic primitive in either case.
Write $A_j,s_j,h_{[j]}$ for the coefficients of $A_*,s,h$ at exponent $j$,
including rational exponents if present. Successively for $0<j<1$,
(41),(42) give
$$
 D_0 A_j=0,\qquad D_0 s_j=A_j=R D_0 h_{[j]}.
$$
Indeed all lower coefficients of $s,h$ are constant in $v$ and those of
$A_*$ vanish, so corrections to $2vX_0\partial_v$ do not enter.
Thus $A_j=0$ and $s_j,h_{[j]}$ are constant in $v$. At exponent one
$A_1$ is constant in $v$, as are all $A_j$ with $1<j<2$ by the same
equation. At exponents one for $s$ and two for $A_*$ we obtain
$$
 \begin{aligned}
 D_0 s_1&=A_1-\alpha\partial_m s_0+
                (3l/2)[(h_c-s_0)v+D_c],\\
 D_0 A_2&=-\alpha\partial_m A_1-(3l/2)v A_1
                            -(b\alpha/2)(h_c v+D_c).
 \end{aligned}                                                       \tag{45}
$$
In the second equation the motion of $e$ contributes $-l v A_1/2$
on the left before rearrangement.

For squarefree $Q$ the first primitive implies $h_c=s_0$, so $h_c^2=2$,
already a repeated-root case. Thus (44) has a double root $v_0$ and
$h_c,D_c,s_0,v_0$ are now constants even in $m$ by the discriminant.
The first residue gives $A_1=(3l/2)[(s_0-h_c)v_0-D_c]$.
If $v_0\ne0$ the coefficient of $m^2$ in the second residue forces $A_1=0$.
Then $h_c v_0+D_c=0$ also, giving $s_0 v_0=0$, impossible.

The remaining case $v_0=0$ has $h_c^2=2$, $Y_0=h_c/2$,
$D_c=A_1=0$. Here $D_0 s_1=0$ by (45). But (42) now requires
$$
                D_0 h_{[1]}=-l v^3Y_0/(16R^2).
$$
In the variable $t=X_0$ we have $v=2-4t^2$, $R=1/2+t^2$ and
$D_0 t=-v/4$. Hence
$$
       \partial_t h_{[1]}=4lY_0\left[\partial_t(t/R)-1/R+1\right].
$$
The nonzero residues at the two simple zeros of $R$ contradict algebraicity.

This finishes every branch on which $X$ is bounded. The remaining large
$X$ branch is treated in [angle.md](angle.md).
