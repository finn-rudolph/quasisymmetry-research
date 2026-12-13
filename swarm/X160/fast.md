# The last growth rate and a generic fast pole

**Proposition 5. CLAIM, with exact internal checks.** Suppose in
[the signed scales](scales.md) we reach an interval
$m=\beta/2$, $g=\beta$, with
$$
 P=Q,\qquad P^2=H/4,\qquad
 \delta<3m,\qquad 2\delta<5m\quad\text{if the second pair occurs}.
$$
Here the first two identities describe leading coefficients on
the interval. Such an interval is impossible in dimension three.

## Continuing through all later weights

The frequency inequalities remain strict as $m=\beta/2$ increases.
At the next wall the signed components arrive with
$P\sim Q$, $P^2\sim H/4$ at $R=0$, so $T=P-Q=o(P)$ and
$G\sim H/4$. The strengthened bounds of [scales.md](scales.md)
give (5) using only $\mathcal Q,\mathcal C$. In the first equation
$EG-H/2=o(R)$, whereas $R/P$ has order $1/2$, so $a=0$.
Then $G=H/4$, $J=P G E(E+2)T$ vanishes at $R=0$, and
$E(E+2)T=0$ implies $T=0$. Thus the identities persist, and
[matching](continuation.md) gives the same powers to the right.
This works up to and including the last interval.

For that interval, matching at $K=\infty$ followed by $t=0$
yields a place at $k=\infty$ over generic $S,t$ with
$p_s=p/(jn)$ and $q_s=(p-jY)/(jn)$ both of exact order $k$.
It is enough to transfer these two orders. Recompute the leading
equations there, as the coefficients of $k$ need not be constant
in $S,t$. Use $P,Q$ now for the leading monomials in $k$ of
$p_s,q_s$ and $H=k^2/n^2$, $E=k\partial_k$. Then $T=P-Q$
and $G=P^2-T^2$ are allowed to vanish. In leading jets the
derivation $\mathscr D$ is again $P E$ because $\mathscr D S$
and $\mathscr D t$ are bounded. The same monomial rule with
growth weights $m=1,g=\beta=2$ in powers of $k$ applies to
$\mathcal Q,\mathcal C$, now with bounded oscillator values.
We obtain
$$
              f=2P^2(G-H/4)=0,\qquad
              \dot J=0,\qquad J=3HPT/4
$$
using $W=0$. Thus $T=0$ and
$$
                   p\sim c_* k,\qquad c_*^2=-1/4,
                      \qquad Y=o(k).                       \tag{7}
$$

## A local Euler coordinate

In fact (7) alone over generic $x,u$ contradicts the necessary
equations. This genericity follows here from that of $S,t$, since
$x=jn(S+1/K)$ and $t$ is a nonconstant rational power of $u$.
Let
$$
        z=1/(c_* k),\quad V=z(p-x),\qquad X=zx,\quad U=zY .
$$
Then $V\to1$, $X,U\to0$, $Dz=-V$. To justify Euler differentiation
with constant series coefficients, use the following formal change
of coefficient field. In a completed Puiseux field with a common
finite denominator, over $\overline{\mathbb C(x,u)}$, the operator
$\Delta=-z D/V$ sends $z$ to $z$ and acts to positive order on
the coefficient field, since
$$
        D x=x^2+n^2(1-k^{-4})+2nY/k^2,\qquad Du=(i/g_{\rm ax})u
$$
are bounded, where $g_{\rm ax}$ is the arclength scale. The
operator preserves the valuation filtration by termwise
differentiation and separability.

Every residue coefficient has a unique lift killed by $\Delta$.
Indeed a first error $b z^r$ in its derivative with $r>0$ is
removed by adding $-b z^r/r$. Iteration on the common lattice
converges formally and uniqueness follows from the first positive
exponent of a difference. These lifts form a coefficient field by
uniqueness. Expand over it by successively subtracting leading
terms. Now $\Delta=z\partial_z$, while the residue
$X_1=[z]X$ is still transcendental over $\mathbb C$.

## The ordinary pole contradiction

Use the original, unsigned $\mathcal Q,\mathcal C,\mathcal N$
of [transfer.py](../X152/transfer.py), multiplied by $z^4,z^5,z^7$
respectively. Alongside these equations use the tilt equation
$$
          V(X-\Delta X)=X^2+n^2 z^2+O(z^3).
$$
Substitute $k=1/(c_*z)$ and start the jets with
$zp=V+X,\ zY=U$. For a jet stripped by $z^{i+1}$, form the
next stripped jet by applying $V(i+1-\Delta)$.

For the tilt equation with the right side moved to the left and
the first two disk rows, the indicial determinant on $X,V,U$ at
positive exponent $r$ is
$$
          -\frac83(r-1)^3(r-2)(r-3)(r-4).
$$
Thus no fractional exponent below two occurs. To see that the
clock does not enter this indicial comparison, its values are
bounded, and the first two equations have no oscillator contribution
through order one. In all three disk rows at nominal order $i=0,1$
each oscillator term contains at least $2-i$ factors of $X$ or
stripped $Y$ jets. So once $X,U=O(z)$, any oscillator contribution
through order two can use its constant coefficient.

Subscripts below denote coefficients of $z$. At order one
$\mathcal N$ gives $-32V_1=0$. At order two the tilt equation gives
$X_2=-X_1^2-n^2$ and then $\mathcal C$ gives $2 U_2=0$.
Modulo $\mathcal Q$ the second coefficient of $\mathcal N$
now equals
$$
                     -\frac{32}{5}(2 X_1^2+n^2),
$$
impossible for the generic limiting tilt. This is an obstruction
without choosing the torsion residue or restricting the profiles.

[fast.py](fast.py) verifies the weight and oscillator bounds, the
indicial determinant, these coefficients and the exact remainder
identity, with $2c_*$ a formal square root of $-1$.
[Transcript](fast.txt). Run

    SW_THREADS=1 swarm/sw run X160 -u swarm/X160/fast.py
