# Fast spin with bounded tilt at curvature infinity

**CLAIM, internally checked.** Use the differential combinations $Q,C,M$ of the three P4 rows in [X161](../X161/rows.md). In a valued differential field with $k$ of growth one, write $f=O(k^a)$ for growth $\le a$. Let $x=O(1)$, let the profiles be constants, and let the oscillators and all their derivatives be bounded. Retain
$$
 D\log k=p-x,\qquad Dx=x^2+n^2(1-k^{-4})+2nY/k^2,\qquad n\ne0 .
$$
Suppose $Y$ has growth $2+m$, $m>0$, $p=O(k^m)$, and $D$ raises growth by at most $m$. Then $Q=C=M=0$ is impossible. Growth and all comparisons can be taken in rational Puiseux powers. The argument uses no genericity of any initial coefficient.

This is useful when **tilt is an extra independent coordinate** at the curvature pole. Riccati alone then allows $Y$ to be very large because $D$ also differentiates coefficients in $x$. The last determinant is a relative of the quartic in [X152 T](../X152/vertical.md#second-comparison), now with bounded forcing and a different large parameter. Here is a proof from the free jet rows.

## Two derivative bounds

Set
$$
 h=DY/Y,\qquad s=\max(m/2,\operatorname{growth}p,\operatorname{growth}h)\le m .
$$
We claim, for every fixed $i\ge0$,
$$
 D^ip,D^ih=O(k^{(1+i)s}).                                      \tag{1}
$$
When $s<m$ this takes proof. Give $x,p,h$ weight $r$ and their jets one more $r$ per derivative, for $m/2\le r\le m$. Give $Y$ weight $m+2$, $k$ weight one and inverses opposite weights. Use $DY=hY$ to replace each $D^iY$ by $Y(D+h)^i1$. Eliminate every derivative of $x$ by Riccati. The other variables have weight zero. Formal differentiation raises weight by at most $r$ since $m\le2r$. Actual values satisfy the weight bound at $r=m$ by hypothesis.

The first two groups of terms in [high_spin.txt](high_spin.txt) give
$$
\begin{aligned}
 Q/Y^2={}&\tfrac83(Dh+2h^2-2ph)-\tfrac43 x(p+h)-4nY/k^2+E_Q,\\
 k^2 M/Y^4={}&-8Dp+124Dh+312h^2-296ph+32p^2\\
 &-21x^2-82xp-88xh-186nY/k^2+E_M .
\end{aligned}
$$
Every monomial of $E_Q,E_M$ has weight strictly below $2r$ at both ends of the interval, hence throughout. Thus solve for $Dh,Dp$ with constant pivots $8/3,-8$. Their replacements consist of jet-free terms of weight at most $2r$ and errors strictly below $2r$. This statement is simultaneous at $r=m,s$.

For clarity, to prove (1) start with the single jet and expand a term of excessive **$m$-weight**, meaning greater than $(i+1)s$, as long as that term contains positive jets. Replace a positive jet of highest order $l$ by $D^{l-1}$ applied to its replacement. Along any term in this expansion the $s$-weight never increases. An error lowers the $m$-weight by at least a fixed $\epsilon>0$ from the finite initial list, even after taking derivatives. A jet-free source differentiated $l-1$ times produces only jets below $l$. Between losses there can be only finitely many such steps by descending the multiset of positive jet orders. More explicitly, process maximal order first, removing one such factor at a time, then pass to lower orders. There are only finitely many losses before the threshold is met and branching at each step is finite. At a terminal term either its $m$-weight bounds its value as required, or it has no positive jets so its $s$-weight bounds the value. This proves (1). In particular after applying $D^i$ to either error its growth is strictly below $(2+i)s$. We did not estimate the derivative of an unspecified small remainder at the better rate.

## The obstruction

Write $\rho=k^s$, treated as a **constant for differentiation**, i.e. differentiate in a formal parameter first and substitute this value afterwards. Put
$$
 u=p/\rho,\quad v=h/\rho,\quad r_0=x/\rho,\quad z=nY/(k^2\rho^2),\quad w=\rho^2/Y^2,\quad \dot{\ }=D/\rho .
$$
These are bounded. Here $w,r_0=o(1)$, $r_0=O(z)$ and $1/\rho=O(z)$. Let $\epsilon_0$ have size $\max(|z|,|w|)$ in the valuation, meaning the greater of their two growths. Estimates below hold after any fixed number of dotted derivatives. Indeed (1) bounds all normalized jets and differentiation with the $s$ weights preserves every strict monomial estimate after normalization.

The row $F=C/Y^3-3Q/(2Y^2)$ has the following three groups after division by $\rho^2$.
* The first is $-5z$.
* The second is $-5r_0^2/2-13r_0v/2$.
* The third is $w$ times a polynomial in normalized jets. Its part free of $r_0$ is
$$
 -2u^2 y_2-2u\dot u v+2u\ddot u-u y_3
       +2\dot u^2-\dot u y_2+\ddot u v+\dddot u,
 \qquad y_2=\dot v+v^2,\quad y_3=\dot y_2+v y_2.
$$

Every other monomial of $F$ **before** dividing by $\rho^2$ has $s$-weight strictly below $m$, so contributes $o(z)$. In particular $s=m/2$ is impossible already here because $z$ would be a unit and $r_0,w$ infinitesimal.

Assume $s>m/2$, so $z=o(1)$, and $u$ or $v$ has nonzero residue. The normalized first two rows now give, modulo $o(1)$,
$$
 \dot u=4u^2-6uv+8v^2,\qquad \dot v=2uv-2v^2.
$$
To justify this also on derivatives, note the exact rules
$$
 \dot r_0=2z+r_0^2+n^2(1-k^{-4})/\rho^2,\qquad
 \dot z=(v-2u+2r_0)z,\qquad \dot w=-2vw .
$$
Thus all dotted derivatives of $z,w$ are $O(\epsilon_0)$, those of $r_0$ are as well by induction, and the previous error bounds apply. In $F/\rho^2$ and its derivatives modulo $o(\epsilon_0)$ we may use the two polynomial derivatives of $u,v$ just given and
$$
 \dot r_0=2z,\qquad \dot z=(v-2u)z,\qquad \dot w=-2vw .
$$
All dropped products have two small factors, or a factor $o(1)$ multiplying a small one. The result is the linear system given by orders $0,1,2,3$ of
$$
 -5z-13r_0v/2+w(480u^4-1680u^3v+3548u^2v^2-3529uv^3+1688v^4).
$$
After dividing the equations by $\epsilon_0$ and taking residues, at least one of the $z,w$ columns has a nonzero corresponding unknown. If $v$ has nonzero residue choose the constant factor in $\rho$ to make it one. The minors of rows $(0,1,2)$ and $(0,1,3)$ in columns $z,r_0,w$ have gcd $104$ as integer polynomials in the residual $u$. If $v$ has zero residue set the residue of $u$ to one. The first two rows then read $(-5,0,480),(10,0,7680)$. Both cases are impossible.

## Exact check

[high_spin.py](high_spin.py) uses [X162's Cartesian disk](../X162/cartesian.py) and the published combinations, taking only $Q,C,M$. The weight test writes each monomial bound as $i+jm+lr$, where a $Y$ jet of order $a$ contributes $2+m+ar$. After subtracting the stated target from a discarded term it checks $i\le0$ and $j+l/2,j+l\le0$, with strictness for all $m>0$. Each retained group is printed before any exponent or jet specialization. The last step forms the normalized polynomial and both minors by differentiation over the rationals. Reproduce from the repository root with

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X165 -u swarm/X165/high_spin.py
