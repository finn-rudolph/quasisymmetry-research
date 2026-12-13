# The two-phase product calculation with the first oscillator

**Theorem O. CLAIM with internal exact checks.** In the setting of
[Theorem N](ordinaryfirst.md) suppose the oscillator at degree one
is nonzero. Then the following two conditions cannot hold together.

* $f=K(1+x^2/n^2)+1/K$ is regular at every ordinary place.
* At the places over infinity $L=n p_1/t_0$ is common.

In particular, no hypothesis about the second or either third pair
is needed. This proof only uses orders through six. All notation
except as specified below agrees with [Theorem K](sinusoid.md).

## Leading data

Suppose both conditions hold. By N the curvature has no ordinary
pole. By [H](vanish.md) and [I](poles.md) only divergent full-speed
poles are possible over infinity. Set $g=\alpha=t_0^2$ here, distinct
from the length parameter. It is common by the leading profile
equation $\Delta=-1/2-3g-JB$. By (1) in [J](global.md) the
coefficient $A/t_0$ in that notation is common, and nonzero since
the first oscillator is real and present. Hence $t_0\kappa$ is common
from the first cosine, and so are $\kappa^2,\kappa p_1$.

Use the product argument of K with $A$ now denoting $Kx/n$.
Its regularity follows from [Lemma M](firstplaces.md) at curvature
zeros and the hypothesis on $f$ at finite nonzero curvature. Thus
after rotating $\xi$, for $e>0$,
$$
 F=f/2=a_0+e(\xi+\xi^{-1}),\qquad
 V=K-F+JA=\lambda(D_1\xi^2+2es\xi+B_1),
$$
where $a_0=s(D_1+B_1)$, $D_1,B_1>0$, $D_1B_1=e^2$,
$s>1$, $(s^2-1)(D_1-B_1)^2=1$, $|\lambda|=1$ and
$$
    L=1+\lambda s,\quad g=n^2 B_1/(2\lambda),\quad e=-2t_0\kappa/n.
$$
One must allow $\lambda$ to be complex since the last reality
argument of K used vanishing of the first oscillator.

## Nonreal $g$

Put $t=\overline g$, $S=g\lambda s>0$, $R=S/(gt)$,
$z=n^2e\xi/(2g)$, $w_*=\overline z=n^2e/(2t\xi)$, $H=zw_*$.
Thus $\delta z=Jz,\ \delta w_*=-Jw_*$ and
$n^4=4(S^2-gt)(H-1)^2$. Define
$$
\begin{aligned}
 U=n^2 K&=g z^2+2(g+S)z+2S(H+1)+g+t+
                      2(t+S)w_*+t w_*^2,\\
 X=n^2 A&=-J(g z^2+2S z+t-t w_*^2-2S w_*-g),\\
 P=X+\delta U/2&=J((g-S)z-(t-S)w_*+g-t),\\
 Z&=(-(g+t)-S(z+w_*))U-XP.
\end{aligned}
$$
These formulas follow by expanding $V$ and its conjugate, then using
Riccati. Explicitly $x=n X/U$, $p=n P/U$, $Y=Z/(nU)$, with
$$
 X^2+n^4=U(2n^2 F-U),\quad
 U\delta X-X\delta U=X^2+U^2-n^4+2Z .
$$

Write $D=D_0+3g$ here, real by $\Delta$. Equation (1) at $g$ and
its conjugate at $t$, with $L=1+Rt$, give
$$
\begin{aligned}
 36W&=-17(g+t)-55+12S+45D+6R,\\
 18\mathrm{pp}&=-17gt+2-6S-9D+36W+6R(g+t).
\end{aligned}
$$
Indeed the first follows by taking the difference divided by $g-t$,
and the second by substitution. Also
$2b_{02}=D-3(g+t)/2-\mathrm{pp}$, $JB=-3(g-t)/2$,
$C_0-Jc_{21}=(58g^2+8g+1)/6$. For the first and second pairs
$(a,b)$ and $(c,d)$ put
$$
 A_1(g)=-2(-g^2+(2S-2D)g+S),\qquad
 A_2(g)=-g((2g-1)D-g)/2 .
$$
Their sines are $n b=A_1(g)z+A_1(t)w_*$ and
$n d=A_2(g)z^2+A_2(t)w_*^2$, with $a=\delta b,c=\delta d/2$
by (1) and reality.

[angular.py](angular.py) uses just the reduced $Q,C$ of
[transfer.py](transfer.py) in this calculation. It checks the two
identities above, uses $H=zw_*$ directly before collecting powers,
and forms derivatives of a numerator over $U^k$ by
$P\mapsto U\delta P-k P\delta U$. Powers of $n$ are grouped modulo
four. Only powers of $U,n$ are cleared. The resulting $Q,C$ have
harmonics $-2$ through $2$, $-5$ through $5$, respectively,
after removing common $U$ factors. The coefficients are in the basis
$z^i$ for $i\ge0$ and $w_*^{-i}$ for $i<0$. Each must vanish,
since $H\ne0$.

