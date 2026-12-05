# No logarithmically regular polar divisor at nonzero $h_F$

**Evidence.** Exact rational identities and a valuation argument, internally checked. The new part is the varying-centre wall. X78's reductions 5(b) and C8 are ACCEPTED. No assumption on the dimension of the residue field or the ramification index enters the new part.

Let $t=1/k$ vanish at a divisorial valuation of a fixed-profile solution on the guarded chart, and let $D$ preserve its valuation ring and maximal ideal. Write $T^2=t, Z=Tz, \ell=Dk/k$. We may pass to the finite cover with $T$, which preserves log regularity in characteristic zero (adjoin a root of a unit and then a root of the uniformizer). Every valuation cutoff is differential since $D\pi/\pi$ is bounded. Rescale lengths by a complex square root of $h_F$ so the slope equation reads $Dx=1-x^2+\beta TZ$, with $\beta\ne0$. The inputs give $Z$ a unit and $x,\ell$ bounded. They exclude constant centre residue. Write $X=\bar x, B=\bar Z^2, L=\bar\ell, P=\overline{Dz/z}$, and $\partial$ for the residue derivation. Then $\partial X=1-X^2\ne0$, $\partial B=B(2P-L)$. In particular $X$ is transcendental over the constants of $\partial$. The thirteen necessary residues are obtained by retaining the generic leading Laurent coefficient *before* specialization to a particular residue. [Input raw-row generator](brief/vwall_faces.py), [face polynomials](brief/vwall_faces.txt), [referee's reductions](../X78/REVIEW.md).

## The open determinant chart

The two mixed equations $W_{11},W_{30}$ have determinant $-B(B-1)(B-4)$ in $u=\partial L, v=\partial P$. Where this is nonzero they give the vector field on the four residue variables. In $W_{31}$ use the derivatives of the two solved expressions for $u,v$. Introduce
$$
 b=B,\qquad l=L/X,\quad s=P/X,\quad a=1/X^2,\quad E=\partial/X .
$$
Thus $E b=b(2s-l)$, $Ea=-2a(a-1)$, and $El=u/X^2-l(a-1), Es=v/X^2-s(a-1)$. Dividing $W_{31}$ by $X^3$ gives two factors outside the guards,
$$
 F=-bl+bs+b+2l-4,\qquad G=G_0(b,l,s)+c(b)a,
$$
where $c(b)=2b(b-4)(2b^4-7b^3-14b^2+26b-4)$. These are the brief's $F,G_8$ in the new coordinates, up to a unit. The checker constructs the factors from the mixed equations. Its $H,p$ denote $a,s$. [Generator](wall_reduced.py).

First take $E b\ne0$. Then $b$ is transcendental over $\mathbb Q$ and the pivot $c(b)$ is a unit in the residue field.

* On $F=0$, eliminate $s$. Write the profile contribution to $C_3$ as $q(X)=\omega_F X^2+2\omega_G X+h_{FF}$. The remaining part of $C_3$ determines $f=q/X^2$ in $\mathbb Q(b,l,a)$. For a quantity $X^df$, differentiation in $X$ gives $X^{d-1}(df+Ef/(a-1))$, where $d$ in the parenthesis is the integer weight. Applying this rule for $d=2,1,0$ gives the necessary numerator $J$ of $q'''=0$, of degrees $(7,5,2)$ in $b,l,a$.
* On $G=0$, eliminate $a=-G_0/c$. Evaluate $EG$ after differentiating the full four-variable expression. Its necessary numerator $J$ has degrees $(12,3,3)$ in $b,l,s$. All further derivatives use the three-coordinate field restricted to the graph, as required along an invariant trajectory. This branch uses only the three mixed rows.

In either chart form $J_1,J_2$ by twice differentiating with the denominator-cleared field, successively removing only factors of known units. Compute $R_i=\operatorname{Res}_l(J,J_i)$. The two $R_i$ must vanish at the projected residue point. The table gives ordinary polynomial degrees and the final gcd after removal of guard factors.

| Chart | Degrees of $R_1,R_2$ in $(b,a)$ or $(b,s)$ | Degrees of stripped gcd |
|---|---|---|
| $F$ | $(83,15),(100,20)$ | $(0,0)$ |
| $G$ | $(110,12),(151,18)$ | $(11,0)$ |

Over $\mathbb Q(b)$ both final gcds are units in the remaining univariate ring. This gives a Bézout contradiction even if the other residues are algebraic over $b$. A constant multivariate gcd alone would not justify that conclusion in two unknowns. The stripped factors divide products of $b,b-1,b-4,a,a-1$, with the cleared numerators for the substituted $a$ and the pivot $c(b)$ on $G$. [Exact resultant checker](wall_resultants.py), [F transcript](F_Q.txt), [G transcript](G_Q.txt).

If $E b=0$, the element $b$ can belong to an enlarged constant field. Set $s=l/2$. Define $J$ as the numerator of $(2v-u)/X^2$ there. It vanishes by tangency. Take the $l$-resultants of $J$ with $EJ$ and with the reduced $W_{31}$. Every coefficient of $a$ in both resultants must vanish at $b$, since $Ea\ne0$ and $a$ is transcendental over the differential constants. The gcd of those coefficients is $32b^2(b-4)(b-1)^2$. This exhausts the determinant chart, including constant roots of $c(b)$. [Constant-amplitude transcript](constant_Q.txt).

## Exceptional amplitudes and profiles

For $B=1,4$, set $P=L/2$ in the raw faces and their jets. $W_{11}$ has a constant pivot for $u=\partial L$, respectively $3/2,9/2$. The resulting values of $u$ are
$$
 -(3L^2-9LX+10X^2-4)/2,\qquad -(3L^2-10LX+16X^2-8)/6 .
$$
In $\mathbb Q(X)[L]$ take the monic gcd of $W_{30},W_{31},H_{33},q'''$, differentiating the expression from $C_3$ for $q$. For a necessary reduced divisor $g$, both $g$ and $\partial g$ vanish in the residue field. Iterating this gcd test leaves $1$ at $B=1$ and $L-4X/3$ at $B=4$. Substituting the latter and its derivatives into all thirteen faces, the coefficients of every $X$-power must vanish. The resulting reduced profile ideal is
$$
 h_{FF}=h_{FFF}=3,\quad
 \omega_F=\omega_G=\ell_{FG}=h_{FFFF}=m_{FFG}=m_{FGG}=m_{GGG}=0,\quad
 \ell_{FF}=-\ell_{GG}=m_{FFF}/3 .
$$
Conversely those equalities kill every residue face on $B=4, L=4X/3, P=2X/3$. Denominators in $\mathbb Q(X)$ are legitimate at varying $X$. [Checker](wall_exceptional.py), [exact gcd and profile basis](exceptional.txt).

## The first transverse order excludes the survivor

Work in the actual valuation ring with $A=\bar Z=2$ or $-2$, and let $n=\ell-4x/3, v=Z-A$. Let $n_i=D^in, v_i=D^iv$ and $\mu=\min(\nu(T),\nu(n),\nu(v))>0$ with $\nu(0)=+\infty$. Each jet has valuation at least $\mu$. Modulo terms of valuation at least $2\mu$, the normalized rows and their derivatives are linear forms in $n_i,v_i,T$. Their coefficients are polynomials in the *actual* $x$. Terms of explicit $T$-degree at least two have valuation at least $2\mu$ after generic row normalization. A product of any two normals or their jets obeys the same estimate after any number of $D$-derivatives.

To reproduce the forms, on a base polynomial $g(x)$ use $Dg=(1-x^2)g'+\beta ATg'\pmod{2\mu}$, where the notation means modulo the indicated valuation cutoff. On the linear terms use $D n_i=n_{i+1},D v_i=v_{i+1},DT=-(2x/3)T$ to this precision. These rules incorporate the explicit slope forcing even when differentiating the baseline $4x/3$. The coefficient ring at the special profile contains $m=m_{FFF}$. For the chosen rows it suffices to add one column $m\beta T$ alongside $\beta T$.

Take rows $C_3,DC_3,W_{11},DW_{11},W_{30},DW_{30},W_{31},H_{30},DH_{30}$, with each derivative applied to the normalized row. In columns $n_0,n_1,n_2,v_0,v_1,v_2,v_3,\beta T,m\beta T$ the determinant polynomial in $x$ takes the value $-4940587520/9$ at $x=2$ for either sign of $A$. Hence its value at the transcendental $X$ is nonzero and its value at $x$ is a unit. The specialization tests a polynomial minor only. The adjugate now puts every column, including $n,v,\beta T$, in the cutoff $2\mu$, contradicting the defining minimum. This directly handles fractional orders, derivations on a larger residue field and the free profile $m$. [Raw-row linearization](wall_normal.py), [two exact minors](normal.txt).

The wall therefore gives no log-regular prime at $h_F\ne0$. The irregular branches of (T) remain independent questions.

## Replay

Run the following from the repository root, in order. The first command regenerates the supplied thirteen-face file from the raw polarized rows.

~~~sh
swarm/sw run X83 swarm/X83/brief/vwall_faces.py
swarm/sw run X83 swarm/X83/wall_reduced.py F
swarm/sw run X83 swarm/X83/wall_reduced.py G
swarm/sw run X83 swarm/X83/wall_reduced.py constant
swarm/sw run X83 swarm/X83/wall_exceptional.py
swarm/sw run X83 swarm/X83/wall_normal.py
~~~
