# Unforced supercritical conics and the intermediate critical face

**Exact algebra and written deductions, internally checked.** Take a generic position prime with independent residues $c,d$ and $v(t)=1$. Write $e_0=t^p$ on a tame extension and $\partial=\overline{e_0D}$. With $m=-v(x)<p$, $\overline{e_0Dt/t}=0$. Thus the scaled position jets have residues $\partial^jc,\partial^jd$. When $X=\overline{t^mx}$ is used below for a positive centre pole, $\partial X=0$ by the slope equation. All profiles are complex constants.

## The common part of the two conics

On the first unforced conic let $u=\partial c/c$ and $S=\partial(cd)/(cd)$. The plane field gives $\partial u=0,\ \partial S=-S^2$. On the second conic exchange $c,d$. Their common part has $S=0,\ u\ne0$ and $\partial c=uc,\ \partial d=-ud$. [Plane field and previous reduction](../X78/irregular_position.md).

Use the exact differential consequence in [jet_combinations.py](jet_combinations.py) denoted by “euler”. Here is its construction. In the three-row Euler syzygy of [the maximal-centre proof](maximal.md), replace a monic list of factors $w-\rho_0,\ldots,w-\rho_{k-1}$ acting on a row by the successive operators $D+(2i+j+\ell-\rho_\ell)x$ for $\ell=0,\ldots,k-1$. For $C_3,H_{30},W_{31}$ respectively take $(i,j)=(1,2),(2,4),(2,5)$, roots $(5,4,3,2,13/2),(5,13/2,1/2),(3,1/2)$, and external multipliers $4t,12,4$. This is an exact consequence since each original row vanishes. In applying the operators use the actual $Dt,Dx$ and unrestricted profiles. The construction selects the combination cancelling the leading bilinear jets.

A monomial $t^i x^a$ with total position-derivative index $j$ has weight $i-am-jp$. For $p>1$, $\delta=p-m>0$, on the unforced regimes only the lower of $1-m-5p$ and $2-6p$ contributes, with both terms at equality. For $\omega_F\ne4$ the support check uses $\delta\ge1/2$ and for $\omega_F=4$ just $\delta>0$. This includes bounded or vanishing centres; for $x=0$ identically drop the centre term. On the common conic the two forms evaluate, in that order, to
$$
 -16Xu^5(c-d),\qquad -256cd\,u^6(c+d).
$$
The first can lead only at a positive centre pole. Each separately is nonzero. At $\delta=1$ their sum would require $(X+16cdu)c+(-X+16cdu)d=0$. All three of $X,cd,u$ are $\partial$-constants and $c,d$ have opposite nonzero eigenvalues. Both coefficients would have to vanish. This excludes the common part. [Cone and coefficient certificate](conic_certificate.py), [output](conic_certificate.txt).

## Smooth conic with two moving positions

Work first on the component $\partial u=0$ where $uS\ne0$. Use the indeterminate $e$ as a *constant* for differentiating raw rows and jets, then substitute $e=t^p$. This computes $e^jD^j$, avoiding derivatives of the chosen scale. Set
$$
 T=t,\quad L=e/t,\quad A=ex,\quad F=(4-\omega_F)A^2/T,\quad
 u=eDc/c,\quad S=eDc/c+eDd/d,\quad n=e^2D^2c/c-u^2.
$$
The conic has $\bar n=0$. In the unforced regimes $L,A,F$ all tend to zero, including $F=0$ when $\omega_F=4$. In this paragraph unbarred $c,d,u,S$ in coefficients denote the actual bounded coordinates. Let $\mu$ be the minimum of the values of $n,L,A,F$; $L$ is nonzero.

Normalize an original monomial $t^i x^a$ of total jet order $j$ in a row with pure leading order $t^{i_0}/e^{j_0}$ by multiplying by $e^{j_0}/t^{i_0}$. Its scalar coefficient becomes $T^{i-i_0+j_0-a-j} L^{j_0-a-j} A^a$. With the two solving rows $C_3,W_{11}$ and the three output rows $W_{30},W_{31},H_{41}$, the only negative $T$ power is exactly $F$ in $C_3$. For $H_{30}$ the additional term is a profile constant times $LA^3/T$. We use $H_{30}$ only at $\omega_F\ne4$, when this is a constant multiple of $LAF$ and has higher valuation. Every positive $T$ power comes with another small factor. These are verified support inequalities in the complete original rows. The formal derivative $eD$ on the chart sends $T$ to $2T(TL(c+d)-A)$, $L$ to $2L(A-TL(c+d))$, and $A$ to $-A^2+(TL)^2(h_F+2\beta T(c-d)-\beta^2T^2)$. In particular $eD F=-2TL(c+d)F+2(4-\omega_F)A T L^2(h_F+2\beta T(c-d)-\beta^2T^2)$. The two solving rows determine the frozen derivatives of $S,n$ using units $8cd,32cd$. Direct substitution in both rows gives zero to the computed order. Equivalently the original equations solve successively for $e^2D^2d$ and $e^3D^3c$ with those unit pivots in the chosen coordinates. All remainders therefore have strictly larger value than $\mu$, including at fractional ramification. [Row rescaling](fast_chart.py), [truncated field and rows](fast_normal.py).

