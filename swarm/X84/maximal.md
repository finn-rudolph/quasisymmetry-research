# Exclusion of the common centre wall

**Exact identities and written deduction, internally checked.** On the generic position divisor of a fixed-profile threefold, the case $m=p=1$ is impossible. This holds for every complex profile. Use X78's necessary $\omega_F=4,\ \ell_{FG}=-2\omega_G$ on this wall. The local hypotheses used here are that $c,d$ have algebraically independent residues, the residue field has transcendence degree two over the complex ground field, $x$ has pole order one relative to $t$, and $D/x$ preserves the valuation and induces the position jets. The generic-position setup gives the last property in local coordinates $t^{1/e},c,d$. [Preceding reduction](../X78/irregular_position.md).

Write $E=\overline{D/x}$, $r=\overline{tx}$, $R=1/r$. In this proof $c,d$ denote residues. The slope and curvature equations give $Dx/x^2\to-1$, $Dt/(tx)\to-2$, hence $ER=3R$. The residue of $D^j c/x^j$ is the falling factorial $E(E-1)\cdots(E-j+1)c$, and likewise for $d$. Put
$$
 s=c+d,\quad y=c-d,\quad q=cd,\quad M=(Ec)(Ed),\quad J=dEc-cEd,\quad
 H=h_F\omega_G,\quad K=h_F(\ell_{GG}+\omega_G^2)+\ell_{FF}+4.
$$

## Four linear differential identities

On a product $cd$, let $a$ act on its first factor and $b$ on its second by $E$. Set $w=a+b,\ P=ab$. A symmetric polynomial in $a,b$ acts as a polynomial in $w,P$ on $q$. In particular $w$ is ordinary $E$ and $Pq=M$. In the antisymmetric row first factor out $a-b$, so the remaining bilinear symbol acts on $J$. For the single-position column $w$ acts on $Rs$, or on $Ry$ in the trace. This accounts for the shift by three when a raw position derivative is moved inside $R$. Each row of the table has sum zero.

| Row | Bilinear symbol | Single-position symbol | Profile term |
|---|---|---|---|
| $C_3$ | $4w(2w-1)$ | $-w$ | $-2HR$ |
| $H_{30}$ | $-8(w-3)(2w-7)(w^2-2w-2P)/3$ | $2(w-3)(w^2-10w+22)/3$ | $-4KR^2$ |
| $W_{31}$ | $4(w-5)(2w-13)(w^3-5w^2+6w+(14-4w)P)$ | $-(w-8)(w-6)(w-5)(w-3)$ | 0 |
| $W_{11}$ | $8(w-2)(2w-7)$ on $J$ | $-2(w-5)(w-3)$ on $Ry$ | $4\beta(\ell_{GG}+\omega_G^2)R$ |

To obtain this table, substitute the two fixed profiles into the exact Frenet differential polynomials and take terms of minimum $t$-weight with $x$ and the first position derivatives of weight $-1$. Replace the rescaled $j$-th derivative by the falling factorial above. The pure $cc,dd$ terms cancel identically. Divide by the common power $r^2,r^4,r^5,r^3$, respectively. The scripts check the cancellation, both mixed assignments, the single-position column and the identities used below. [Raw layers](maximal.py), [Euler symbols](maximal_euler.py), [certificate](maximal_certificate.py), [transcript](maximal_certificate.txt).

Multiply the first three rows by the following polynomials in $w=E$ and add:
$$
 2(w-5)(w-4)(w-3)(w-2)(2w-13),\quad
 3(w-5)(2w-13)(2w-1),\quad
 2(w-3)(2w-1).
$$
The whole bilinear part cancels. For $S=Rs$ and $f(w)=4w^3-45w^2+132w-71$, the result is
$$
 -4(E-5)(E-3)f(E)S+132KR^2=0. \tag{1}
$$
Thus $S$ decomposes into eigenspaces of weights $3,5$, the roots of $f$, and a forced term $-11KR^2/35$ of weight 6. This follows from the polynomial projectors for a square-free constant-coefficient annihilator. The $C_3$ equation gives $q$ from those components, plus free weights $0,1/2$.

## Excluding the nonrational modes

