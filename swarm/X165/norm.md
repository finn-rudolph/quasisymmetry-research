# A dimension bound at P4 by a norm pole

**CLAIM, internally checked.** Start with $k,\xi$ algebraically independent in [X161's normalization](../X161/theorem.md#L9), but make **no** algebraicity assumptions on $x,p,Y$ or their derivatives. Assume $G=p^2+Y^2\ne0$ in the field, and a nonzero pair of degree one or two. Use only $Q_2,C_{32},Q_3$ and their derivatives, Riccati, transport and $D\log k=p-x$. Then
$$
 \operatorname{trdeg}_{\mathbb C}\mathbb C\langle k,x,p,Y,\xi\rangle_D\le 3 .
$$
Take the first cosine and sine $a_1,b_1$ and second pair to be the stated Laurent pairs on this common clock. For the second pair alone, $\xi$ can also be any finite clock root with the actual powers and frequency. In the real germ application $G=0$ implies $p=Y=0$ and $D^2 k=n^2(k^{-3}-k)$, so $x$ is algebraic over $k$ by the first integral and the dimension bound holds there too. This argument only gives an alternative to the dimension part of X152 E,F. No assertion here replaces their detailed classification of clock poles.

Use [X152's polar equations](../X152/rates.md#exact-flow) with
$$
 A=DG/(2G),\quad W=(pDY-YDp)/G,\quad L=DW .
$$
Thus $Dp=Ap-WY$, $DY=AY+Wp$. The $Q_2,C_{32}$ equations fix $DA,DL$ with pivots $8G/3,-G$. Let $q=Q_3$ on the resulting flow. These steps alone make the field above the ordinary field on the eight generators $k,\xi,x,p,Y,A,W,L$. The extra algebraicity assertion in the rate lemma is not needed.

Write $K=k^2$, $N=n/K$, $d=2-4b_{20}+2b_{02}-\mathrm{pp}$ and $B=b_{11}$ (strength). The proof uses the exact polynomial checks in [norm.py](norm.py), [output](norm.txt), plus the indicated accepted computations of X153.

## 1. $G$ transcendental over $\mathbb C(k,\xi)$

Choose a pole of $G$ over generic $k,\xi$ by extending a transcendence basis and then extending the valuation. Use [X153's compact chart](../X153/directions.md#compact-chart) and keep $K,\xi$ as units. Normalize by a largest scale $\rho$ among $x,p,Y,A,W,\sqrt L$ and write
$$
 (X,u,v,\alpha,\beta,s,c)=(x/\rho,p/\rho,Y/\rho,A/\rho,W/\rho,L/\rho^2,1/\rho),
 \qquad m=1/G,\quad z=nc/K .
$$
The residual is $\mathcal R=K q/(G\rho^4)$. Treat $\rho$ as constant first. After scaling $D$ by $1/\rho$, all field entries and the residual are regular in these variables near $c=m=0$. In the unforced equations this is [X153's chart](../X153/compact.py). For the forced changes the test is as follows.

In $DA,DL,Kq/G$ subtract the unforced rows. A monomial has the form $c^e m^b K^d$ times a polynomial in the normalized variables, profiles and pairs, using the corresponding normalization $\rho^{-2},\rho^{-3},\rho^{-4}$ on the three rows. Here $d$ in this monomial is just an exponent. [norm.py, compact](norm.py#L32) checks $e,b\ge0$, $e+2b\ge2$. Terms with $e=0$ have $b\ge1$ and a factor in $(X,u,v)$. The clock equation is $D\xi/\rho=In c\xi$. Consequently on the invariant principal section $m=c=0$ the residual and all its scaled derivatives are exactly the old principal equations. The unforced flow comparison with [X151](../X151/polar.py) is checked in the script at zero shear and $c_{03}=0$.

In particular $s$ cannot be the only nonzero principal variable since the quartic there is $4s^2$ in this normalization. Use a weight-one variable attaining the scale as $\rho$ itself. As in X153 this subtracts the corresponding multiple of the weighted Euler vector field. Equivalently, at the principal section the original homogeneous Lie derivatives still vanish successively by triangularity. The algebraic image closure has the original dimension $r$, since it loses at most the choice of a square root of $K$. Its equations and vector field hold on the dense open chart, hence the regular scaled field preserves the closure.

The proper section $m=0$ is nonempty and has dimension $r-1$. There $c^2=m(u^2+v^2)$ gives $c=z=0$. By [X153's single-quartic degree bound](../X153/directions.md#which-projective-directions-occur), [accepted review §3.1](../X153/REVIEW.md#L139), the **projective** principal directions have dimension at most one and every curve is among
$$
\begin{array}{ll}
 \mathrm V&X=u=v=0,\ s=\pm2i\alpha^2,\\
 \mathrm A&X=\alpha=0,\ s=-2u\beta,\ (\beta+2v)^2=2(u^2+v^2),\\
 \mathrm I&v=-ju,\ \beta=j(\alpha+2u),\ s=j(D_0\alpha-4u^2),\quad
       4\alpha u+\alpha X+uX=0,\qquad j^2=-1 .
\end{array}
$$
Here $D_0\alpha=X(u+\alpha)/2+2u\alpha-2\alpha^2$. Only the degree bound using the quartic and its first nine derivatives enters. It precedes the stationary tests with $C_{43}$ in that reference.

There are only two more coordinates $K,\xi$. Thus $r\le4$, and if $r=4$ the section must contain a **full product** of one of these curves with both independent unit coordinates. Indeed a closed proper subset of each irreducible product has dimension less than three. We may change normalization on the open part of the curve where the desired weight-one variable is nonzero. Exclude these three products as follows.

### V and A

On V use $\alpha=1$ and $\beta=0$ as the test point. [X153's vertical rank](../X153/directions.md#pure-vertical-directions-v) on $X,u,v,s\mp2i$ remains four for residuals through derivative six. Indeed the changes vanish on the principal section. At $c=z=0$ the unforced equations vanish identically on that vertical family even with $m$ free. The changes still vanish there by the extra factor in $(X,u,v)$, and the locus is invariant. Thus the implicit function theorem gives $X,u,v,s\mp2i=O(c)$ on nearby open points at unit $K$. But $c^2=m(u^2+v^2)$ and $m\to0$ prohibit this.

On A set $u=1$, $v=1/7$ and use either $\beta=8/7,-12/7$. Now $m=c^2/(1+v^2)$, so all changes are at least quadratic in $c$ in the scaled field and residual. The extra clock derivative preserves that order, and the unforced rows have no clock dependence. Hence the [five-column normal determinant](../X153/directions.md#angular-directions-a) stays nonzero. Local uniqueness forces $c=0$, impossible. These arguments use full products, so no conclusion about isolated directions is required.

### I and the phase zero

Take $X=1$ so $\rho=x$, and use [X153's tilt chart](../X153/horizon.md#chart-and-boundary) with
$$
 \ell=1/K,\qquad y=Km,\qquad w=\Pi cy/(n\ell),\qquad
 \Pi=(12(b_{02}-b_{20})-d+2)B+4c_{21}.
$$
Thus $c^2=\ell y(u^2+v^2)$. For a change monomial above replace $m$ by $\ell y$ and remove negative powers of $\ell$ using this relation. In detail use $h=\max(0,d-b)$ copies of $c^2$, possible since $e\ge2h$. The new factors are
$$
 c^{e-2h} y^{b+h}\ell^{b-d+h}(u^2+v^2)^h.
$$
The test in [norm.py](norm.py#L32) verifies regularity. In $DA,DL$ the normalized changes vanish at $c=\ell=0$, and have no terms linear or constant in $c,y$ for arbitrary $\ell$. In $\mathcal R$ every change surviving at $c=\ell=0$ contains $a_1$. The sole terms of degree one in $c,y$ sum to
$$
 \frac{a_1 y}n
 \left(vu/2+v(\alpha^2+\beta^2)+2u^2\beta+u\beta/2-2u\alpha\beta-us\right).
$$
There is no change of the equations for $c,\ell,y,w$ or for the normalized $u,v$.

By the full product, the closure in this chart contains the whole H1 curve at $\ell=0$ for **every** $\xi\ne0$ (first take the dense set with $\ell\ne0$ and $c=y=w=0$). H1 is
$$
 \alpha_0=-u/(1+4u),\quad v=-ju,\quad
 \beta=j(\alpha_0+2u),\quad
 s=j(u/2+\alpha_0/2+2u\alpha_0-2\alpha_0^2-4u^2).
$$
In particular take $u=1$ and a root of $a_1(\xi)=0$, possible by both polarizations or by identical vanishing. This is a choice on the **boundary**. The nearby open points need not have this phase.

To justify the quadratic comparison at this point use [X153 L, normal equations and H1](../X153/lifts.md#normal-equations-at-a-moving-boundary-point), [review](../X153/REVIEW.md#L96). In its notation the normal coordinates are $A',B',S',V',y,w,c$ where the first four are the deviations in $\alpha,\beta/j,s/j,jv$. At fixed $u=1$ let $F=(\mathcal R,\delta\mathcal R,\ldots,\delta^7\mathcal R)$ with $\delta=D/x$. The fixed projection $\mathcal P$ off the five columns $A',B',S',V',w$ of the old linearization still annihilates **every linear term** for arbitrary $\ell$ and nearby phases. Indeed the only change is to the $y$ column. On H1 its initial entry is $12j u^3 a_1/n$. With $a_1/n$ omitted, propagate it by
$$
 -u(1+2u)\partial_u+2(u-1-\alpha_0).
$$
This uses the multiplicative derivative of $y$ and the fact that clock differentiation costs $c$ on the scaled chart. The first eight entries at $u=1$ are a combination of the five old columns with coefficients
$$
 j(9/760,311/3040,-2203/7600,75/608,0)
$$
by [the fixed span test](norm.txt). Both signs follow by conjugation of the rational identities.

Now take open points approaching the boundary point, fixing $u=1$ by a short scaled flow as in L since $\delta u=-3$ at the point. The local flow stays in the closure. Nonzero $c,\ell,y,\xi$ stay nonzero by their multiplicative equations. Divide the normal coordinates by their largest magnitude $\varepsilon$ and take a unit limiting direction. Necessarily $c=o(\varepsilon)$ since $c^2=\ell y(u^2+v^2)$, and $u^2+v^2$ vanishes to first order in the normal variables. At the limiting phase the forced linearization equals the old one. Thus by L the limiting $y$ component is nonzero and can be normalized to one. Apply $\mathcal P$ and divide by $\varepsilon^2$. All linear terms have canceled even if the phase approaches its limit very slowly. The quadratic part in the limit is evaluated at $c=\ell=0,a_1=0$. This locus is invariant, so **every** remaining derivative equals its unforced counterpart there. The three projected quadratics in $d$ have gcd one by [X153's H1 output](../X153/verify_lifts.txt#L7). Contradiction. No classification of H2 or of isolated points of I enters.

## 2. $G$ algebraic over $\mathbb C(k,\xi)$

The computation in this case is shorter because independence would make $x$ and the entire conic $p^2+Y^2=G$ free. Use $E=k\partial_k$ and $J=In\xi\partial_\xi$ on the algebraic base, and put
$$
 U=EG,\quad V=E^2G,\quad h=U/G,\quad
 A=\{U(p-x)+JG\}/(2G).
$$
If $p$ is algebraic over this base then so is $Y$, and adjoining $x$ suffices for all derivatives. Otherwise $p,Y$ describe a generic point of the conic. Substituting for $A,DA$ in $3Q_2$ yields
$$
\begin{aligned}
 ((4U+2K)Y+4NG)W
  ={}&\Gamma x^2+(P p+12BY+6nKB-8EJG-2JG)x\\
     &+2(pa_1+n b_1)+R,\\
 \Gamma={}&4V-2U+dK,\\
 P={}&-8V+6U-4G+4 I_2^2-6K-(2U+K)h .
\end{aligned}
$$
Here $R$ is independent of $x$ and the explicit oscillator variables. This is [the angular solve](norm.py#L146), also obtained by differentiating $DG=U(p-x)+JG$. The coefficient of $W$ cannot vanish identically because $NG\ne0$. Thus adjoining $p,Y,x$ suffices for all derivatives. If the dimension is above three, $x$ is independent of the conic over the base. We now compare **polynomial degrees in $x$**. The weights below for $q,DL$ are checked with all oscillators in [norm.txt](norm.txt).

If $W$ has degree two, let $w$ be its leading coefficient. Then $L=DW$ has degree at most four, with fourth coefficient $w(-Y\partial_p+p\partial_Y)w$. At weights $(1,1,2,4)$ on $x,A,W,L$ the only term of weight eight in $q$ is $4G L^2/K$. Hence $w$ is constant on the conic. By the angular solve $4U+2K=0$, so the degree-one coefficient of $W$ is affine in $p,Y$. Now $L$ has degree at most three with cubic coefficient affine in $p,Y$ as in [X153 G](../X153/G_algebraic.md#poles-of-the-tilt). At weights $(1,1,2,3)$ the degree-six part of $q$ is
$$
 \frac GK(4YW^3-8NW^3-7x^2W^2-16xAW^2-4xWL+4L^2)+d x^2W^2/2 .
$$
Its $x^6$ coefficient has only one quadratic dependence on the conic, the square of the linear part of $[x^3]L$. Such a square cannot be a nonzero multiple of $p^2+Y^2$ by rank. Thus the linear part vanishes, leaving the impossible $4Yw^3$.

Consequently $\Gamma=0$, and
$$
 G=H_0+H_1 k^{1/2}-dK/12
$$
with $E$-constant $H_0,H_1$ (solve the linear Euler equation over $\overline{\mathbb C(\xi)}$). Let $b=[x]W$, $s=[x^2]L$, $a=[x]A=-h/2$. On the conic the highest-degree derivative $D/x$ induces $\delta$ acting by $-E$ on the base and $\delta(p+iY)=(a+ib)(p+iY)$. Comparing the leading coefficients in $DW=L$ and $DL$ gives
$$
 \delta b=s-b,\qquad
 \delta s=(dK/(4G)-5/2-6a)b-(9/2+4a)s .
$$
Thus $b$ is constant on the conic. Indeed in the coordinate $z=p+iY$, a pole of $b$ of order $l>0$ away from $0,\infty$ would give orders $2l+1,3l+2$ for $\delta b,\delta s$ respectively, by the $ibz\partial_z$ term. Differentiation of a moving pole location by $-E$ raises order by at most one. At $0,\infty$ the two orders would be $2l,3l$, again impossible in the second equation. A rational function without poles on this projective conic is constant.

The $p$ coefficient in the angular solve now gives $P=0$. If $d=0$, the leading coefficient of $P/K$ at $k=\infty$ is $-6$ or $-13/2$. Otherwise it is $8d/3-8$, so $d=3$. Then $P=4(I_2^2-H_0)-(3+h)H_1 k^{1/2}$, which forces $H_1=0$, $H_0=I_2^2$. Since $4U+2K=0$, constancy of $b$ forces $B=0$ and then $b=0$. In particular $G=I_2^2-K/4$ is independent of the clock.

If the first pair is present, expand at $\xi=\infty$ with $k,x,p$ independent. In $W$ the coefficient of $\xi$ is $w_+=a_+(p-In)/(2NG)$ where $a_+=[\xi]a_1\ne0$. The only contribution at $\xi^2$ in $L$ is $-w_+Y a_+/(2NG)\ne0$ by angular differentiation. Yet the only weight-four term in $q$ with $W,a_1,b_1$ of weight one, $L$ and both second phases of weight two, and remaining variables of weight zero, is $4G L^2/K$. Impossible. If only the second pair occurs, $A,W,L$ are all clock independent in these coordinates and the explicit term $-b_{22}/(2G)$ of $DL$ is impossible by [X152's rate equations](../X152/clock.md#1-setup-and-dominant-weights). This completes the bound.

## Reproduction and scope

Run from the root

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X165 -u swarm/X165/norm.py

The comparison starts from [X152's polar exporter](../X152/rates.py), tests the changes and degree bounds and checks its unforced specialization against [X151](../X151/polar.py). It uses [X153's coordinates](../X153/hnormal.py) only for the old normal columns. The prior projective degree and rank tests cited above are used as accepted inputs. This is an internal extension of those checks. In particular this is **not** a proof of nonexistence at P4. It leaves all dimension-two and dimension-three tests beyond the bound to a separate argument.

## 3. The third coordinate in a real germ

**CLAIM, using accepted inputs.** For the same P4 equations and independent $k,\xi$ in the real Taylor setting, if the dimension is three, $x$ must be transcendental over $k,\xi$. This is the first-place part of [X152 G](../X152/directions.md#1-obtaining-the-two-places) with two short changes to the input. No algebraicity of the clock over a smaller differential field is needed.

Suppose $x$ is algebraic over the base. Take the real coordinate $t=(\xi+1/\xi)/2$, and the finite algebraic extension obtained by adjoining $\xi,x$ to $\mathbb C(k,t)$. By Riccati,
$$
 2NY=k(p-x)x_k+(Dt)x_t-x^2-n^2+N^2 .
$$
Thus $Y=t_0p+b_0$ with real $t_0,b_0$ in this extension. Indeed the two partials on it commute with conjugation by uniqueness of the separable extension. In particular $1+t_0^2\ne0$. If $p$ were algebraic over the base, so would $Y$ and all derivatives be by differentiating minimal polynomials. So take the place at $p=\infty$ over the base. The whole field has a finite Puiseux expansion field here since the dimension is three and there are finitely many generators. All oscillators are bounded.

As in G §1, $A,W=O(p)$ and $L=O(p^2)$. In detail, if $m>1$ is the maximum growth of $A,W,\sqrt L$ in $p$, $D$ increases growth by at most $m$ using $Dp/p=A-WY/p$ and the two base derivatives. Then
$W=D(t_0+b_0/p)/(1+(Y/p)^2)=o(p^m)$, so also $L=o(p^{2m})$. The principal quartic of §1 at pure $A$ is $16\alpha^4$ in normalized variables, impossible. With scale $p$ now the limiting $X$ is zero. Put $\alpha=\lim A/p$, $\beta=\lim W/p$, $s=\lim L/p^2$.

If $t_0$ varies, the principal direction must belong to the conic A in §1 by the single-quartic curve bound, since $u=1$ and $1+t_0^2\ne0$. If $t_0$ is scalar then $\beta=s=0$ and the scalar comparisons of [G §3](../X152/directions.md#3-neither-pair-at-leading-size) give $\alpha=0$ or $2/3$. The latter leaves $4(117t_0^2+145)/81$ in the quartic, impossible by reality **without** the $C_{43}$ comparison. At zero one has $t_0=\pm1$, again on A.

In both cases use [G §3's linear correction](../X152/directions.md#correction-with-a-variable-direction) for the three deviations $V$ from the conic and $e=1/p$. Only the quartic and derivatives through seven enter. The two forcing columns can be omitted, since both normalized amplitudes are $o(e)$, also clear from $c^i m^b=O(e^{i+2b})$ with $i+2b\ge2$ in §1 at $1+t_0^2\ne0$. The three columns of $L$ in that comparison and $R=xR_x+NR_N+I_2R_I$ have rank four, including at both constant directions. Indeed $R_N$ is independent of all the other listed columns, and $N\ne0$. Apply the rank after dividing by the largest of the four small entries in $(V,e)$, following the conic at the current $Y/p$ as in G. Contradiction.

Thus at dimension three the field is finite over $\mathbb C(k,\xi,x)$, and at dimension two over $\mathbb C(k,\xi)$. For $G=0$ in a real germ the first integral in the introduction already suffices to place the field in dimension two. These are exactly the input choices of [projection](projection.md) and [the second-pair extension](second.md).
