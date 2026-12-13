# Logarithmic poles through the first forced level-six equations

**Theorem I. CLAIM, internally checked.** Keep the [disk assumptions](axis.md)
of Theorem A, both real phases of every oscillator and all shear coefficients
zero. At a place of the kind in [Theorem C](spin.md) write
$k\sim\rho$, $\rho=\rho_0 u^{m/2}$, $m>0$, $D\rho=JnR\rho$,
$J=\lim\sigma=\pm i$, $P=Dk/k$, $T=\tau-I_2$. Allow arbitrary Puiseux
series in $u^{-1}$, $u=\exp(i l/g)$. Put $\Delta=b_{02}-b_{20}$,
$B=b_{11}$, $C=c_{30}-c_{12}$, with $c_{03}=0$.
Through level six the possibilities reduce to this list. Here $a=t^2$
when $T\sim tk$.

| $R$ | Spin | $\Delta$ | $C$ | Some necessary oscillator conditions by (degree,index) |
|---|---|---|---|---|
| $1/2$ | bounded | $0$ | $1/12$ | only $(3,1),(4,2)$ can occur, $(4,2)$ required |
| $2/3$ | $a=-1$ | $3/2$ | $7/2$ | none through degree three |
| $1$ | $T=O(1/k^2)$ | $-1/2$ | $1/6$ | only $(2,2),(3,1),(4,2)$ can occur |
| $1$ | $a\ne0$ | $-1/2-3a-JB$ | $Jc_{21}+(58a^2+8a+1)/6$ | see below |

