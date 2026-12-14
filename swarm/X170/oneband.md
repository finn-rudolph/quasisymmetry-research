# A resonant obstruction with arbitrarily wide sidebands

**CLAIM, internal proof.** Keep the analytic nonrotational hypotheses of [poles.md](poles.md), nonconstant pressure in the domain, and a resonant angular QS torus with nonconstant strength. In the basis there, assume that on a collar
$$
 P=|B|^2=A(Z)+B_1(Z) W+B_1^*(Z) W^{-1},\qquad
 R^*(Z)=\overline{R(1/\bar Z)},
$$
with Laurent polynomial coefficients of bounded degree, analytic in the label. Suppose the $W$-mean $A$ has the same $Z$ degree $d>0$ throughout the collar as on the central torus, and all its central zeros in $\mathbb C^*$ are simple. Then **the shear vanishes**. There is no relative bound on the degree of $B_1$ and no phase restriction. One may replace the two powers of $W$ by $W^j,W^{-j}$ for any fixed positive integer $j$. Indeed use the variable $W^j$ in place of $W$, with field direction $q/j$ in the resulting coordinates. The line-mean constraints in the quotient follow by lifting closed lines, traversing each quotient line a whole number of times. The obstruction only uses those scalar constraints and the absence of an angular shell.

Here is the proof for $j=1$. Assume nonzero shear. Use $q$ as label and the analytic angles of [poles.md, §2](poles.md). The sideband coefficient $B_1$ must enter, since otherwise the whole collar is QS. Shrink so it is nonzero as polynomial for all small $q\ne0$. Theorem 1 there says every root of $A$ continues as a vertical root with all off-line coefficients doubly zero. These are **all** the roots of $A$ by the degree hypothesis. Consequently
$$
 P=A Q,\quad Q=1+T W+T^* W^{-1},\qquad T=B_1/A,\quad A\mid T .
$$
Here $T$ is a Laurent polynomial with coefficients analytic through $q=0$ (divide after clearing monomials, using the nonvanishing extreme coefficients of $A$). It vanishes identically at $q=0$. On the real torus $A>0$ and $2|T|<1$.

## 1. The discriminant has to be square

Use the rational trace identity [trace.md, §2](trace.md) for $P$, $k=1$. Work with $q=m/n>0$ small, omitting finitely many exceptional primitive directions, which can all be removed by shrinking the interval. The contribution of the vertical roots to the **unweighted** sum of residues is zero, and to the weighted sum is the angular mean of $1/A$. Indeed their individual residues are exactly those of $dt/(t A)$ since $Q=1$ on them. For $1/A$ these exhaust the residues and the inside sum is the line mean, independent of the line since $m\ne0$.

If $1-4T T^*$ is nonsquare over $\mathbb C(Z)$, the quadratic in $W$ after clearing $W^{-1}$ is irreducible, primitive over the Laurent ring since the middle coefficient is one. Thus the remaining residues form just one factor sum, zero by the unweighted trace identity. This would imply
$$
 \langle 1/P\rangle=\langle 1/A\rangle ,
$$
impossible by strict convexity of $1/x$ and the $W$-mean defining $A$, since $T\ne0$. Hence the discriminant is square at every such rational direction. Its positive real square root $U$ on $|Z|=1$ is then a Laurent polynomial, by unique factorization. The degrees are uniformly bounded by those of the discriminant. The positive square root is jointly analytic on the real circle through $q=0$, so by continuity of its Fourier coefficients and density this holds for every small $q$:
$$
 U^2=1-4T T^*,\qquad U^*=U,\qquad U(0,Z)=1.
$$
At each small positive $q$ it is nonconstant, since $T T^*$ is nonzero and vanishes at the roots of $A$.

## 2. Intersections of two graphs

The remaining components are the two irreducible graphs
$$
 W_\pm(Z)=\frac{-1\pm U(Z)}{2T(Z)}
