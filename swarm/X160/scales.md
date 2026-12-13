# Large curvature at the pole of the exponential

Use [X152 U](../X152/signed.md) and the
[matching lemma](continuation.md). This part gives the common
notation and equations for [the proof](proof.md), including the
transition where the first harmonic is present already at the
leading order in U.

## The signed coordinates

Let $j^2=-1$ denote the sign for which $Y/p\to-j$ in U and write
$i\,\mathrm{sign}(w)=je$ with $e=\pm1$. The clock is
$\xi=u^{|w|}$. Put $t=1/\rho$, $\xi=t^{-\delta}$, $\delta>0$,
using U's $\rho$ and $\gamma$. The original scale $g$ in $l=g\varphi_B$
is fixed. In the rest of this proof $g$ denotes a variable growth
exponent instead. Set
$$
 K=k^2,\quad x=-n\sigma=jn(S+1/K),\quad
 p_s=p/(jn),\quad q_s=(p-jY)/(jn),\quad \mathscr D=D/(jn).
$$
Thus $Y/n=p_s-q_s$ and $2p_s q_s-q_s^2=-(p^2+Y^2)/n^2$.
The signed Riccati and clock equations are
$$
 \mathscr D K=2K(p_s-S-1/K),\quad
 \mathscr D S=S^2-1+2q_s/K,\qquad \mathscr D t=-et/\delta .
$$
Here $S,K,t$ are independent.

Use the reduced equations $\mathcal Q,\mathcal C,\mathcal M,\mathcal N$
of [X152 U](../X152/signed.md), in this order. They are differential
consequences of $Q_2,C_{32},Q_3,C_{43}$ and the tilt equation.
The exact definitions are the Q,C,M of
[transfer.py](../X152/transfer.py) and its lower applied to $C_{43}$
using [drop43.txt](../X151/drop43.txt). This retains the full first,
second and both third-degree pairs. All later coefficients are free
as far as these necessary equations are concerned.

## The weights

For $\beta>0$ take $K=t^{-\beta}R$ and put $E=2R\partial_R$.
Consider leading orders
$$
 \frac{p}{jn}\sim t^{-m}P,\qquad
 \frac{p-jY}{jn}\sim t^{m-g} Q,\qquad
                0<\beta\le g\le2m .
$$
The equality of orders of the components at $g=2m$ here means
the signed components $p,p-jY$. Set
$$
 \kappa=\mathbf1_{g=2m},\quad H=\mathbf1_{g=\beta} R/n^2,\quad
 T=P-\kappa Q,\quad G=2P Q-\kappa Q^2.
$$
In particular $P^2=T^2+\kappa G$. The operator $t^m D/(jn)$
preserves the valuation and induces $\partial=P E$ on the
coefficient field. Indeed $t^m \mathscr D S=O(t^m+t^{2m-g+\beta})$, and
the exponent variable $t$ has constant logarithmic derivative.
A dot below denotes $\partial$.

The thresholds on the growing terms are
$$
 \delta\le m+g-\beta,\qquad
 2\delta\le 3m+g-\beta,\qquad
 3\delta\le5m+g.                                             \tag{3}
$$
Each inequality concerns only a present pair of the indicated
degree and index $(1,1),(2,2),(3,3)$. We follow the weights up
to equality, then determine what happens. At the respective
equalities let
$$
 A=-(S+e)a_0 R/(jn)^3,\quad
 F=-(S+e)d_0 R/(j(jn)^5),\quad L=c_{30}^{\rm osc}/(jn)^7,
$$
zero otherwise. Here $a_0,d_0,c_{30}^{\rm osc}$ are the coefficients
of $\xi,\xi^2,\xi^3$ in X152's $a,d,c_3$. They are nonzero if
the corresponding real pair is present. The growing companions are
$b=-je a,\ c=je d,\ d_3=-je c_3$ at these orders. The third-degree
index-one pair is strictly below its threshold $5m+g$ by the first
inequality. All opposite phases are strictly lower too.

Multiply the four signed rows by $1,-j,K,1$ and divide by
$(jn)^{d_0+2} t^{-m d_0-g}$ for row indices $d_0=2,3,4,5$
respectively (this row index is unrelated to the second sine).
Use the jet slots $P_i,Q_i$ for $D^i p,D^i(p-jY)$ after division by
$$
 (jn)^{i+1} t^{-m(i+1)},\qquad
 (jn)^{i+1} t^{-m(i-1)-g}
$$
respectively. At leading order the slots become
$\partial^i P,\partial^i Q$.