The cubic $f$ is irreducible over $\mathbb Q$. For two distinct roots $\lambda,\lambda'$, the numbers $1,\lambda,\lambda'$ are rationally independent. Indeed a rational affine map taking one conjugate to the other must return to the first after three iterations, using a three-cycle of the transitive cubic Galois group. A rational multiplier of order dividing three is one and the translation must then vanish. Nonzero eigenfunctions of rationally independent weights are algebraically independent over the differential constants, by applying polynomial projectors to a putative polynomial relation between their monomials. The residue field has transcendence degree two and already contains $R$, so at most one cubic mode occurs.

Adjoin $T^6=R$, giving $ET=T/2$, and denote the extended differential constant field by $k_0$. If the mode at $\lambda$ occurs, write its contribution to $s$ as $Z$. Then $EZ=(\lambda-3)Z$, and $T,Z$ are independent over $k_0$. In the rational field $k_0(T,Z)$, $s=Z+s_{\rm rat}(T)$ and $q=RZ/[4(2\lambda-1)]+q_{\rm rat}(T)$ by $C_3$. The rational-weight eigenfunctions here are constant multiples of powers of $T$. The two roots $c,d$ of $z^2-sz+q$ have Laurent expansions at $Z=\infty$ with leading terms $Z$ and $R/[4(2\lambda-1)]$. The derivative acts coefficientwise with $EZ=(\lambda-3)Z$, so the leading logarithmic rates are $\lambda-3,3$. The trace at order $RZ$, after multiplying by $4(2\lambda-1)$ and choosing either order of the roots, requires
$$
 8(\lambda-2)(2\lambda-7)(\lambda-6)
 -8(2\lambda-1)(\lambda-5)(\lambda-3)
 =-24(2\lambda^2-14\lambda+23)=0 .
$$
This is coprime to $f$. The choice of the other root for $c$ reverses both nonzero terms.

## Rational modes and the trace

It follows that, for $A,B,D,F\in k_0$, $C=-11K/35$,
$$
 s=A+BT^4+CT^6,\qquad
 q=F+DT+(A/20+H/30)T^6+BT^{10}/36+CT^{12}/44 .
$$
Use $H_{30}$ to solve for $M$. Its coefficient operator is $16(E-3)(2E-7)/3$, with two free homogeneous modes. For $G,I\in k_0$ this gives
$$
 M= -3DT/8+GT^6+IT^7+BT^{10}/3+9CT^{12}/55 .
$$
Substitution checks the particular solution even at the two homogeneous weights. Since $T$ varies, the identity
$$
 M(s^2-4q)=s(Es)(Eq)-q(Es)^2-(Eq)^2
$$
holds coefficientwise in $T$. The coefficients of $T^2,T^{24},T^{20}$ on subtracting the right side are $7D^2/4,\ -9C^2(11C-1)/2420,\ B^2(20484C-1265)/71280$. Consequently $D=B=0$ and $C\in\{0,1/11\}$.

Now $\Delta=y^2=s^2-4q=\Delta_0+\Delta_1R$, because $C^2-C/11=0$. The identity $4M=(Es)^2-(E\Delta)^2/(4\Delta)$ prohibits a simple zero of $\Delta$ at any finite nonzero $T$, since $M$ is a polynomial and $ET=T/2$. Also $\Delta\ne0$ by independence of $c,d$. If $\Delta_1\ne0$, this forces $\Delta_0=0$, $Ey=3y/2$. In that case $J=3Ay/4-3CRy/4$. The trace's $Ry$ coefficient is $3/2-30C$, nonzero at both allowed values of $C$. Its other terms have weights $3/2,3$, distinct from $9/2$. This gives a contradiction. Thus $Ey=0$. If $C=0$, then $\Delta_1=0$ gives $A=-2H/3$, so $c+d$ is a fixed complex scalar. If $C=1/11$, then $J=-3CRy/2$ and the trace gives $12Cy+4\beta(\ell_{GG}+\omega_G^2)=0$. Then $c-d$ is a fixed complex scalar. Both contradict the generic position hypothesis. This closes $m=p=1$.

Reproduce with the following command. No finite-field computation or bound on a ramification denominator enters this exclusion.

    swarm/sw run X84 swarm/X84/maximal_certificate.py
