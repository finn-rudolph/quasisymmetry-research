# Logarithmic curvature poles with unrestricted torsion

**X152. CLAIM, internally checked.** This continues
[the bounded-torsion proof](fourier.md). All angular equations are for
a smooth Boozer disk, normalized as in [Theorem A](axis.md), with nonzero
constant rational $w$, primitive phase, all allowed homogeneous solutions,
and all transform derivatives zero. No profile specialization is made
apart from the mean and phase gauges there. The computations are exact
over the rationals with a square root $J$ of $-1$.

## Theorem C

Let $u=\exp(i l/g)$, $n=w/g$, $z=k^2$, $P=k'/k$, $T=\tau-I_2$,
$D=d/dl$. Consider a Puiseux germ above $u=\infty$ with
$z\sim z_0 u^m$, $m>0$ rational and $z,T,\sigma$ Puiseux. Both phases
are allowed, with the reality condition on the transported oscillators.

* Through level four $T=O(k)$.
* Through level five, if $T$ diverges, its growth is either
  $T\sim t_1 z^{1/3}$ or $T\sim t k$. The limit of $\sigma$ is
  $J=\pm i$. With $R=i m/(2J w)$, the only possibilities are in the
  following table. A required oscillator is identified by radial degree
  and angular index. The table lists necessary conditions, not solutions.

| exponent of $T$ relative to $z$ | $R$ | $t^2=\lim T^2/z$ | required oscillator |
|---|---|---|---|
| $1/3$ | $3/4$ | 0 | $(2,2),(3,3)$ |
| $1/2$ | $1$ | nonzero | |
| $1/2$ | $2/3$ | $-1$ | |
| $1/2$ | $2/3$ | $-1/6$ | $(2,2)$ |
| $1/2$ | $7/16$ | $1/32$ | |
| $1/2$ | $3/4$ | $-11/8$ | $(3,3)$ |
| $1/2$ | $-1$ | $13/2$ | $(1,1)$ or $(2,2)$ |