Here is a direct monomial rule for verifying the bounds. Work after
the signed change of jets and substitute $x=jn(S+1/K)$. Let $s$
denote the total power of $K$ including the row multiplier. Assign
weights $1+i,i-1$ to $P_i,Q_i$ and $1,3,5$ to the oscillators of
degrees $1,2,3$. Let $a$ be the row index $d_0$ minus the resulting
weight. Let $r$ count $Q_i$ factors and all oscillator factors
with multiplicity. Let $b$ be $s$ minus the number of first and
second oscillator factors, minus $\mathbf1_{r=0}$. Write
$r'=\max(0,r-1)$, $b_\pm=\max(0,\pm b)$.

The check in [scale.py](scale.py) gives for every monomial
$$
                   a\ge 2(r'+b_+).
$$
It works even before choosing phases and before the shift of $x$,
which can only lower $s$. After taking out the losses of the
oscillators (right sides of (3) minus left sides, with multiplicity),
the remaining loss is
$$
 (a-2r'-2b_+)m+(r'+b_+)(2m-g)+b_+(g-\beta)+b_-\beta
                         +\mathbf1_{r=0}(g-\beta).
$$
This is nonnegative. At zero loss keep the term with $K^s$
restored by $R^s$ ($b>0$ needs $\beta=g=2m$) and the appropriate
constants. Express it using $A,F,L$ above and $H$ in place of
$R/n^2$ from a factor at $g=\beta$. Terms in $S,e$ use only the
products specified in $A,F$. In the resulting table the powers of
$\kappa$ and $H$ are $r'+b_+$ and $\mathbf1_{r=0}+b_+$. A power
zero on a zero indicator means the factor one. In $\mathcal N$
some coefficients with both indicators active still involve
$n,b_{20},b_{02},I_2,p_\psi(0)$, which stay free.

There is a useful stronger bound. In $\mathcal Q,\mathcal C$ one
can use $b=s-\mathbf1_{r=0}$ even with oscillators present. Thus
these two equations need only the first two bounds in (3) with
the $-\beta$ omitted, using strict inequalities to retain the
same unforced leading equations. There are no cubic oscillators
in these two rows. The same stronger bound holds for terms
quadratic in the first oscillator in $\mathcal M,\mathcal N$.
All other oscillator terms are linear. This is the extra check in
the function unmixed of [scale.py](scale.py).

For comparison to the code, [faces.py](faces.py) first uses the
normalization of [critical.md](critical.md) with formal speed
$B/(tK)=t^{-m}$ and norm exponent $g$. Its inputs for growing
terms are
$$
 H_{\rm code}=t^g/n^2,\quad
 A_{\rm code}=t^{m+g-\delta}a_0/((jn)^3 K),\quad
 F_{\rm code}=t^{3m+g-2\delta}d_0/(j(jn)^5 K^3),\quad
 T_{\rm code}=t^{5m+g-3\delta}c_{30}^{\rm osc}/((jn)^7 K^5).
$$
In forming the table from these polynomials remove respectively
$1,2,4,5$ powers of $K$ for the code variables ($A,F$ each
already include an extra $K$), and $a$ more for $(t/B)^a$.
This gives the same $b$. The projection in [scale.py](scale.py)
uses this rule.

## Two integrals and the transport columns

For these leading polynomials, suppressing calligraphic row labels
on the numerical values, define
$$
 f=\ddot G-2P\dot G-H\dot P/2,\quad
 W=Q\dot P-P\dot Q,\qquad
 J=\dot W+2P W+H(P T-\dot T/4).
$$
The first two rows are $4f/3$ and $\dot J-2Tf$. The changes of
the last two rows from zero transport are
$$
 V=A(\ddot T-2P\dot T)+2FP,\qquad
          \frac{2}{15}(\partial-4P)V+3L/5.                    \tag{4}
$$
These short identities can also be checked without rates by
[structure.py](structure.py). Integration of the first equation
gives $\dot G-HP/2=2aR$ for an $E$-constant $a$ since
$\dot H=2P H$, $\dot R=2P R$. Substitute in $W$, obtaining
$W=G E T-H T/4-aR T/P$. Thus
$$
 EG=H/2+2aR/P,\qquad
 J=P G E(E+2)T+aR(ET-4T+T\,EP/P)=\mathrm{constant}.           \tag{5}
$$
These formulas also hold when $\kappa=0$, so that $T=P$.
All constants for $E$ belong to $\overline{\mathbb C(S)}$.
No integration with respect to arclength or physical periodicity
is needed.