$B=c_{21}=0$ in the first three cases. These are **necessary** conditions
at one complex place. All calculations except the bounded-spin degree-four
tests and removal of bounded $R=3/4$ only use level five. The local list
also applies over $u=0$ by conjugation on a real algebraic orbit, using
the conjugate $J$ and negating $m$. No initial amplitude or reality of $t$
is assumed. The proof refines [Lemma B1](fourier.md) and
[Theorem C](spin.md). The fractional exponent and integer jet methods
are related to [X151's particular-branch calculation](../X151/spin.md).

## 1. First noninteger power for divergent spin

Use $H=1/k$, $Z=k(\sigma-J)$, $T_j=H D^j T$, so $T_0=HT$ and
$Z_0=2Jt/(n(2-R))$ is the limit of $Z$, allowing $t=0$ for the
slow-spin case of Theorem C. The exponents here are powers of
$\rho^{-1}$. With $R>0$ use the leading cosine coefficients of the
scaled pairs $H^2(a_1,b_1),H^3(c,d),H^4(a_3,b_3),H^4(c_3,d_3)$.
Their respective growth terms have exponents
$$
           2-1/R,\quad 3-2/R,\quad 4-1/R,\quad 4-3/R .
$$
The opposite terms have plus signs in place of minus signs. Only
nonnegative exponents are allowed by Theorem C. The growing part has
sine equal to $-J$ times cosine. The negative $R=-1$ test below uses
only the two lowest identities at fractions below one, where no pairs
enter, then both polarities with the correct sign at integer orders.

Take $E=\rho^{-\delta}$, $\delta>0$ rational. In the linear term put
$$
 k=\rho(1+UE),\quad T=\rho(t+VE),\quad Z=Z_0+JW E/n,\quad
 P=JnR(1-\delta U E),\quad
 T_j=(JnR)^j[t+((1-\delta)^j V-Ut) E].
$$
These substitutions also give the linear response about an integral
expansion at its first fractional exponent. In addition to any matching
limits of the first two pairs include $JnXE$ and $Jn^2YE$ respectively
at their listed exponents. For a matched pair of scaling power $b$ its
limit is multiplied by $1-bUE$ to this order. In particular the second
cosine limit at $R=2/3$ is $Jn^2t(t^2+1)/3$.

Use Riccati and the leading equations in the last section of
[Theorem C](spin.md). The speed equation there is $DP=f_0$ at leading
order, and $DP$ contributes $-n^2R^2\delta^2 U E$. The other four
equations used are the reduced $C_{32}$ and the coefficients after its
differential subtraction in $Q_3,C_{43},C_{42}$. In the last two
restore the direct terms $H^4(-a_3+3c_3,b_3-9d_3)/5$.
For $R>0$ the constant equations give
$$
 b_{20}=b_{02}+JB+R-1/2+(4R-1)t^2 .
$$
Then $Q_3$ has pivot $12n^2$ for $c_{30}$. When $t^2$ is real, reality
of the two solved constants implies $B=c_{21}=0$. The
[exact expansions](refine.txt) give the solved shifts in each case.
For $R=-1$, only the first relation for $b_{20}$ is used and follows
directly from $Q_2$.

Here and below a differential substitution to leading order suffices
for the coefficient at the **first** fractional power. To see this,
work at arbitrary finite precision in $H$. The speed solve modulo $H$
has constant pivot. Improve it one order at a time by computing the
error with the current solve and its derivatives, then subtracting the
error divided by the pivot. Higher speed derivatives are multiplied by
$H$. This is valid on any Puiseux solution because $D$ preserves all
power bounds. It gives the solve, to finite precision, as a polynomial
in the scaled variables and their remaining jets with integral powers
of $H$. The ensuing differential subtractions are polynomial identities
with the order-zero cancellation verified in Theorem C, so division by
$H$ after isolating the direct terms preserves this property. Hence
terms with an explicit positive power of $H$ involve only **earlier**
coefficients to compute the first fractional power. They contribute
zero if no earlier fractional data enter. When using only Riccati,
$Q_2,C_{32},Q_3$, the entire third pair is absent.

The determinant in $U,V,W$ of Riccati, $Q_2,C_{32}$ has the following
rational roots up to and including $3/2$, omitting nonpositive values.

| $R$ | $t^2$ | Positive rational roots through $3/2$ |
|---|---|---|
| $2/3$ | $-1,-1/6$ | none |
| $3/4$ | $-11/8,0$ | none |
| $7/16$ | $1/32$ | $9/7$ |
| $-1$ | $13/2$ | none |

At $9/7$ the determinant with $Q_3$ replacing $C_{32}$ is nonzero.
The factorizations and the following four-column determinants are
computed in [refine.py](refine.py). For a nonzero $t$ every potential
extra first or second input below one gives a nonzero determinant as
well. The rows in order are $Q_2,C_{32},Q_3$, Riccati, except at
$t^2=-1/6$ where the last row is $C_{43}$.

| $R$ | $t^2$ | extra column | determinant |
|---|---|---|---|
| $2/3$ | $-1$ | $X$ | $-154n^6/9$ |
| $2/3$ | $-1/6$ | $X$ | $-5840Jtn^9/177147$ |
| $3/4$ | $-11/8$ | $X$ | $-49581n^6/2048$ |
| $3/4$ | $-11/8$ | $Y$ | $46035tn^6/1024$ |

The third-degree pairs have no new exponent in the interval $(0,3/2]$
in these positive cases. Thus all input below or at $3/2$ is integral
here. At $R=-1$ we only need the absence of fractional exponents below
one. For $R=2/3,t^2=-1$, the first two pairs are now absent. The first
determinant then has no positive noninteger rational root below $3$.
So no such fraction below $3$ occurs in the axial data. The degree-three
index-three pair is already excluded by growth. At exponent $5/2$ the
other third-degree pair is alone in the reduced $C_{43}$, its cosine
has coefficient $-1/5$, so it too is absent.

## 2. The slow-spin case

For $R=3/4,t=0$ the possible divergent spin is $T\sim v\rho^{2/3}$,
$v\ne0$. At $\delta=1/3$ the lower equations give $U=0$, $W=2v$,
$Y=v/4$. Before that exponent there is no input, and between it and
$2/3$ there is no new exponent by the same determinant, since the first
product of two corrections has exponent $2/3$. Write $E=\rho^{-1/3}$
and take
$$
 k=\rho(1+UE^2),\quad T=\rho(vE+VE^2),\quad
 Z=J(2vE+WE^2)/n,\quad H^2 a_1=JnXE^2 .
$$
The scaled second cosine is $Jn^2vE/4$ through this order. The matched
third cosine has limit $Jn^3/72$ and factor $1-4UE^2$.
In succession the $E^2$ coefficients of $Q_2,Q_3,C_{43}$ give
$$
   -5n^2(U+X-2v^2)/4=0,\qquad -35n^2X/16=0,\qquad
                      -Jn^3v^2/10=0 .
$$
This excludes the slow-spin case, including all first-pair amplitudes.

## 3. First integer orders for divergent spin

Use $H=1/k$ as local expansion parameter, allowing fractional powers.
Then $D=-PH\partial_H$. Put
$$
 P=Jn(R+\textstyle\sum_{j\ge1}p_j H^j),\qquad
 HT=t+\textstyle\sum_{j\ge1}t_jH^j,\qquad
 \sigma=J(1+\textstyle\sum_{j\ge1}s_jH^j).
$$
Here we retain only integer powers. A first fractional exponent of the
normalized data stays the same under inversion of the parameter, since
$H=\rho^{-1}(1+o(1))$ and lower integral terms compose integrally up
to that exponent. When $R>0$ products involving two fractional terms
are above order three by Section 1. A single fractional term multiplying
integral terms contributes no integer coefficient. The analogous
cutoff at $R=-1$ is two. For the raw degree-$m$ equations use
$H^{2m-2}$ times the row, with scaled oscillator weights $2,3,4,4$,
and $H D^jT$ for each torsion jet. The [checker](slowjet.py) verifies
that all powers are nonnegative term by term. Thus these precision
arguments apply to the actual rows, including the differential
equations determining the jets of $P,T,\sigma$.

Solve successively for $s_j$ by Riccati with pivot $n(jR-2)$, retaining
the constraint and the variable at a zero pivot. A mode of growth
$k^m$ has scaled amplitude $v=H^m a$ with
$Dv=m(JnR-P)v$, which determines all coefficients from its leading
one. Include the decaying mode by negating $m$ and reversing the
polarization. At $R=-1$ the growing mode has sine $+J$ times cosine.
All possible amplitudes at the orders in scope are included.
Use the fixed leading second pair for $R=2/3,t^2=-1/6$ and the
third pair of index three with scaled limit $5Jn^3/96$ for
$R=3/4,t^2=-11/8$.

The [pivot transcript](slowjet.txt) lists each elimination by variable,
order, row and pivot. All pivots are products of powers of $n,t,J$ and
nonzero numbers. In particular at $-1$ we let $c_{30}-c_{12}-Jc_{21}$
be an independent complex variable. The final entries are as follows.

| $R$ | $t^2$ | order | remaining coefficient in $H^6 C_{42}$ |
|---|---|---|---|
| $3/4$ | $-11/8$ | 3 | $93tn^2/320$ |
| $2/3$ | $-1/6$ | 3 | $31tn^2/162$ |
| $7/16$ | $1/32$ | 3 | $10395tn^2/16384$ |
| $-1$ | $13/2$ | 2 | $552n^3$ |

All four are impossible.

## 4. Bounded spin, level six

Change parameter to $h=k^{-2}$, $D=-2Ph\partial_h$.
Use [X87's scaling](../X87/bounded.md) of the shape in [the disk
recursion](meridian.py), namely $(k^{2m-3}A_m,k^{2m-1}B_m,k^{2m-2}C_m)$
at degree $m$. [series.py](series.py) implements the scaled equations,
whose terminal outputs are $h^m$ times the original degree-$m$ rows.
Here and in [bounded.py](bounded.py) the variable named H means $h$
and the one named h means $1/n$.

By Lemma B1 the first pair is absent, $P=JnR+O(h)$,
$\sigma=J+O(h)$, $T=n t_0+O(h)$, and $t_0=0$ at $R=1$.
The only possible second pair is at $R=1$. Its leading cosine obeys
$hc\to Jn F$, $F=b_{02}+p_\psi(0)/2$ (thus $F$ here is $n^2$
times the coefficient in Lemma B1). The scaled index-three pair
$h^2 c_3$ can occur only at $R=3/4$, with limit $Jn^3/72$. The
index-one pair has $h^2a_3$ of exponent $2-1/(2R)$, at least one.
At $1/2$ keep this input as $ha_3\to Jn^3 F$ with arbitrary $F$.

Here is a precision check for raw integer coefficients through $h^3$.
With no oscillators and free bounded $P,T,\sigma$ and jets subject
only to Riccati, **all ten** scaled rows vanish identically modulo $h$.
This is checked in the function `precision` of bounded.py.
Each pair of degrees two and three, scaled by $h,h^2$ respectively,
enters the scaled sources first with factor $h^2$. Indeed the radial
source at degree $i\ge j+2$ has factor $h^{i-1}$ for an unscaled
degree-$j$ input. All further operations on scaled data preserve
nonnegative orders. The scaled pairs have only integral powers through
order one by Lemma B1 and the listed exponents. Thus unscaled opposite
modes make no contribution in the calculation. Any product of two
fractional parts of the axial data has exponent greater than two
before the extra factor $h$ is counted. A single fractional term
times integral powers cannot affect an integer coefficient. This
justifies using the integer jets of $P,T$ through order two,
$\sigma$ through order three by Riccati, and the retained modes.

A degree-four pair contributes only the direct derivative
$\partial_\theta\beta_4^{\rm osc}/6$ to the terminal polynomial
before removal of the linear coefficient by the final shape solve.
Its exponents after scaling are $5\pm j/(2R)$. At $R=3/4$ neither
index contributes at $h^3$ since the earliest is $7/3$ and all
relative corrections start at $h$. At $R=1/2$ index four must be
absent since it would enter at $h^1$ in $C_{54}$ with nonzero factor
$-2J/3$ on its cosine, while all other inputs give zero at that order.
The final solve does not change this coefficient. At $R=1/2,1$
respectively include the index two, four cosine of degree four in
the form $h^2 c_4\to Jn^3 U$.

The Riccati pivots are $2n(jR-1)$ on the $j$th coefficient of
$\sigma/J$. The $R=1/2$ resonance at $j=2$ fixes $[h]T$ and leaves
the tilt coefficient free. At $R=1$ keep the first tilt coefficient.
At $h^2$ use $Q_3+6n C_{32}$ in the scaled rows to solve for
$c_{30}$. Its value is $c_{12}+Jc_{21}$ plus $1/12,1/16,1/6$ at
$R=1/2,3/4,1$, respectively. Thus $c_{21}=0$ by reality.
After the remaining [pivots](bounded.txt), the $h^3$ identities are

* At $R=3/4$ the combination $2C_{52}-3J C_{53}$ of scaled
  coefficients is $5n^3/96$, impossible.
* At $R=1/2$ put $d=12t_0 n^2+8n I_2+1$. Then $U=d/15+1/12$ and
  $C_{52}$ requires $n^3 d/12=0$. In particular the oscillator cannot
  vanish. This cancels the particular-branch incompatibility at this
  order, without showing that all further coefficients can vanish.
* At $R=1$, $U=0$.

This proves the list.

## Reproduction

Run from the repository root

```sh
SW_THREADS=1 swarm/sw run X152 swarm/X152/refine.py
SW_THREADS=1 swarm/sw run X152 swarm/X152/slowjet.py
SW_THREADS=1 swarm/sw run X152 swarm/X152/bounded.py
```

