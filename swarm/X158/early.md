# Signed section with the first degree active

**Proposition I, additional CLAIM.** Under
[X152 R's hypotheses](../X152/theorem.md) with the first
oscillator nonzero, the differential field of a real Taylor
germ cannot have transcendence degree three. This uses X152's
accepted [S](../X152/transcendental.md), [T](../X152/vertical.md)
and [U](../X152/signed.md). All the later harmonics may be
present. This is a separate route from X160's scale matching.
It starts with the same U and includes its critical alternative.

This transfer is additional to [the cubic proof](theorem.md) and
the [quadratic extension](quadratic.md). Work on the regular
polar branch of the real disk through P5. Use [X152 U](../X152/signed.md)
and the notation of [the projection argument](projection.md),
now with the first pair active. In the following $a,b,s$ without
a subscript are the normalized polar coordinates, $s=s_*$ in W+.
The symbols $a_1,b_1,c_2,d_2$ denote the first two oscillator pairs.
In the notation of X152, our $X$ is their $x$ and $T$ their $Y$.
We have $p=D\log k+X$, $G=p^2+T^2$,
$\alpha=DG/(2G)$, $\beta=(pDT-TDp)/G$,
$a=r\alpha$, $b=-jr\beta$, $s=-jr^2 D\beta$.
Throughout take the reduced Zariski closure of the image of the
original regular open set in the stated coordinates. The dimension
is three under the contradictory hypothesis since $k,X,\xi$
are independent. The oscillator clock is a fixed power of
$u=\exp(i l/g)$, with $l$ arclength.

## Two scalar coordinates suffice on the section

Keep $X$ unscaled and finite. Take $j^2=I^2=-1$ independently,
choosing the clock $\xi$ so that $D\log\xi=In$. Write
$$
 a_1=a_++a_-,\quad b_1=-I(a_+-a_-),\quad
 a_\epsilon=A_\epsilon\xi^\epsilon,\qquad
 c_2=I(d_+-d_-),\quad d_\epsilon=D_\epsilon\xi^{2\epsilon}.
$$
Here $d_2=d_++d_-$, $A_+A_-\ne0$ by reality. The quadratic
may be absent. In place of the two projections used in X159,
retain $X,h=1/\xi$ and the following variables in the image,
$$
 C=rY a_1,\quad D_*=rY b_1,\quad
 C_2=r^3Y c_2,\quad J_2=r^3Y d_2,\quad
 F=j(X C/n-D_*),\quad U=C_2+X J_2/n .
$$
As before $r=1/p$, $Y=k^2/G$, $\ell=1/k^2$,
$t=jrT,\ \lambda=a-bt,\ \delta=rD$ and
$r^2=\ell Y(1-t^2)$. On $r=\ell=h=0$ the unscaled $X$
is constant along the field. Write $\Lambda=X/n+I$.
Here $D_*=-IC,\ C_2=I J_2$, so $F=j\Lambda C$ and
$U=\Lambda J_2$. We consider $\Lambda\ne0$. Thus neither pair
adds a direction besides $F,U$. Their exact equations on the
section are
$$
 \delta F=(2-2a-\lambda)F,\qquad
 \delta U=(2-2a-3\lambda)U,\qquad Y U=0 .                  \tag{1}
$$
Indeed $YJ_2$ is $r$ times a quadratic form in $C,D_*$ since
$rY \xi^{\pm1}$ are fixed linear combinations of the latter.
These identities use the common clock and allow arbitrary phases.

The original five-dimensional field on $Y,t,a,b,s$ is unchanged.
Use the field and rows $\mathcal R,\mathcal N$ of [X153 S](../X153/boundary.md)
at $x=W=0$. Put $T_0=t,\ T_i=(\delta+i\lambda)T_{i-1}$, so
$T_i=jr^{i+1}D^i T$. The necessary rows are
$$
\begin{aligned}
 0&=\mathcal R+2U+\Omega F,\\
 S&=\mathcal N+\tfrac4{15}(\lambda-2)U+\tfrac2{15}\Theta F,\\
 \Omega&=t^2 bY/4-ta^2-taY/4+tb^2-2ab+2b-s,\\
 \Theta&=(4-2\lambda)T_1-4T_2+T_3,\\
 0&=(\delta+2a+5\lambda)S,\qquad Y^2 S=0 .
\end{aligned}                                                   \tag{2}
$$
For the last two equations, before restriction $S=\ell Y r^5 f(\xi)$
for a Laurent sum with indices $\pm1,\pm3$ from the cubic pair.
Argue as in W+ with the derivative. For the algebraic identity,
$(rY)^3 f$ is a cubic form in $C,D_*$ by the same clock, so
$Y^2 S$ is $\ell r^2$ times this cubic and vanishes.

Here are the checks of regularity and factors. In the forced
disk choose the phase gauge $c_{03}=0$ as in
[X152's disk](../X152/axis.md), leaving the transported phases free.
[first.py](first.py) uses [the polar field](../X152/rates.py)
before setting either earlier pair to zero. In the first-degree
change to each monomial expand the powers of $G^{-1}=\ell Y$,
$k^2=1/\ell$, $a_1=C/(rY)$, $b_1=D_* /(rY)$ and the normalized
rates. Use enough pairs $r^2=\ell Y(1-t^2)$ to make all exponents
nonnegative. The [test](first.txt) finds that the two changes
to $\delta a,\delta s$ vanish, and of 188 terms in the scaled
quartic change, 16 remain. Their sum factors as $\Omega F$.
The polar field corrections in fact have a factor $\ell$ in
every term. They are linear and involve no $X$.

For the scaled $N$ use the signed-weight argument of W+ for the
original contribution. The changed field is regular and its
correction vanishes on the invariant section. For the direct
change, [first_n.py](first_n.py) uses the lower-row subtractions
with all forced terms, checks the weights and gives the
[eight terms](first_n.txt) at equality. Their sum before scaling
is
$$
 \tfrac2{15}(a_1 X/n-b_1)k^2
 ((-4p^2+2Dp)DT+4pD^2T-D^3T).
$$
This gives exactly the $\Theta$ term of (2). All other contributions
are the degree-two changes already accounted for in W+.

## From U to four fixed point types

Choose the growing sign as in U. At its divisor over generic
$k,X$ put $K=k^2$, $s_0=X-jn/K$ in the residue field. Thus
$s_0$ is a parameter independent of $K$. It is unrelated to
the polar variable $s$. Write $p\sim\rho V$,
$G\sim\rho^\gamma g_0$ in U, using $V$ for U's speed.
The residue field derivation is $E=2K\partial_K$ at fixed
$s_0$, and the coordinates specialize to
$$
\begin{gathered}
 r=h=0,\quad \ell=1/K,\quad X=s_0+jn/K,\quad t=1,\quad
 a=\tfrac12 E\log g_0,\quad \lambda=E\log V,\quad
 b=a-\lambda,\quad s=Eb+\lambda b,\\
 Y=\begin{cases}0&\gamma>0,\\ K/g_0&\gamma=0,\end{cases}
 \qquad C=K a_* /(V g_0),\qquad J_2=C_2=0 .
\end{gathered}
$$
Here $a_*=\lim a_1/\rho^{1+\gamma}$. The last zeros use
U's **strict** bound on the degree-two term. All these coordinates
have finite limits at $K=\infty$ on this residue curve. In
the order $(Y,t,a,b,s,U,F)$, keeping $X=s_0$ generic, they are

* If $a_*\ne0$, then $V=B/K$ and
  $g_0\sim j(s_0/n+I)a_* K^2/(48B)$, giving
  $E_*=(0,1,2,4,-8,0,48)$.
* If $a_*=0,\gamma>0$, then $V=B/K$ and $g_0$ is a nonzero
  constant for $E$, giving $P=(0,1,0,2,-4,0,0)$.
* If $a_*=0,\gamma=0$, then $g_0=C_0-K/4$ and
  $V=B(K-4C_0)^{m/2}/K$ for $m=0,1,2$, giving
  $B_\nu=(-4,1,1,\nu,\nu(1-\nu),0,0)$ for $\nu=3-m$.

In particular one need not follow U's critical family past its
first face. The fixed point $E_*$ already has no positive
direction in the joint field and necessary rows.

## The fast restriction extends to degree one

Suppose such a component reaches the point from
[the last comparison](projection.md#short-fast-point-comparison)
with $X$ finite, or reaches it after passing to a chart where
$\ell C,\ell D_*,\ell C_2,\ell J_2$ vanish there. Assume the
original five coordinates have the indicated fast values,
$r=\ell=x=0$, $a=1$, $Y=-4$, $t=b=s=0$.
Then
$$
                    X=0\quad\text{or}\quad X^2=-n^2/2.       \tag{3}
$$

Indeed make the same projection and grading, retaining $x=rX$
and the four **products** $\ell C,\ell D_*,\ell C_2,\ell J_2$
with the original seven variables. The product variables diagonalize
in the two signs and have weights $3,3,5,5$. For example
$\delta\log(\ell rY \xi^\epsilon)=-2a-\lambda+\epsilon Inr$.
The angular field changes are regular in these products, as checked
above. The extended linearization is block triangular and has
semisimple weight one. Recover both signs $\xi^\epsilon$ by
dividing weight-three variables by $\ell rY$ and constants.
Their first coefficients are units independent of the formal log
variable $w$.

The [direct weight check](first_fast.py) uses
$k,p,D^i p,D^i T$ of weights $1,1,1+i,i$ respectively, and
$X$ and the oscillators of weight zero. These are valid because
$T$ has an expansion of order at least zero starting with
$t_1=[z](zT)$, constant in $w$, and $D=-V\Delta/z$.
The changes to $Q,C,M,N$ have weights at most $1,1,2,5$.
Every weight-five term of $N$ contains $D^i T$ with $i\ge1$,
so actually loses at least one order. Thus the order-one
and order-two equations of [X153 F](../X153/fast.md#jet-comparison)
are unchanged. In particular $[z^2](zT)=0$. This gives a second
order of loss in all these weight-five terms. At order three in
$z^7 N$ the direct change is independent of $w$ since the
weight-four terms use only leading values. At that order
Riccati is unchanged, $C$ unchanged and $Q$ gains just the
constant $2a_{1,0}/3$. The diagonal on the third $V$ coefficient
is nonzero, hence only its constant part can change. This does
not affect the linear log coefficient in $N$. Thus the same
$P=n^2+2A^2$ and $AP=0$ hold for $A=[z](zX)$ on the graded
branch. The division by $z$ in the last paragraph of the
projection argument proves (3) for the given limiting $X$.

## Proof organization and replay

[The positive series](first_curves.md) exclude all the listed
points apart from angular departures at $Y=0$. Those have an
elementary integral indexed by $\kappa^2$. For finite $t$,
[a reciprocal oscillator coordinate](first_reciprocal.md)
handles every case with $\kappa^2\ne4$ and the stationary
angle. For $\kappa^2=4$, [a second chart](first_horizon.md)
at $1/t=0$ reaches the same forbidden fast point. These
arguments use no further hypotheses on the real constants.
In particular, they leave no dimension-three alternative with
a first oscillator under S, T, U. All the new assertions in
these files have evidence level CLAIM, internally checked.

Reproduce the rational computations from the repository root
with X153's existing series convolution and X152's disk polynomials.

~~~sh
export SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for f in first first_n first_fast first_cert first_graph first_chart first_d first_infinity
do
    swarm/sw run X158 swarm/X158/$f.py || exit 3
done
~~~
