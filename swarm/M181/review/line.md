# Can the primitive line change?

**Referee CLAIM for separate review.** I propose a negative answer at $j=\infty$. This is new work going beyond M181. It is logically separate from [return.md](return.md), which assumes a common line. It uses the **first-derivative** argument in [shells.md](shells.md#a-closed-family-and-its-return-angle). There are two high-frequency estimates. A larger polynomial treats every case with $J_c$ nontrivial on the join, including a proposed outer generator parallel to $B$ there. A separate estimate treats $J_c$ identically zero there.

## Keep the inner period generator

Use the setting of [M181](../proof.md#L7). In smooth joint angles across the join let $Z$ be the **inner** primitive translation on the entire collar, so $Z=R$ on the known side. Write $L_B=|B|^2$, $Y=B/L_B$, $\alpha_B=B^\flat$. Suppose the outer primitive translation $K_+$ is independent of $Z$. Use $B\times Z=\nabla\Psi$ as before. This is regular on a collar by nonzero phase speed on the inner side at the isodynamic join. $A=B\cdot Z$ and $p$ are flux functions. By the period coframe, $Y,Z$ are independent commuting translations and
$$
 K_+=a(\Psi) Z+d_0(\Psi)Y,\qquad d_0\ne0 .
$$
Indeed $d_0$ is nonzero even at the join since these are two different primitive lines in the same marking. The vanishing of $a$ is precisely alignment of $Y$ and $K_+$. If $a(0)=0$ then $a$ has a simple zero by the nonzero derivative of the period slope in [shells.md](shells.md). Here $0$ denotes joining flux. In either case $|a|\gtrsim|\Psi|$ after shrinking. On the outer side $\mathcal L_{K_+}\alpha_B=0$ since its normal coefficient is transported, irrational tori are dense and the action average vanishes. This uses no division by $a$ on the join.

Let $\sigma=Z\log L_B$, $\mathcal L_Z\alpha_B=-h\,d\Psi$. The latter is normal because $\alpha_B$ is closed on leaves and $\alpha_B(Z)$ is constant on each. These are the **new** $h,\sigma$ for this argument. They vanish on the known side. With $v=Z-R$,
$$
 \operatorname{div}v=-\sigma,\qquad
 (\mathcal L_v g)(B,\cdot)=-h\,d\Psi-\sigma\alpha_B,\qquad
 Bh=p'\sigma,\qquad K_+\sigma=0 .                           \tag{1}
$$
Indeed $Z$ preserves $L_B$ times volume, $[Z,B]=\sigma B$, and applying $\mathcal L_B$ to $\mathcal L_Z\alpha_B$ gives $d(\sigma L_B)-\sigma d(p+L_B)-L_B d\sigma=-\sigma dp$. The final equation uses $[K_+,Z]=0$ and $K_+L_B=0$ on the outer side. Also $\mathcal L_Y\alpha_B=dp/L_B$, so
$$
 a h=A a'+d_0'+d_0p'/L_B,\qquad a Z h=-d_0p'\sigma/L_B.      \tag{2}
$$
The primed profiles are differentiated in $\Psi$.

Use X155's $\psi=\langle\Psi\rangle_R$, $B_*$, coordinates, slab $D_\epsilon$ and $F_\epsilon=\sup|v|$ there. Orient $\xi=\pm\psi$ to be positive on the unknown side. The slab lies on that side since the two regular labels vanish on the same torus with the same differential there. All estimates below use [the error convention](continuation.md#from-the-actual-solution-to-the-reference), also on each smaller slab. The $v,\Psi-\psi,B-B_*$ and mean estimates only need the period of $Z$, tangency, the pairing and the cross product formula. Now $\sigma=-\operatorname{div}v$ and the normal contraction of (1) bound $\sigma,h$ by $O_{C^j}(F_\epsilon^{1-\tau})$. Since $Z,K_+$ are uniformly independent and $K_+L_B=0$, the tangential strength gradient on the actual leaves obeys that bound as well. It follows by comparing the projections, fields and first derivatives that
$$
 H=\rho\,T|B_*|^2/(2b^2)=O_{C^j}(F_\epsilon^{1-\tau})      \tag{3}
$$
for every fixed $j,\tau>0$. This is a major difference from the common-line case. A product of $H$ or its derivatives with any linear unknown or derivative is a quadratic error.

## Modified linear rows

Use [X155 (12)–(17)](../../X155/determinant.md), including its symbol $c=-1/(b\rho)$, with
$$
 C=\frac{a(\psi)|B_*|^2}{d_0(\psi)b},\quad
 Q=-\frac{1+\eta}{2},\quad f=c(1+\eta),\quad
 J_c=X(\omega+C)-\ell k(\omega+C).
$$
Equality below allows differentiated quadratic errors. By (1)–(2),
$$
 P\sigma=-C D\sigma,\qquad Ph=(p'/b)\sigma,\qquad
 a D h=-(d_0 p'/|B_*|^2)\sigma .
$$
In the last equation $a$ and the other profiles are evaluated at $\psi$ before any division. The changes to the right sides of $Py,Pu,Xy,Xd$ in (12), in order, are
$$
 Q\sigma,\quad -\omega\sigma,\quad 0,\quad f\sigma/2.
$$
In fact the $TD$ contraction gives the extra $-\omega\sigma$ in $Tu$ and the $TT$ equation gives $(\eta-1)\sigma/2$ in $T(v\cdot T)$. Use the modified trace to obtain $Xd$. Commuting as in X155 changes the $Pe,Xe,Ps$ rows by
$$
 \frac Qc X\sigma+O_0\sigma,\qquad
 -f(\omega+C/2)D\sigma+O_0\sigma,\qquad
 -\omega X\sigma+O_1\sigma,                                  \tag{4}
$$
where $O_i$ denotes a polynomial of degree at most $i$ in $D$ with smooth invariant coefficients. The homogeneous part is unchanged. Thus in the constraint $X(Pe)-P(Xe)-\ell kPe-mDe$ the additional terms are
$$
 \frac Qc\big(X^2\sigma+g_c D^2\sigma\big)+O_0 X\sigma+O_1\sigma,
 \qquad g_c=c^2\big(\rho^{-2}+(\omega+C)^2\big).             \tag{5}
$$
For the second-order angular term use $-fB_0Q-f(\omega+C/2)C$ with $B_0=-\rho^{-2}$. [change.py](change.py) verifies (4)–(5) by changing the sources in the independent X155 Gram solve, [record](change.txt). In the homogeneous constraint drop $Hw$ by (3). The six unscaled coordinates $y,d,u,e,s,h$ together with $\sigma,X\sigma,X^2\sigma$ form a closed meridional system with a constraint. In particular
$$
 P X\sigma=-D(C X\sigma+J_c\sigma),\qquad
 P X^2\sigma=-D(C X^2\sigma+2J_c X\sigma+(XJ_c-\ell k J_c)\sigma).
 \tag{6}
$$
There are no inverses of $a$ in these nine transport equations or in the constraint.

## Fixed nonzero modes, including the simple resonance

Fix $D=in\ne0$. On one meridian let $Y_0$ be the supremum of $|y|+|d|+|e|+|Pe|+|\sigma|$. Use error size $E_\xi=C_\tau F_\xi^{2-\tau}$ on the slab ending there. The $Pe$ equation is
$$
 (inJ+c_u)u+(Q/c)X\sigma=O(Y_0+E_\xi),                       \tag{7}
$$
since $H(h+A s_0)$ is negligible. The $Pu$ and $PX\sigma$ equations express $u,X\sigma$ as constant amplitudes times
$$
 E_0=\exp\int(p_u-in\omega)\,dl,\qquad E_1=\exp\int -in(\omega+C)\,dl
$$
up to $O(Y_0+E_\xi)$ on a fundamental arc. All moduli are uniformly bounded above and below. Divide (7) by $(Q/c)E_1$.

In the joining jets $p_u=2g$, $Jc/Q=2(p'+\Phi'/2)/b^2$, and $c_u=0$. For the last equality, the $u$ coefficient in $Xy$ is $j_u=XL+\ell kL=(A'\Phi+A p')/b^3$ by (22). The undifferentiated $u$ coefficient in $Xd$ vanishes. Since $\chi$ vanishes to all orders, $c c_u=(\alpha-p_u)j_u-Tj_u=-3g j_u-Tj_u=0$ in those jets. Thus the coefficient of the first constant amplitude after division is, up to an error flat in $\xi$ uniformly on the arc,
$$
 i n\,\frac{2(p'+\Phi'/2)}{b(\xi,0)^2}
       \exp\left(in\int C\,dl\right).                         \tag{8}
$$
Here $\Phi$ is any smooth realization of the strength profile jets, for example the strength squared along one transverse reference curve. The prefactor stays away from zero. If $a(0)\ne0$ choose two close fixed arc points on which the phase factors differ at the join. If $a(0)=0$, then $C$ vanishes simply with first derivative of fixed strict sign, so the difference is bounded below by $c_n\xi$. This separates the two amplitudes. By (2) and (7) in both cases,
$$
 \sup_l (|u|+|X\sigma|+|h|)\lesssim_n \xi^{-1}(Y_0+E_\xi).
$$
The transverse rows for $y,d,e,Pe,\sigma$ involve only these and the five fields in $Y_0$. In $X(Pe)$ use $P(Xe)+\ell kPe+mDe$ and retain $Pe$ as a field. The integral inequality is therefore
$$
 Y_0(\xi)\le C_n\int_0^\xi (Y_0(t)+E_t)\,dt/t .
$$
For any $M>C_n+2$, $E_t\le C_M t^M F_\xi^{3/2}$ for $t\le\xi$ by flatness, with $\tau<1/2$. Take the supremum of $Y_0(t)/t^M$ over $0<t\le\xi$ (finite by flatness) and absorb $C_n/M$. This proves $o(F_\epsilon)$ uniformly on the slab for each fixed nonzero mode of $v$.

## Geometry of the outer phase on the join

Use $x=\rho^2$, $G^2=x\Phi-A^2$, $\zeta=a\Phi/d_0$. The joining jets satisfy
$$
 C=\zeta/b,\quad \omega+C=(A+\zeta x)/(\rho G),\quad
 g_c=\frac{\Phi+2A\zeta+\zeta^2x}{(x\Phi-A^2)^2}
     =\frac{\zeta^2}{\Phi G^2}+\frac{(\Phi+A\zeta)^2}{\Phi G^4}.
$$
Thus $g_c$ is strictly decreasing in $x$ for every $\zeta$. Moreover $J_c$ has **zero integral** on the joining meridian. Indeed on the known side the outer period translation extended in the same marking has direction $T+(\omega+C)D$ since there $Z=R$ and $B=B_*$. Its advance $\oint(\omega+C)\,dl$ is a fixed rational multiple of $2\pi$ by its homology and nonzero poloidal component. Differentiate, using $\partial_\psi dl=-\ell k\,dl$, and take the joining limit.

On the join $J_c$ is analytic and depends only on $x$ on both halves of the meridian. To check this use $U_0=K_{\rm sc}-xP_0/2$ for the numerator from [shells.md](shells.md), with $P_0=p'+\Phi'/2$ and $K_{\rm sc}$ the scalar first integral. Then
$$
 Xx=2xU_0/G^2,\quad k/G=A^2 U_0/G^4+xP_0/G^2,\quad
 J_c=X[(A+\zeta x)/(\rho G)]-(k/G)(A+\zeta x)/(\rho G).
$$
In particular if $a(0)=0$ then $\zeta=0$, $\zeta'\ne0$ and
$$
 \rho G J_c=A'+\zeta' x-A\left[\frac{2x\Phi U_0}{G^4}+
             \frac{x(P_0+\Phi'/2)-(A^2)'/2}{G^2}\right].
$$
This rational function cannot vanish on an interval since it grows as $\zeta' x$ at infinity.

Consequently either $J_c$ vanishes identically on the join (possible here only if $C$ is separated from zero), or it has a zero **inside a monotone-radius arc**, by reflection and its zero integral. In the latter case
$$
 W_c=J_c T^2g_c-(TJ_c)Tg_c+2J_c^3
$$
is analytic and nontrivial. At such a zero of order $b_1\ge1$, $Tg_c\ne0$, and the middle term has order $b_1-1$ while the other two have order at least $b_1$.

## High modes when the phase derivative $J_c$ is nontrivial on the join

Write $D=\lambda^2$ formally. Let $U$ denote the six variables scaled by X155 weights, and set $V=(\sigma,D^{-1}X\sigma,D^{-2}X^2\sigma)$. Construct the polynomial **before scaling** from the nine transport rows and (5) added to the six-column constraint, followed by its first eight successive $P$ derivatives. Denote its determinant by $\mathcal D_9(D)$. All raw entries are polynomial in $D$, with smooth angularly invariant coefficients. The adjugate therefore gives $\mathcal D_9(D)(y,d,u)=\mathcal E$.

Here is the degree calculation. The scaled transport has blocks
$$
 PU=M U+L V,\qquad PV=(-D C\,{\rm Id}+N_0+O(D^{-1}))V,\qquad
 N_0 V=(0,-J_c V_0,-2J_c V_1).
$$
Here $M=O(\lambda)$ is the X155 six-coordinate system and $L=O(1)$ by (4). The constraint is the original six-column row of order at most 5 in $\lambda$ plus the row
$$
 \lambda^4 (Q/c)(g_c,0,1)+O(\lambda^2)
$$
on $V$. Work off $C=0$, which includes the entire sufficiently small punctured outer collar. Graph the last three columns over the first six by $U=\widehat U+S V$, with $S=O(\lambda^{-2})$ a formal series. To decouple solve
$$
 TS=M S+L-S(-D C\,{\rm Id}+N_0+\cdots).
$$
The leading scalar $C$ suffices to determine successive terms at every order. The column change has determinant one. This leaves the homogeneous six columns unchanged and changes the first $V$ row at most at order 3. The transformed row recursion is valid by the product rule, with no inverse at an actual frequency needed.

For rows $i=0,\ldots,8$ the first block has orders bounded by $5,5,6,7,8,9,10,11,12$. For any three rows $i_1<i_2<i_3$ the last block minor has order at most $12+2(\sum i_j-3)$. To see this, remove the common scalar $-D C$ in the three-coordinate recursion. The $i$th row is a sum of the resulting rows of indices $q\le i$, with multipliers of degree at most $i-q$ in $D$ and leading coefficients $\binom iq(-C)^{i-q}$ by induction. The scalar-free rows each have order at most 4 in $\lambda$. A nonzero minor needs three distinct $q$'s. Thus maximal total order requires using the last three rows $6,7,8$ on $V$ and $q=0,1,2$. The binomial minor for those indices equals 1 after removing $(-C)^{18}$. The remaining leading three rows up to a triangular observation factor $(Q/c)^3$ are
$$
 (g_c,0,1),\qquad (Tg_c,-2J_c,0),\qquad
 (T^2g_c+2J_c^2,-2TJ_c,0).
$$
Their determinant is $2W_c$. The six-column factor is exactly $a^{(6)}_{16}$ by Lemma 6. The total possible order is $40+48=88$ before removing column weights $8+6=14$. Thus
$$
 \deg_D\mathcal D_9\le37,\qquad
 [D^{37}]\mathcal D_9=\pm 2a^{(6)}_{16}(Q/c)^3 C^{18} W_c .
$$
This identity extends to the join by smoothness. The right side has finite order at every point there, using the analytic nontrivial factors and at worst a simple transverse zero of $C$. X155's finite-difference argument gives a summable $o(F_\epsilon)$ bound on all sufficiently high modes of $y,d,u$. In particular this route includes resonance of the proposed outer generator at the join.

## High modes when $J_c$ vanishes identically on the join

Here $|C|$ is bounded below. Set $N=|n|$, $\lambda^2=in$, with $U,V$ as above. Write $E_n=O_m(N^{-m}F_\epsilon^{2-\tau})$ for the mode errors, still valid after any fixed polynomial loss. Choose two points on a monotone-radius arc, with distinct $g_c$, and follow them to nearby meridians. At both, $a^{(6)}_{16}$ is separated from zero. In the first six successive constraint rows the homogeneous $U$ part after row scaling is uniformly invertible by Lemma 6. Before row scaling the $V$ terms of row $i$ have size at most $O(N^{i+2})$ by the displayed transport. Dividing by $|\lambda|$ to powers $5,5,6,7,8,9$ gives $|U|\le C_1 N^{5/2}|V|+E_n$ at either point.

Apply $(P/N)^r$ to the constraint divided by $D^2$ with $r=10$. The resulting $U$ coefficient costs $O(N^{(1-r)/2})$, and the $V$ row is
$$
 (-in C/N)^r (Q/c)(g_c,0,1)+O(N^{-1/2}).
$$
Indeed each iteration on the $U$ block loses at least $N^{-1/2}$ and its first feed into $V$ costs $O(N^{1/2}/N)$. Coefficient derivatives cost $1/N$. All matrix bounds hold with any fixed number of tangential derivatives, proving the orders by finite induction. At each selected point the previous inverse bound now gives
$$
 |g_c V_0+V_2|\le C_2 N^{-1/2}\sup_l|V|+E_n .
$$
On removing the common unit phase $\exp(-in\int(\omega+C)\,dl)$ the variation of $V$ over a full arc is at most $C_3(\epsilon+N^{-1})\sup_l|V|+E_n$, since $N_0=O(\epsilon)$ in this case. Subtraction at the two points therefore bounds $|V_0|+|V_2|$ everywhere on the slab by $C_4(\epsilon+N^{-1/2})\sup_{D_\epsilon}|V|+E_n$.

Over the slab $\sup|V_1|\le C_5(\sup|V_0|+\sup|V_2|)$. For $\epsilon\ge2/N$ use a one-sided Taylor step $1/N$ in $X$ towards the longer side. Otherwise integrate $X^2\sigma$ from zero data over length $\le 2/N$. Absorbing for small $\epsilon$ and large $N$ gives $\sup|V|\le C_6 E_n$. In the first six constraints all source terms are now errors of that same class. Apply the adjugate and the usual finite-difference argument to $\mathcal D_6$ to get summable $o(F_\epsilon)$ for $y,d,u$.

## Conclusion and checks needed

In either case summing the high modes, the finitely many fixed modes and the rotation-frame mean contradicts $F_\epsilon>0$ on arbitrarily small slabs. But $Z=R$ would make $B$ rotational by the cross product and pairing formula and $Z\Psi=0$. Then $Z L_B=K_+L_B=0$ with independent generators would make all outer leaves isodynamic. This contradicts the angular hypothesis. Thus the proposed conclusion is persistence of the line.

An independent check should start with (1)–(3), the simple return shear from [shells.md](shells.md), and the $J_c$ geometry. Then check the nine-column order count including the repeated scalar diagonal and the slab interpolation in the exceptional case. As a control [nine.py](nine.py) computes the polynomial directly by eight row iterations on the open reference $\psi=\rho^2/2+Z_{\rm height}$, $A=1$, $C=|B_*|^2/b$, at $\rho=3/4$. It keeps the six homogeneous columns and omits the $w$ column by definition of the reduced polynomial. The degree is 37 and the ratio of its top coefficient to the displayed prediction is exactly one ([record](nine.txt)). This checks algebra at a point, without a closed meridian, isodynamic jets or a claim of a line change. It shares the Gram solve with [change.py](change.py) and the rational arithmetic with the lane.