$$
in the algebraic torus, each with $W$ width one. For small positive $q$ the two inside fractions are unequal. In fact as the direction tends to $(0,1)$, one tends to one and the other to zero. To verify this, over $|Z|=1$ the plus graph has $|W_+|<1$ and the minus graph lies outside (allowing zero and infinity). They never lie on the unit circle. In a primitive equation $a(Z)W+b(Z)=0$ for either graph the coprime coefficients cannot vanish simultaneously. Thus the $W$ winding in (1) of trace.md, in this normalization, is 1 or 0 respectively. All the other exponents and winding numbers in (1) are uniformly bounded, by clearing the displayed denominators and cancelling common factors and by the argument principle. Hence the stated limits hold. We may again shrink past every exceptional direction from the bounded support.

By the two identities (2) of trace.md and the vertical contributions in §1, the **whole** residue sum over the plus graph is constant as a function of $z=Z^n W^{-m}$. On the graph this sum times $d\log z$ is the pushforward of
$$
 \eta=\frac{d\log Z}{A U},
$$
since $W\partial_W Q=1+2T W=U$ there. The plus graph has parameter $Z$. Over $z\in\mathbb C^*$ the only possible poles of $\eta$ occur at the roots of $U$. Indeed at $A=0$ the original $Q$ is 1 for finite nonzero $W$, and the toric boundary does not map to a finite nonzero value by the unique extreme terms. At $U=0$, both $T$ and $T^*$ are nonzero, so every root gives a point with $W=-1/(2T)\in\mathbb C^*$. Thus the residues
$$
 \alpha_i=\operatorname{Res}_{Z=Z_i}\frac{dZ}{Z A U},
 \qquad U(Z_i)=0 ,
$$
must sum to zero separately at each projected value $Z_i^n W_i^{-m}$. This remains true for multiple roots and ramified projections by integration around the value. No transversality hypothesis on these intersections is needed.

The distinct roots $Z_i$ can be numbered analytically on a small positive interval with convergent Laurent–Puiseux expansions at zero, by the local Puiseux theorem applied after clearing powers of $Z$. The values $W_i$ have the same property and the residues are analytic on the positive interval by contour integration. The [alignment lemma](trace.md) applies. In particular the residues must sum to zero separately for each group with the same leading monomial of $Z_i$ as $q\downarrow0$.

## 3. The first escaping scale

Write $U_j(q)$ for the coefficient of $Z^j$ in $U$. Take
$$
 \lambda=\min_{j>0,\ U_j\not\equiv0}
             \frac{\operatorname{ord}_0 U_j}{j}>0,\qquad
 V(\sigma)=\lim_{q\downarrow0}U(q,q^{-\lambda}\sigma).
$$
The function $V$ is a nonconstant polynomial with $V(0)=1$. Both this convergence and
$$
 q^{\lambda d} A(q,q^{-\lambda}\sigma)\longrightarrow
                 A_d(0)\sigma^d
$$
are locally uniform in $\mathbb C^*$. Every small fixed circle enclosing just one distinct root $\gamma$ of $V$ captures exactly one group of roots $Z_i\sim q^{-\lambda}\gamma$, counted with multiplicities. The sum of residues on this circle is zero by §2. Dividing by $q^{\lambda d}$ and passing to the limit forces
$$
 \operatorname{Res}_{\sigma=\gamma}
             \frac{d\sigma}{\sigma^{d+1} V(\sigma)}=0
             \qquad\text{at every root of }V.                     \tag{1}
$$
This is impossible. The residue at infinity is zero, hence so would be the residue at zero, giving a rational primitive by partial fractions. With $l=\deg V$ and $r>0$ distinct roots its total pole order would be $d+l-r$. At infinity it takes its finite limiting value to order $d+l$, greater than its degree. This contradicts (1) and finishes the proof. $\,\square$

**What the hypotheses do.** The central simple roots give the vertical factor. The fixed degree of the *mean* ensures these are all its roots, enabling strict Jensen and the pure monomial limit in §3. The single entering absolute $W$ frequency makes the remaining cover quadratic. With several frequencies the root fractions, graph structure and discriminant all need new arguments. The result is about exact equilibrium at all sufficiently close rational directions, and does not depend on fitting or excluding a finite list of shears.
