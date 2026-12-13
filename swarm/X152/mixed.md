# Only a first-degree oscillator could support an algebraic defect

**Theorem L of X152. CLAIM with exact internal checks.** Under
[Theorem J's hypotheses](global.md), if any tested defect jet
through level $L\ge6$ occurs then the degree-one oscillator is
nonzero. Thus the conclusion of Theorem J now needs only the
absence of the first pair. The algebraic hypothesis can be at
one real Taylor germ, and can again be replaced by algebraic
dependence of $k,Dk$ there. This applies to all real profiles
and all rational $w\ne0$ with zero shear. A truly nonzero first
pair is **outside** the transfer below.

## 1. The ordinary pole tests

Suppose otherwise. By Theorem J and [Theorem K](sinusoid.md)
we have $q=1$, nonzero $(2,2),(3,3)$ pairs, only divergent
$R=1$ logarithmic places, and at least one ordinary pole of
curvature. Use the notation of Theorem J. At ordinary poles use
the chart
$$
 y=\lim P/k,\qquad z=1/(yk),\qquad
 x=X/z,\quad P=V/z,\quad Y=U/z,\quad D=-V\,d/dz.
$$
Use [X151 Theorems I](../X151/affine.md) and
[K](../X151/mixed.md) as follows. Their $Y^2,T$ are our $y^2,Y$.
The three leading equations Riccati, $Q,C$ and their indicial
matrices are unchanged for every type in Section 1 of our Theorem J.
Indeed only $C$ changes, by $-d/2$, with $c,d$ the second cosine
and sine, analytic in arclength. These changes start at order five
after scaling. In the $z$ chart, the same applies to first fractional
exponents, since the oscillator equations $V\,dc/dz=2nd$,
$V\,dd/dz=-2nc$ introduce no earlier fractional exponent.
The determinants in those two papers have no positive nonintegral
rational roots. Hence integral lifts are valid.

Call the reduced rows built with [drop42](../X151/drop42.txt)
and [dropQ4](../X151/dropQ4.txt) $A_{42}$ and $\mathcal B$.
At linear tilt use subscripts for coefficients after scaling
$Q,C,M,N,A_{42},\mathcal B$ by $z$ to powers $4,5,4,7,8,10$.
The changes in these six rows start no earlier than orders
$\infty,5,2,2,2,4$ as checked by [mixed.py](mixed.py). Thus:

* At bounded spin with linear tilt $M_1,N_1$ force $B=0$ as in
  X151 Theorem I, and $V_1=X_1=U_2=0$. With divergent spin and
  linear tilt the real part of $\mathcal B_1$ forces $B=0$ as
  in X151 Theorem K. For fast poles $B=0$ follows already from
  our Theorem J. Thus $\alpha$ is real, $c_{21}=0$, and the
  comparison of $C_0$ in [partners.txt](partners.txt) applies.
  The possibility $y^2=-1/9$ has no real $\alpha$.
* At divergent spin and linear tilt, the first-order lift and
  profile solves are unchanged. In $M_2$ replace the solution for
  $I_4$ by the particular solution **minus $d(0)/2$**. Under
  this substitution $N_2$ is unchanged. The changes of
  $(M_3,N_3,(A_{42})_3)$ are
  $$
       c(0)\left(-6,-926464/18555,-3705856/(6185n)\right).
  $$
  They cancel in $N_3-(463232/11133)M_3+n(A_{42})_3/3$.
  Neither $d(0)$ nor $c(0)$ is assumed real. After cancellation
  the original imaginary-part identity of
  [X151's cubic test](../X151/mixed.md#linear-tilt-with-divergent-spin-is-locally-impossible)
  applies to the two unchanged expressions. The contradiction is
  $602796n/1237=0$.
* At $y^2=5/583$ the replacement in $M_2$ and invariance of $N_2$
  are the same. In this case $M_3=-6c(0)$, so $c(0)=0$.
* At fast poles scale $M$ by $z^5$. We use $V_1=U_2=0$,
  $X_1^2=-n^2/2$, $X_2=-n^2/2$, $d_0=12\Delta+7$
  from X151 Theorem I. In addition to $C_3$ use $C_4$,
  still unchanged. Writing $Z=n U_1$, the two equations are
  $$
  \begin{aligned}
   0&=56\Delta^2-838\Delta+18Z-54b_{20}-72c_{12}-487,\\
   0&=128\Delta^2-24\Delta Z-24\Delta W+138\Delta-20Z-22W
          -6b_{20}-8c_{12}+39.
  \end{aligned}
  $$

No third pair enters at these orders. The [local lift](ordinary.py)
implements the jet recurrence
$f_{i+1}=V((i+1)f_i-zf_i')$ for $f_i=z^{i+1}D^i(p\text{ or }Y)$
and the two oscillator recursions. The signed changes above hold
before either linear case's order-one profile solves, with
$C_0=(58\alpha^2+8\alpha+1)/6$ from the logarithmic pole already
substituted. See [mixed.txt](mixed.txt).

## 2. An extra trigonometric polynomial

Only two possibilities remain. Put
$$
 \mathcal H=G-aK-b f,\qquad f=K(1+x^2/n^2)+1/K .
$$

| ordinary type | quadratic in $\alpha$ | $(a,b)$ |
|---|---|---|
| fast | $1228\alpha^2-172\alpha-3$ | $(-1/2,1/2)$ |
| linear | $8497225\alpha^2+14984849\alpha+5666416$ | $(20/583,0)$ |

The indicated quadratics must vanish by comparison of $C_0$.
They are irreducible and distinct. Thus the same type occurs at
all ordinary poles. At a fast pole
$G=1/z^2+2X_1/z+O(1)$, $f=-2/z^2+4X_1/z+O(1)$,
$K=-4/z^2$. At a linear pole $G=4/z^2+O(1)$ and
$K=583/(5z^2)$. So $\mathcal H$ is regular at all these poles.
It is also regular at ordinary places with finite curvature by
Section 1 of Theorem J.

At infinity use [Theorem K's common coefficients](sinusoid.md).
Rotate $\xi$ so that $\rho=t_0/(n\kappa)>0$. Use
$r=\rho/\xi$, $\ell=\rho^{-2}$ and new series $U,V,X$ defined by
$$
 K=\alpha U^2/(n^2r^2),\quad Y=\alpha V/(nr),\qquad x=-JnX,\qquad
 p=Jn(1-rU'/U-X),\quad D=-Jn r\partial_r.
$$
All three constant terms are one, and the linear coefficients are
$-L,2-2L,2$ respectively, $L=np_1/t_0$.
They are real and common at infinity. Indeed $2\alpha+1\ne0$
and $D_0=2+4\Delta-d_0$ is real and determined by the type.
All higher terms use integral exponents. The first nonintegral
exponent $s$ would require
$$
        12\alpha^2+(16s^2-40s+30)\alpha+s^2-s=0
$$
by the $R=1$ determinant in [Theorem I](poles.md) and
[refine.txt](refine.txt), as $s$ cannot equal $1,2,3$.
The only changes in the three indicial rows again start at
positive integer order. Reducing by either quadratic above gives
two coefficients with constant gcd in $s$.

Consequently $\mathcal H$ has fixed principal part at every
place over infinity and, by reality, at every place over zero.
Subtracting the corresponding Laurent terms leaves a global
regular function. Write $h_j=[r^j]n^2r^2\mathcal H$. The leading
two coefficients are real and the Laurent degree is at most two.
Thus
$$
       h_3=\ell h_1,\qquad h_4=\ell^2 h_0,\qquad h_j=0\quad(j>4).
       \tag{3}
$$
This does not require single-valuedness of $U,V,X$ in the original
phase.

## 3. Final lifts

Use (1) of [Theorem J](global.md) throughout. The rotation above
gives
$$
 n r^2(c,d)=\mathcal D\big((J,1)+\ell^2r^4(-J,1)\big),\qquad
 \mathcal D=\alpha n B_2 .
$$
Here $\mathcal D$ is real nonzero. At an ordinary linear pole
$c=0$ therefore gives $nd=\pm2\ell\mathcal D$ there.
For the logarithmic lift take
$$
 rX'=X^2-1+\frac{n^4 r^4}{\alpha^2 U^4}-\frac{2rV}{U^2},
 \qquad r^2 Q,\qquad nr^3 C,\qquad r^2 M .
$$
Use
$$
 n^2r^2\mathcal H=
 -n^4 r^2(1-rU'/U-X)^2+\alpha^2 V^2-a\alpha U^2
 -b\left(\alpha U^2(1-X^2)+\frac{n^4 r^4}{\alpha U^2}\right).
$$
Work in the quadratic number field, with variables $W=n I_2$,
$I=n I_4$, $F=n^4$, $E=\ell$, $R=X_2$, $C=c_{12}$ in
[logharm.py](logharm.py). The code groups terms by powers of $n$
modulo four and explicitly verifies all pivot inverses.

At order two solve $Q,C$ for $U_2,V_2$, retaining $X_2$.
At order three solve Riccati, $C$, and the first equation of
(3) for $X_3,U_3,V_3$. At subsequent orders solve Riccati,
$Q,C$ for $X_j,U_j,V_j$. Always use subscripts on the **scaled**
rows. Eliminate $I,R$ by $M_2,Q_3$ in that order. Here $Q_3$
means an order of $Q$, distinct from the raw disk obstruction.

* Fast. Use the two ordinary $C$ equations to fix $c_{12}$ and
  $Z$ first. Lift through five, solve $M_3$ for $F$. The remaining
  $M_4,M_5$ and equations (3) at four and five generate the unit
  ideal together with the fast quadratic.
* Linear. Lift through four. From the ordinary pole take $N_2$
  after solving $M_2$ there, and the equality of the two formulas
  for $I$, including the appropriate shift $\mp\ell\mathcal D$.
  They solve successively for $F,E$ by [linear.py](linear.py) and
  [mixed.py](mixed.py). For either sign the remaining $M_3,M_4$
  and (3) at four generate the unit ideal together with the linear
  quadratic.

All three unit checks are over the rationals. This excludes the
last ordinary poles and proves the theorem. The computation builds
all six rows from the disk directly and uses X151's stored multipliers
to reduce them. No precomputed series or bases are read.
Reproduce from the root

```sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/mixed.py
```