In the four columns $(n,L,A,F)$ the first column of $W_{31}$ is $-192cdS^3$. Eliminate it by taking the cross-products with that row. The remaining three columns in $H_{30},W_{30},H_{41}$ are
$$
 \begin{pmatrix}
 (256/3)cd^2u^2S^4 &8192c^2d^2u^2S^4&256cdu^2S^3\\
 768cd^2u^3S^4&24576c^2d^2u^3S^4&1536cdu^3S^3\\
 -192cd^2u^3S^5&0&0
 \end{pmatrix}.
$$
The last row pivots on $L$ and the upper right two-by-two minor is $6291456c^3d^3u^5S^7$. At $\omega_F=4$ just $W_{31},W_{30},H_{41}$ pivot on $n,A,L$, with $F=0$. In each case the unit minors put every small column in valuation strictly greater than $\mu$, a contradiction. Exchanging the two position jets interchanges the conics. At this order the radial and symmetric equations are unchanged and the antisymmetric ones change sign: the only profile contribution retained is $F$, symmetric in the positions. The reflected test is therefore identical. [Exact minors](conic_certificate.txt).

Thus an unforced supercritical prime must have one position stationary under $\partial$ and the other affine: on the first conic $u=0,\ \partial^2d=0,\ \partial d\ne0$, and the second interchanges $c,d$.

## Both positions are affine at the intermediate critical node

Let $p=1,\ 0<m<1$. The same exact Euler combination has sole initial monomial $-16X\,\partial^5(c+d)$ throughout this interval. For each other monomial the certificate verifies the affine weight comparison at $m=0,1$, with strict inequality at one endpoint. Thus $\partial^5s=0$ with $s=c+d$. Write $y=c-d,\ q=cd,\ J=d\partial c-c\partial d,\ M=(\partial c)(\partial d)$. Put $F=\overline{(4-\omega_F)t x^2}$. This is zero unless $2m=1$, in which case it is a $\partial$-constant. The case $2m>1$ forces $\omega_F=4$ in $C_3$. The critical forms of $C_3,W_{11},W_{31}$ now give
$$
 8q''=s'-F,\qquad 8J''=y'',\qquad
 8q^{(5)}-32M'''-s^{(4)}=0 .
$$
Primes here mean $\partial$. These formulas follow by setting $L=1,A=T=0$ after retaining the $F$ term in the preceding rescaling; they use none of the higher-profile radial rows. Consequently $M'''=0$.

The derivative is nonzero on at least one of $c,d$, since the centre is strictly slower than $p$. Thus $s,q$ cannot both be differential constants. Their sufficiently high derivatives vanish, so one of their derivatives, after division by its constant nonzero derivative, supplies $\ell$ with $\partial\ell=1$. Writing $k_0$ for the differential constant field, $s,q,M$ are polynomials in $\ell$ over $k_0$. This follows by repeated subtraction of the leading constant multiple of $\ell^j$. From the trace, $J-y/8=b_0+b_1\ell$. Since $Jy=2qs'-sq'$, a nonzero $b_0+b_1\ell$ makes $y$ rational and hence polynomial (its square is polynomial).

If $b_0+b_1\ell=0$ and $\deg s=k\ge2$, compare the highest term in $2qs'-sq'=(s^2-4q)/8$. Since $q'=s/8-F\ell/8+\mathrm{const}$, the two coefficients relative to the leading coefficient of $s^2$ are $(k-1)/(8(k+1))$ and $1/8$, impossible. If $\deg s\le1$ (including constant or zero), $q$ has degree at most two. The polynomial $\Delta=s^2-4q$ has no simple root because $4M=(s')^2-(\Delta')^2/(4\Delta)$. Therefore $\Delta$ is a square up to a constant in an algebraic extension of $k_0$. We have obtained polynomial $c,d$ in all surviving cases.

If $\deg s=k\ge2$, then $\deg q=k+1$. The higher-degree position must have degree $k$ and the other degree one: equal degrees cancelling in the sum would give degree of the product greater than $k+1$. If $c$ is the higher-degree one and $d=v\ell+d_0$, comparison in $8q''=s'-F$ gives $8(k+1)v=1$. The leading term in $J-y/8=b_0+b_1\ell$ requires $8(k-1)v=1$. Exchanging the positions negates both $J,y$. Hence $k\le1$. With $\deg q\le2$ both positions have degree at most one, also when the highest powers in the sum cancel. The surviving affine rates $U=\partial c,\ V=\partial d$ are differential constants, not both zero, with $16UV=U+V-F$. At $F=0$ both are nonzero.

The same critical argument works when there is only one varying position residue and the scaled derivation is logarithmically regular with bounded unit positions and the specified speeds. Independence of $c,d$ was used for the unforced crossing above.

The [moment certificate](kinematic_certificate.py) checks these four leading scalar identities by exact ordinary-jet differentiation and checks the Euler coefficient, including its sign. [Output](kinematic_certificate.txt).
