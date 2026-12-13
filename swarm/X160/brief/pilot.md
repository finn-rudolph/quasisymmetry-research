# First correction on the critical family of X152 U

**CLAIM, internally checked.** Use [U's notation and hypotheses](../../X152/signed.md)
in dimension three. If $a_*\ne0$ at one such place then the second
pair vanishes. The cubic of index three vanishes too if
$\gamma\ge1/2$. The last two reduced level-five rows give no further
exclusion on U's leading forms.

[Code](pilot.py) and [output](pilot.txt) use X152's
[modes](../../X152/modes.py) for all six reduced rows in order
$Q,\mathcal C,\mathcal M,\mathcal N,A_{42},\mathcal B$.
Reproduce from the root with

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_CORES=0-3 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X160 swarm/X160/brief/pilot.py
~~~

## Two weights

Put $t=1/\rho$, $\xi=\rho^{1+\gamma}$ on the critical family.
The index $m$ grows as $\xi^m$ if present, by reality. The losses
from U's nominal weights for the second, cubic index one and cubic
index three are $1-\gamma,4,2-2\gamma$. U requires all to be positive
when present. Hence only $0\le\gamma<1$ needs testing.

Write $q=p-jY$, $s=x-jn/K$, $K=k^2$, $E=k\partial_k$ at fixed $s,t$,
$I=i\operatorname{sgn} w$. In this calculation use series
$$
 U=tp,\qquad g=2U t^{\gamma-1}q,\qquad H=Kt^\gamma,
 \qquad L=g+H/4,\quad v=EU/U,\quad A=a_*/U,\quad W=EL-A/4.
$$
Their leading coefficients agree with U's definitions. In particular
$U_0=B/K$, $Z=j(s/n+I)K$, $L_0=C+A_0/8+ZA_0/48$,
$v_0=-2$, $W_0=ZA_0/12$. Here $B,C$ are algebraic over $\mathbb C(s)$.
The exact operator on the series is
$$
 tD=(U-tx)E+t(s^2+n^2+2jnq/K)\partial_s-\lambda t^2\partial_t,
 \qquad \lambda=In/(1+\gamma).
$$

Give $D^ip,D^iq$ weights $1+i,\gamma-1+i$ in $\rho$ and use U's
oscillator weights. Row bounds are $d+\gamma$, $d=2,3,4,5,6,8$,
checked at $\gamma=0,1,2$. Divide by $\rho^{d+\gamma}U^d$ and
multiply respectively by $1,-j,K,1,n,n^2$. Substituting U's leading
forms, with the strict second and cubic bounds, kills both extra
rows. For bounded norm the code uses $T=K/(K-4C)$ and
$ET=2T-2T^2$ as in U. The rows are linear in $C,K$ after fixing $T$.

Through loss one retain the leading expressions of U with these
series, including $H$, and add the sources at their actual losses.
Indeed each monomial's weight has slope equal to the number of
$q$ jets and oscillator factors. Slope at least two costs at least
$2-\gamma>1$ by the endpoint bound. Slope zero gives the $H$ part
and lower integer shifts of it. Slope one has integral nominal losses.
The opposite first phase costs $2(1+\gamma)$. At loss one also include
the other terms of $tD$ and the next nominal coefficients. The
$q\partial_s$ term costs $2-\gamma>1$.

At any place over $k=\infty$ in the coefficient field, the leading
$p,q$ jet coefficients have $k$-degree at most $-2-2i,6-2i$.
With the second and cubic columns separated, the script checks
degrees at most $4,6$ for the nominal leading and next rows after
normalization. The test at $\gamma=0$ includes both slope zero and
one. At positive $\gamma$ the slope-zero terms can only move later.
Replacing one $U_0 E$ by the loss-one part of $tD$ raises this degree
bound by at most two. The $s$ derivative here acts on the explicit
leading coefficients. Thus all additional sources at one, apart
from the separated harmonics, are $O(k^6)$.

## Elimination through loss one

Consider positive Puiseux losses $e\le1$ successively. Suppose
$v+2$ and $W-ZA/12$ vanish at smaller losses and no oscillator source
apart from the first has entered. Write $f_e=[t^e](v+2)$ and
$w_e=[t^e](W-ZA/12)$. The leading $Q$ identity in U gives
$$
 EW-(2-v)W=0
$$
below one, with an error $O(k^6)$ in the coefficient at one.
This follows directly by inserting $EL=W+A/4$ in
$(E-2)(U EL)=-a_*/2$ and using the normalized $Q$ bound.
Since $E(ZA)=(2-v)ZA$, one gets $(E-4)w_e=0$ below one
and $(E-4)w_1=O(k^6)$ at one. Thus $w_e=O(k^4)$ below one and
$w_1=O(k^6)$. In U's reduced $\mathcal C,\mathcal M,\mathcal N$
one can still replace $EW$ by $(2-v)W$ with error $O(k^6)$ at
one. The discarded terms are linear in this error and its Euler
derivatives. Their multipliers at the leading form have degree at
most zero, since the normalized leading row bound four assigns
degree four to each normalized $q$ jet.

At $v=-2$ the three expressions for zero higher Euler derivatives
of $v$ are, writing $F$ for the second source $d/(j\rho^{\gamma+3}U^3)$,
$$
 -F/2,\qquad -144(W-ZA/12)+(2Z-10)F,\qquad
 (768/5)(W-ZA/12)+(64/5-16Z/15)F
$$
plus the direct cubic in the last row. Hence variations in $L,A$
at fixed $W-ZA/12$ contribute nothing. For a nonzero $f_e$ of
$k$-degree $m$ the leading linear response in $\mathcal C$ is
$$
 (ZA_0) f_e (m^2+2m-16)/48
$$
at degree $m+4$, by the printed Euler calculation. The multiplier
has no rational root. When there is no source below one this
forces $f_e=0$ and then $\mathcal M$ gives $w_e=0$, closing the
induction. Fractional changes of $B,C$ are allowed.

At a second source or at one the other terms of $\mathcal C$ have
degree at most six, so $f_e=O(k^2)$. Its effect in $\mathcal M$ and
$\mathcal N$ has degree at most six by the leading bound. A second
pair would enter first at $e=1-\gamma$, with $F_e$ of degree six.
Then $2ZF_e$ has degree eight in $\mathcal M$, impossible. Without
the second, a cubic of index three entering at $e=2-2\gamma\le1$
gives a nonzero direct coefficient proportional to $U_0^{-5}$ of
degree ten in $\mathcal N$, also impossible. The index-one cubic
is unrestricted by this test.

## Where the comparison stops

At loss one with those sources absent the estimates imply
$[t]U=O(1)$ and $[t]g=O(k^6)$. Indeed $E\log U=v$ and $EL=W+A/4$,
and below one the only velocity corrections are multiples of
$1/K$ over the constants of $E$. Set
$$
 R=ja_*(s/n+I)/(96B^2),\qquad
 f=\lim_{k\to\infty}[t]U,\qquad
 h=\lim_{k\to\infty}\frac{B}{Rk^8}[t](t^{\gamma-1}q),
 \qquad b=(s^2+n^2)B'/B .
$$
Here $t^{\gamma-1}q$ starts with leading $k$ term $Rk^6$.
The degree-six equations computed by the script's edge function have
symbols $(s,m,Z,G,v)=(s,\lambda,b,f,h)$ in the output. For the top
coefficients of the two jet sequences strip $B^{i+1}, B^i R$
respectively and one fewer $B$ in each correction. The recurrence
uses $(s^2+n^2)R'/R=s-In-2b$ and $(1+\gamma)\lambda=In$.
Equivalently the code sets $B=1,a_*=96n$ after factoring out the
common powers. It checks every retained term has one first-mode
or $q$ factor. The two first rows have determinant 1024 in $f,h$
and all six equations admit
$$
 f=-(\lambda+b)/2-13s/4,\qquad h=-2f .
$$
Thus these highest powers do not constrain $B'(s)$ further.
No assertion about a lift to lower powers or later losses follows.