**Global consequence.** If $z$ is a nonconstant real trigonometric
polynomial of degree $m$ and $z\tau$ is any trigonometric polynomial,
then through level six its degree must be $4m/3$ or $3m/2$ and the
table applies. Indeed $T$ is rational in $u$ and $Q_2$ gives algebraicity
of $\sigma$ by [Section 2](axis.md#2-a-pole-test-that-does-not-assume-the-tilt).
The bounded case is excluded by Theorem B. In particular **all** $m$
coprime to six are excluded. In the $4m/3$ case $m=3d$, $|w|=2d$, so
$q=1$. In the $3m/2$ case $m=2d$ and $|w|=d/|R|$, so $q$ belongs to
$\{1,2,3,7\}$. At $q=7$ none of the oscillators through level six
can occur. These implications concern finite Fourier data. The one-place
test itself does not require a Fourier polynomial.

## 1. Weights and the speed subtraction

Replace $u^m$ by $v=z_0 u^m$ so that $z\sim v$. Then
$Dv=2JnR v$, $P\to JnR$ with any initial choice of $J^2=-1$ and
corresponding $R$. Every positive derivative of $P$ tends to zero.
Suppose $T\sim t_1 v^b$ with $b>0$. By Riccati,
$$
 D\sigma=-n(1+\sigma^2+z^{-2})-2T/z .
$$
When $b>1$, the two highest terms must cancel. Thus
$\sigma\sim s v^{(b-1)/2}$ with $t_1=-n s^2/2$. When $b=1$,
$\sigma\to Js$ with $t_1=n(s^2-1)/2$. For $b<1$, $\sigma$ tends to
a square root of $-1$, now chosen as $J$ in the definition of $R$.

Write $a,b_1$ and $c,d$ for the cosine and sine coefficients of the first
and second pairs in $\beta$. Their growth exponents are $\rho,2\rho$ with
$\rho=1/(2|R|)$, and the ratio of sine to cosine tends to $-J e$ for
$e=\operatorname{sign}(R)$, whenever present. Indeed the two exponential
coefficients are conjugate on the real arc, so a nonzero real pair
always has its growing component. The same rule holds at any index $j$,
with exponent $j\rho$.

Use $F=Q_2$. For $b<1$ the following rows remove the highest speed terms:
$$
\begin{aligned}
 C&= C_{32}-\frac z8\big(D^2F/n-\sigma DF-5n(1+\sigma^2)F\big),\\
 Q&= Q_3-\frac z4\big(\sigma D^3F/n+(4\sigma^2+2)D^2F
              +3\sigma nDF+5n^2(1+\sigma^2)F\big).
\end{aligned}
$$
These are full differential subtractions, so any solution must satisfy
$C=Q=0$. To reproduce them or their counterparts for $C_{42}, C_{43}$,
assign weight one to $z,a,b_1$, zero to all remaining variables, and
use $D\sigma=-n(1+\sigma^2)$ in the weight-preserving part of $D$.
At weight $s-1$ of a degree-$s$ row, divide in descending derivative
order by the differentiated weight-one part of $F$. Its $P'$ pivot is
$2z/3$. The remainder is zero. Subtract the same multiples of derivatives
of the **full** $F$ with the full $D$. This is the algorithm in
[`differential_subtraction`](powers.py).

The resulting exponent bounds below hold term by term. Here $x,y$ are
trial bounds for the first and second oscillator exponents. Assign weight
$b$ to $T$ and each derivative of $T$, weight one to $z$, the stated
tilt bound to $\sigma$ and zero to all other jets and profiles.

| region | rows | $x$ | $y$ | first bound | second bound | third bound |
|---|---|---|---|---|---|---|
| $b\ge1$ | $F,C_{32},Q_3$ | $(5b-1)/2$ | $4b-1$ | $3b-1$ | $4b-1$ | $5b-2$ |
| $0<b\le1$ | $F,C,Q$ | $\max(1,2b)$ | $x+b$ | $x$ | $y$ | $y$ |

The [weight checker](powers.py) tests the endpoints $0,1/2,1$ and
the slope along the last ray. On each open interval the maximal terms
are precisely those attaining equality at one interior point, by
affineness and the endpoint bounds. All $P$ jets are retained in this
test. Positive derivatives are set to zero only **after** taking the
leading terms.

## 2. Torsion growing at least as fast as $z$

Let $b>1$. The unforced leading term of $F$ is $n^4 s^6/6$.
The only contribution from the first pair is
$2((P-n\sigma)a+nb_1)/3$. This forces $\rho=x$ and
$a\sim A v^x$. Since $2x>y$, the second pair must vanish by
$C_{32}$, where it contributes exactly $-d/2$. The leading terms of
$F,Q_3$ then give
$$
 n s(s^5n^3-4A)/6=0,\qquad (s^5n^3-2A)^2/8=0,
$$
which is impossible.

Let $b=1$. A first pair with $\rho>2$ would force the second pair to
vanish by $C_{32}$ (its exponent $2\rho$ would exceed both $3$ and
$1+\rho$). Then the quadratic term $a^2/(2z)$ in $Q_3$ dominates.
Thus $\rho\le2$ if the first pair is present, and then $2\rho\le3$
if the second is present. In the leading rows put
$a\sim Jn^3 A v^2$ at $\rho=2$ or $c\sim Jn^5 C_0 v^3$ at
$2\rho=3$, zero in the leading computation otherwise. Divide the rows
by $n^4,n^5,n^6$ in the table order.

With neither leading input divide all three by $(s^2-1)^2$, a unit.
The first becomes $-(16R^2+22Rs+s^2-4)/6$. The two resultants eliminating
$s$ against the first have gcd dividing $(4R^2-9)(64R^2-1)$.
At all four candidate values the three polynomials in $s$ have gcd
dividing $s^2-1$. For $R=\pm1/4$ eliminate $A$ against the first row
and take the gcd of the two resultants. It divides $(s^2-1)^4$.
For $R=\pm1/3$ eliminate $C_0$ between the last two rows. The gcd with
the first divides $(s^2-1)^2$. Each case contradicts $t_1\ne0$.

## 3. The interval $1/2<b<1$

In both remaining intervals the bounds $x,y$ in the second line of the
table do apply to the oscillators. If $\rho>x\ge1$ the leading factor
of the first pair in $F$ is proportional to $R-1-e\ne0$.
Once that bound is known the $-d/2$ in $C$ gives the second.
In leading calculations use $a\sim Jn A v^x$ and $c\sim Jn^2 C_0 v^y$
at matching exponents, zero otherwise. The two matches are mutually
exclusive. Divide $F,C,Q$ by $n^2,n^2,n^3$, respectively.

Here $x=2b$, $y=3b$. With neither pair matching, $F$ gives
$-2(4Rb-2R+3)(8Rb-1)t_1^2/3$. On the two factors in order, $C$
gives $-(26R-47)t_1^3/4$ and $3t_1^3/8$. The first factor requires
$R<0$, so both cases are impossible. For a second pair match $3Rb=e$,
the first equation instead requires $6R=13$ for $e=1$, $6R=5$ for
$e=-1$. Neither is feasible. For a first pair match $4Rb=e$ the
$e=-1$ resultant in $A$ from $F,C$ is $-(12R-5)t_1^3/2$, again
impossible. Therefore $1/4<R<1/2$, $4Rb=1$ and
$F$ gives $2(2t_1^2-A)(R-2)/3=0$. We must have $a\sim 2JnT^2$.

To reach the next weight **without** assumptions on intermediate
powers of $T,P$, form
$$
\begin{aligned}
 W={}&Q-2\sigma\big(DC+(-2P+3n\sigma)C\big)+7T D^2F/(2n)\\
     &-(-31\sigma T/2+6PT/n-6DT/n)DF\\
     &-(3\sigma PT-27\sigma DT/2+6P DT/n+nT-3D^2T/n)F.
\end{aligned}
$$
Let $X=z/T^2$, $Y=T/z$. Both tend to zero. The second pair is
absent. Rewrite $W/T^3$ in $X,Y$ using variables $D^jT/T$, $a/T^2$,
$b_1/T^2$, $\sigma$, and the speed jets. Exponents of $X,Y$ are
nonnegative, and **all** terms of $Y$-degree zero sum to zero at
$\sigma=J$, $b_1=-Ja$, identically in the other variables. These
polynomial identities are checked in [large.py](large.py). Thus only
the $X^0$ terms at $Y$-degrees zero and one are needed at order $Y$.
In fact $b_1+Ja=O(v^{-2b})$ and Riccati gives
$$
 \ell=2R(1-b)=2R-1/2,\qquad
 \sigma=J+\frac{2J}{n(2-\ell)}Y+o(Y).
$$
An earlier homogeneous correction would have exponent $1/R>1-b$.
Substitute the displayed limits and $D^jT/T\to(Jn/2)^j$. The coefficient
of $Y$ in $(2-\ell) W/T^3$ is
$$
                   2n^2(4R-5)^2(2R-3)\ne0.
$$
This finishes the level-four bound.

## 4. First restrictions at $0<b\le1/2$

Here $x=1$, $y=1+b$. For $b<1/2$ with no match, use the leading $F$
to substitute $b_{20}=b_{02}+R-1/2+Jb_{11}$. Then $C$ gives
$$
 D_b(R)=(2b^2-2b-4)R^2+(b+6)R-2=0 .
$$
Any real root is positive and less than one, by the signs for $R\le0$
and the value and slope at one. For a negative first or second match,
use $F$ to solve for $b_{20}$ again. The resultants in $A$ or $C_0$
between $C,Q$ are, respectively,
$$
 (b-4)(2b+1)(b^2-2b-12)t_1^2/4,\qquad -2t_1 R(11R-1),
$$
nonzero. The positive matches have $R=1/2$ and $R=1/(1+b)$,
respectively. For the latter $C$ requires $C_0=(1-R)t_1$.

For $b=1/2$ write $t=\lim T/k$, choosing $k\sim v^{1/2}$.
At a negative first match the equations after $F$ give
$12t^2-14A-51=20t^2+14A-85=0$, forcing $A=0$. At a negative
second match they give $5t^3-25t+3C_0=35t^3-175t-3C_0=0$, forcing
$C_0=0$. With no matching pairs, $F$ determines
$b_{20}=b_{02}+R-1/2+Jb_{11}+(4R-1)t^2$ and $C$ requires
$(R-1)(9R+2t^2-4)=0$. The positive matches have $R=1/2$ and $2/3$.
The remaining checks will treat them too.

## 5. One lower weight at the slow poles

Put $H=1/k$ and scale the variables by the following powers of $H$.
Each $D^jT$ gets power one, the first pair two, the second pair three,
the two third-degree pairs five. Scale $F$ by $H^2$, $C,Q$ by $H^3$,
and the speed-subtracted $C_{42}, C_{43}$ by $H^5$.
All powers of $H$ in these polynomials are nonnegative, as checked
termwise in [edge.py](edge.py). The first two pairs are already bounded
after scaling. For the third pairs their only contributions to the last
two rows are $(b_3-9d_3)/5$ and $(-a_3+3c_3)/5$ in scaled variables.
Their growth exponents differ, so the first equation bounds them both
after scaling. Here $(a_3,b_3)$ has index one and $(c_3,d_3)$ index three.

For $R>0$ the scaled sine of each of the first two pairs equals $-J$
times its scaled cosine modulo $O(H^2)$ by reality and growth.
For $R\le2$ we may write $\sigma=J+H Z$, $Z$ bounded, except for
$R=2,b=1/2$ which is impossible by the nonzero Riccati forcing
$-2t H$ at its homogeneous resonance. Indeed a correction before $H$
would need exponent $1/R<1/2$ in $v^{-1}$. For $R>2$ both first
pairs are $o(H)$ after scaling, so one uses an arbitrary bounded
$\sigma$ and omits the first two pairs modulo $o(H)$. This latter
calculation is valid whenever those two pairs are $o(H)$.

Here is the detail for $R<0$. Only $b=1/2$ remains. Both first pairs
decay after scaling, with exponents $2-1/|R|$, $3-2/|R|$ in $H$
if present. The linear coefficients of the unpolarized cosine inputs in
$H^3W$ at $\sigma=J$, sine $=+J$ times cosine, are
$$
              Jn^2 t(R-3)(2R-1),\qquad 4JnR ,
$$
respectively, using the constant limits of the other variables. Both
are nonzero. The degree-zero part without those inputs vanishes
identically at $\sigma=J$ by the same cancellation in Section 3, and
$\sigma=J+O(H)$ by Riccati. Thus any exponent below one is impossible,
since the two exponents coincide only when they both equal one.
They equal one at $R=-1$, already recorded in the table if at least
one pair occurs. Otherwise the arbitrary-$\sigma$ calculation applies.

For clarity, the following is the full elimination recipe used in
[edge.py](edge.py). Calculations modulo $H^2$ mean the constant and
linear coefficients, with error $O(H^2)$ for bounded inputs or $o(H)$
where inputs have been omitted. The arclength derivative preserves
these bounds for Puiseux germs. It acts on the variable for $D^jT$
by shifting to the next one and subtracting $P$ times that variable.
On an oscillator of index $j$ with scaling power $d$ it acts by the
usual rotation at $jn$, minus $dP$ times the pair. Also $DH=-PH$,
$DZ=(P-2Jn)Z-2\widehat T-nHZ^2+O(H^3)$,
$\widehat T=HT$. In the arbitrary-tilt calculation use Riccati directly.

1. In $H^2 F$ the order-zero part has $P'$ pivot $2/3$ and no higher
   speed derivatives. Solve for $P'=f_0+H f_1$ to first order by using
   $f_0$ and its derivatives in the order-one part, as in Theorem B.
   Replace all positive speed derivatives by differentiating this solve.
2. Write $G$ for $H^3 C$ after the solve. Its order-zero part has
   pivot $-4\widehat T^2-1/4$ in the scaled $T''$.
   For each of the three other rows $H^3Q,H^5\widetilde C_{43},
   H^5\widetilde C_{42}$ first add $4s\widehat T (H D^3T)G/(5n)$
   to the last row only, where $s=J$ in the $Z$ calculation and
   $s=\sigma$ otherwise. In the order-zero part divide in descending
   derivative order by the order-zero parts of $D^jG$, $j=3,2,1,0$.
   In detail, remove the highest power of the scaled $T^{(j+2)}$ by
   dividing its coefficient by the pivot, multiplying by the variable
   to one less power, and subtracting that multiple of the **full**
   $D^jG$. All coefficient divisions are exact polynomial divisions.
   Thus this argument never requires a nonzero numerical spin pivot.
3. The three order-zero remainders are identically $0,(-a_3+3c_3)/5,
   (b_3-9d_3)/5$. Consequently both scaled third-degree pairs are
   $O(H)$. At order $H$ take limits of the coefficient polynomials,
   leaving the displayed direct inputs divided by $H$ to be added.
   Substitute $P=JnR$, $H D^jT=(JnR)^j t$ with $t=0$ when $b<1/2$.
   Use $P'\to0$ to solve for $b_{20}$. The order-one part of the first
   remainder has pivot $12n^2$ for $c_{30}$. Use it to eliminate this
   constant from the other two remainders.

With no leading scaled first or second pair the final two coefficients
before the direct inputs are $(D,-JD/3)$. For $t=0$,
$$
                 D=4n^3(2R-1)(R-1)^2/5 .
$$
For $t\ne0$, $G$ requires $(R-1)(9R+2t^2-4)=0$. At $R=1$, $D=0$.
On $9R+2t^2-4=0$ one has
$$
                  D=4n^3(t^2+1)(32t^2-1)(2t^2+5)^2/3645 .
$$
The only possible cancellations of a nonzero $D$ are from a third-degree
pair with $j\rho=2$, hence $|R|=1/4$ or $3/4$. The ratio of the two
direct inputs is $-Je$ for $j=1$ and $-Je/3$ for $j=3$, so only
$R=3/4$ works. At $t=0$ this forces a second match in Section 4 since
$D_b(3/4)=(9b^2-3b+2)/8\ne0$. Thus $b=1/3$. At $t\ne0$ the value
is $t^2=-11/8$.

At a matching scaled first pair use $R=1/2$ and $H^2a\to Jn A$.
For $t=0$ the first of the two coefficients is $-3n^3 A/10$.
For $t\ne0$ the $G$ equation sets $A=2t^2+1/2$ and that coefficient
is $-3n^3/20$. There is no matching third-degree input. This excludes
the first match. At a matching scaled second pair $b=1/2$, $R=2/3$,
$H^3c\to Jn^2 C_0$ and $G$ requires $3C_0=t^3+t$. Riccati gives
$Z\to 3Jt/(2n)$. Now the first coefficient is
$4n^3(t^2+1)(6t^2+1)/135$. Only $t^2=-1/6$ has nonzero $C_0$.
This completes the table.

## Reproduction

From the root, run
```sh
SW_THREADS=1 swarm/sw run X152 swarm/X152/large.py
SW_THREADS=1 swarm/sw run X152 swarm/X152/edge.py
```
See [large.txt](large.txt), [edge.txt](edge.txt). The shared
[polynomial weights](powers.py) take their input from the same
[arclength calculation](check.py) compared with Q5 in Theorem A.
All substitutions are necessary conditions only.
