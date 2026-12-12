# Referee extension for a separate check

**CLAIM (referee's addition).** For the entire parameter range and open charts of [X146](../result.md), the ambient three-form
$$
 dF\wedge d(BF)\wedge d(B^2F),\qquad B^2F=B(BF),
$$
is nonzero on a dense open set. In particular there is no weak symmetry on any nonempty open subset, even locally without prescribed tori. Indeed a nonvanishing field commuting with $B$ and killing $F$ would annihilate all three rows there, as in [L4 Lemma 1](../../L4/lemma1_test_structure.md), graph 3d5d4760. This statement concerns open sets only. A determinant can vanish on a particular surface.

Use the actual section $\tau=0$, with its two independent variables $u,v$, allowing complex continuation. Write $Y=B/F$, $\ell=YF/F$, $T=Y^2F/F$, $U=Y^3F/F$. It suffices to show
$$
 \Omega=(dF/F)\wedge d\ell\wedge dT
$$
is nonzero somewhere. Indeed $BF=F^2\ell$, $B^2F=F^3(T+\ell^2)$. All entries evaluated in the two section directions and $Y$ are meromorphic in $u,v$ by [lift (8)](../lift.md). If $\Omega$ vanished on some open volume, real analyticity in the connected chart would give zero on the whole real section, hence a meromorphic identity.

## Choosing two poles

At the following points both profiles have simple poles in their own variables with equal nonzero residues,
$$
 x_*=\pm K+iK',\qquad y_*=\pm K
$$
with the same sign. We need $P,E$ finite and $D_*\ne0$. For paraboloids take plus. Both $u_*\pm v_*$ have positive real part and imaginary part $\pi/(2N_f)$, so neither hyperbolic cosine is real. Also $P_*\ne0$.

For ellipsoids put $B_0=K/(2\kappa)$. The arguments $R_*,S_*$ have common imaginary part $K_t/(2N_f)$ and real parts $R_0\pm B_0,S_0$. By the strip calculation of [sections §3](../sections.md), $\nu_*\ne\mu$ and the only possible failure for $\lambda_*$ is at real part $K_g$ modulo $2K_g$. The two choices cannot both give that real part, since then $R_0$ would be a multiple of $K_g$. Thus $D_*\ne0$ for one choice. Even if $P_*=0$, we have $E_*\ne0$ and $(P_u,P_v)_*\ne(0,0)$ because $\lambda_R\ne0$ in the strip.

## The section determinant

Use $t=1/p$, $r=q/p$ at generic finite $r\ne0,-1$. Put $a_0=k\kappa$, $A=(1+r)/t$, $h=E/P$. The inverse branches have $u=u_*+c t+O(t^2)$, $v=v_*+c t/r+O(t^2)$ for the common residue $c=\pm1/a_0$. Set $j=0$ if $P_*\ne0$ and $j=1$ otherwise. In the second case
$$
 h=t^{-1} h_{-1}(r)+O(1),\qquad
 h_{-1}(r)=E_*/[c(P_{u*}+P_{v*}/r)] .
$$
In either case $h,\partial_\zeta h=O(t^{-j})$. The coefficients of $D(0)/D(w)$ along the field line, in the physical displacement $w$ in $\zeta$, satisfy $C_1=O(1)$, $C_2,C_3=O(t^{-1-j})$. In fact the first transverse derivative vanishes at the section, and the next two are $O(t^{-1-j})$ by the ODE at the beginning of [lift §3](../lift.md). The derivatives of $D$ itself as a metric function stay bounded. This estimate also covers the singular ratio $E/P$.

Substitution in (8), with $\dot p\sim -p^2/c$ and $\dot q\sim-q^2/c$, gives
$$
 \ell=O(t),\qquad U=O(t^{1-j}),\qquad T=t^{-j}f(r)+O(t^{1-j}),
 \quad
 f(r)=
 \begin{cases}
 -4a_0^2 r(1+r^2+2h_*r)/(1+r)^4 & j=0,\\
 -8a_0^2 h_{-1}(r) r^2/(1+r)^4 & j=1 .
 \end{cases}
$$
These are Laurent expansions locally at generic $r$. In each case $f/(1+r)^j$ is nonconstant, being a nonzero rational function tending to zero at $r=0$.

In columns $(\partial_t,\partial_r,Y)$ the last column of $\Omega$'s determinant is $(\ell,T-\ell^2,U-\ell T)$. Since $F=A^2/D$, the minor from the first and third rows in the first two columns has leading term
$$
 -2t^{-1-j}\left(f'-\frac{jf}{1+r}\right).
$$
Its coefficient is generically nonzero. Multiplication by $T-\ell^2$ gives order $-1-2j$. The other two contributions are $O(t^{1-j})$ since $\ell_t=O(1)$ and $\ell_r=O(t)$. This disproves the identity for every phase, including reflections, with no condition on the period ratios.
