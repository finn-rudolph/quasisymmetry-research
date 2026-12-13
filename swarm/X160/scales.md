# Large curvature at the pole of the exponential

Working derivation for X160. Use [the signed normalization](critical.md)
and the [matching lemma](continuation.md). Here the same letters
$P,Q$ will often denote **leading coefficients**, specified below.
Keep $\mathcal Q,\mathcal C,\mathcal M$ and add the reduced
$\mathcal N$ of [X152 U](../X152/signed.md). These are necessary
equations through level five, with the full first, second, and both
third-degree pairs. Write $t=1/\rho$, $\xi=t^{-\delta}$.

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
coefficient field. Indeed $t^m dS=O(t^m+t^{2m-g+\beta})$, and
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
The following recipe defines the normalized leading polynomials
and verifies the bounds without needing to list long expressions.
In [faces.py](faces.py) take the monomials indexed by $(a,r)$
as in [Proposition 1](critical.md). Use the instantaneous
normalization $B/t=t^{-m} K$ in the scaling of the slots,
$t^{-\gamma}=t^{-g}$ for the norm scale. Then $P_i,Q_i$ at
leading order are $\partial^i P,\partial^i Q$. The $K$-powers
to remove from the scaled $H,A,F,L$ are respectively $1,2,4,5$,
since the enhanced first and second columns contain one additional
power of $K$. More explicitly these substitutions in faces.py are
$$
 H_{\rm code}=t^g/n^2,\quad
 A_{\rm code}=t^{m+g-\delta}a_0/((jn)^3K),\quad
 F_{\rm code}=t^{3m+g-2\delta}d_0/(j(jn)^5 K^3),\quad
 T_{\rm code}=t^{5m+g-3\delta}c_{30}^{\rm osc}/((jn)^7 K^5).
$$
Strip those $K$-powers, and subtract another $a$ from the resulting
degree in $K$ for the explicit factor $(t/B)^a$. Call the new
degree $b$. Put $r'=\max(0,r-1)$. The check in
[scale.py](scale.py) gives
$$
                   a\ge 2(r'+\max(0,b)).
$$
For $r=0$ the zero-slope factor $t^g$ is already in
$H_{\rm code}$. Apart from the scaled amplitudes and this factor
the monomial's loss is
$$
 (a-2r'-2b_+)m+(r'+b_+)(2m-g)+b_+(g-\beta)+b_-\beta
$$
where $b_+=\max(0,b), b_-=\max(0,-b)$. This proves the bounds.
At equality keep the term with $K^b$ restored by $R^b$
($b>0$ needs $\beta=g=2m$). The exponents of $\kappa$ and $H$
in the resulting table are $r'+b_+$ and $\mathbf1_{r=0}+b_+$.
Terms with $S,e$ use only the products specified in $A,F$.
This check is after the exact signed and growing-phase changes.
For opposite phases one may change the sign $e$ separately for
each pair, or use the unspecialized monomial bounds.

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