For each positive index and its negative take the mean and the
difference divided by $g-t$. Express these in $g+t,gt$ and check
by composition. Eliminate $c_{12},n I_4$ by the means at five
and four with pivots $4,-1$. The remaining fourteen equations in
$g+t,gt,D,R,H$ give rational basis $[1]$ in [angular.txt](angular.txt).
In particular this excludes **all** nonreal $g$ with a first pair,
since [M](firstplaces.md) permits failures of regularity of $f$
only when $B=0$, and (1) fixes $L$ for nonreal $g$.

## Real $g$

Then $\lambda=\pm1$ and $B=c_{21}=0$. Use the quadratic
parametrization at the end of K, including $v,m,\mu,t,\zeta,L_0$
there, with $t$ now a sinusoid. The calculation in K up to the
pullback needs no change. In particular
$$
 v<0\ \text{or}\ v>1,\qquad m\ne0,\quad 4m+1>0,\quad
 L=2(1-v),\qquad \mu=n^2/(16g).
$$
Allow $D_0$ to be free, computing $\mathrm{pp},n B_2$ from (1).
In addition to K's formulas for $c,d$, write
$$
 T=(2g+1)L-2D_0-9g-1,\qquad
 n b=-8gT(t-1/2),\qquad n a=8gT\zeta .
$$
Indeed $b$ has coefficient $-neT$ in $\xi$ and
$t-1/2=2\mu e(\xi+\xi^{-1})$. We now pull back the reduced rows
$Q,C,M$ in [pull.py](pull.py) with its first-oscillator option.
This avoids unnecessary derivatives in the third row, and all
reductions hold identically on solutions. The resulting numerators
are polynomials of degrees $2,5,8$ in $t$, with coefficients
polynomial in $v,m,W,g,D_0,c_{12},n I_4$. No additional oscillator
appears in these rows. All coefficients vanish.

### Reduction to four columns

[real.py](real.py) uses only rational arithmetic throughout. The
names Q2, C32, Q3 in this script stand for the pulled-back reduced
rows $Q,C,M$. For clarity, here are the elimination and guards.

* Cross multiply by the pivots $16g,-16g$ of $c_{12},n I_4$
  in the coefficients of $t^5,t^4$ of $C$, respectively.
  Homogenize each row in $g,D_0,W$ by dividing by $g$ to their
  maximum joint total degree. In the new variables
  $u=1/g,\ w_0=W/g,\ d=u-2D_0/g$ the results are polynomials.
  They are denoted by lower-case g, upper-case W,D in the script.
* Write each polynomial uniquely as a sum over $L_0^i t^h$,
  $h=0,1$, with $L_0=t(t-v)-vm$, by repeated Euclidean division.
  Every coefficient vanishes. Remove powers only of
  $m,v,v-1,4m+1,u$ at this stage.
* The $Q$ coefficient $(i,h)=(0,0)$ eliminates $d$ with pivot
  $-2048m(v-1)/3$. Its $(0,1)$ coefficient after that elimination
  gives a quadratic $P$ in $w_0$ with leading coefficient
  $524288Z/9$, where $Z=4vm+v-m$.
* When $Z=0$, $m=v/(1-4v)$ and $4v-1\ne0$. The specialized $P$
  forces $w_0=-2v^2$. After these two substitutions and removal
  of the indicated units, the remaining equations in $v,u$ give
  rational basis $[1]$. This case has been checked before using
  $Z$ as a unit.
* Otherwise reduce first by $P$, then by the $Q$ coefficient
  $(1,0)$ so obtained, a quadratic in $u$ with leading coefficient
  $137438953472(v-1)(24v-7)Z/729$. The new factor $24v-7$ is a
  unit since $v<0$ or $v>1$. Reduce again by $P$. Each reduction
  works by multiplying by the leading coefficient to cancel the
  top power and dividing out unit factors. The only nonzero
  equations left come from the $M$ coefficients $(3,1),(3,0),(4,0)$.
  Multiply each by $1,w_0,u,w_0u$ in that order and again reduce by
  the quadratic in $u$ and then $P$. This gives twelve rows in the
  four columns $1,w_0,u,w_0u$. The script checks these supports.

Thus the four-row determinants vanish. Number the rows from zero.
After cancelling the allowed units and normalizing the leading
numerical coefficient, use these determinants, with their degrees
in $v,m$.

| number | rows | degrees |
|---|---|---|
| 0 | 0,4,8,1 | 19,13 |
| 1 | 0,4,8,5 | 19,12 |
| 2 | 0,1,2,3 | 28,20 |
| 3 | 4,5,6,7 | 28,16 |
| 4 | 8,9,10,11 | 33,21 |
| 5 | 0,1,4,5 | 20,12 |

The resultants in $v$ for pairs $(0,1),(0,5),(2,3),(3,4)$
have degrees $461,474,987,1096$ in $m$. The primitive gcd is
$$
                     m^{59}(4m+1)^{61}
$$
by [real.txt](real.txt). To compute each resultant, clear
numerical denominators and interpolate on consecutive integer
values of $m$ retaining both $v$ degrees. The degree bound for
bidegrees $(a,b),(c,d)$ is $ad+bc$ from the Sylvester matrix.
The code uses that many plus one evaluations by FLINT's integer
univariate resultant, forward differences, and an extra check
beyond the interpolation interval. Only a necessary condition
is used, so a degree drop at a putative solution is harmless.
Neither factor can vanish. This proves O.

## Reproduction

From the root run separately

~~~sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/angular.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/real.py
~~~
