# Disk conventions, orders and forced rows

Use [geometry §4](geometry.md#4-a-direct-definite-boozer-disk). This note checks the hypotheses for [X151](../X151/REVIEW.md#L111), [X153](../X153/REVIEW.md#L17), [X152](../X152/REVIEW.md#L9), [X159](../X159/REVIEW.md#L9) and [X160](../X160/REVIEW.md#L9). It does not require convergence of a transverse Taylor series.

## 1. The equations in one gauge

Let $g=\mathcal L/(2\pi)>0$, where $\mathcal L$ is the actual full length of $\Gamma$. With unit axial strength, $A_0=g$, since $K$ has least period $2\pi$ and agrees with $A_0 B$ on the core. Take
$$
 l=g\phi,\quad D=\partial_l,\quad \theta=\vartheta_B-N\varphi_B,\quad
 (u_d,v_d)=r(\cos\theta,\sin\theta),\quad q_d=r^2=2\psi,\quad R=\partial_\theta ,
$$
so that $R=u_d\partial_{v_d}-v_d\partial_{u_d}$. Write $b=|B|$. Translate the phase and choose length units with $b=1+u_d+O_2$. This is possible since the disk gradient of $b$ is nonzero. Under spatial dilation by $d>0$ preserving strength, $\psi$ is multiplied by $d^2$, hence the linear strength coefficient is divided by $d$. The choice merely expresses all quantities in new units. Orient $(u_d,v_d,l)$ positively as in [geometry §4](geometry.md#4-a-direct-definite-boozer-disk).

Write $\omega(\psi)=w(\psi)/g=(\iota-N)/g$, $n=\omega(0)\ne0$ and $G=A/g$, reserving $p_{\rm phys}$ for pressure. For the position map $X$ put $W=(D+\omega R)X$, $S=\det(X_{u_d},X_{v_d},X_l)$. The normalizations give
$$
 \alpha=G\,dl+I\,d\theta+\beta\,d\psi,\qquad
 B=W/S,\quad S=(G+\omega I)/b^2,\quad G(0)=1,\ I(0)=0 .
$$
Indeed $\iota_B\Omega=d\psi\wedge(d\theta-\omega\,dl)$, and dotting $B$ with $W$ gives the stated $S$. In [S6, 798–807](../../rounds/R22/strategy/strategy.tex#L798) the Jacobian is $gS$ and the longitudinal covariant coefficient is $gG$. The smooth radial $I=O(q_d)$ makes $I\,d\theta$ smooth. The remaining disk covector annihilates $R$, so each component vanishes on the corresponding coordinate axis and after smooth division the factors agree. This gives a smooth $\beta$ at the center.

The radial coefficient of $\iota_B d\alpha=dp_{\rm phys}$ yields
$$
 (D+\omega R)\beta=G_\psi+\omega I_\psi+(p_{\rm phys})_\psi S,\qquad
 G_\psi+\omega I_\psi=-(p_{\rm phys})_\psi\langle S\rangle_\theta .
 \tag{1}
$$
For the second identity take the mean in both angles. On a constant-speed plateau the first two terms on the right of the first equation equal $(G+n I)_\psi$. For variable speed differentiating $G+\omega I$ without subtracting $\omega_\psi I$ would give an extra term. In all cases $\partial_l\beta=-\omega h$ by the Lie derivative in [geometry §1](geometry.md#1-the-regular-interval), since $K=g\partial_l$ and $d\Psi=w\,d\psi$.

The mean over $\theta$ of $\beta$ is independent of $l$ by (1), and smooth in $\psi$. Flux translations $\widetilde\theta=\theta+t(\psi)$, $\widetilde l=l+v(\psi)$ change the covariant coefficient to the re-expressed $\beta-I t'-G v'$. First choose $t=t_1 q_d$ to remove the cubic pure $v_d^3$ coefficient $c_{03}$ in strength when that gauge is used. The old linear term in the new variables contributes $t_1 q_d v_d$ at degree three. Then choose $v'$ to remove the mean, using $G(0)=1$. These changes are smooth in polar Cartesian coordinates. In mean gauge the particular solution and its difference are
$$
 \beta_{\rm part}=\frac{(p_{\rm phys})_\psi}{\omega}
 R^{-1}(S-\langle S\rangle_\theta),\qquad
 H=\beta-\beta_{\rm part},\qquad (D+\omega R)H=0,\quad \langle H\rangle_\theta=0 .
$$
The inverse has zero mean and is smooth by the rotation integral in geometry §4. This $H$ denotes a difference, distinct from X152's longitudinal combination. In fact $H=w r_h$ for [the smooth potential](geometry.md#a-smooth-potential-for-the-fluctuating-covector). Averaging the transport of $H$ over $l$ gives $\omega R\bar H=0$. Since $\omega\ne0$ and the angular mean vanishes, $\bar H=0$. Thus $H\,d\psi=\alpha-\bar\alpha=r_h\,d\Psi$, proving the equality. The transformation of the centered difference is just composition. In a constant-speed interval it shifts $\theta-nl$ by a flux function. It preserves the first active degree and can mix lower pairs into **higher degrees of the same angular index**. All such higher coefficients are allowed. No vanishing condition on them follows from the gauge.

## 2. Transport including accumulating plateaus

At fixed positive radius use Fourier indices $(m,h_*)$ in $(\theta,\phi)$. Every coefficient of $H$ satisfies $(m w+h_*)H_{m,h_*}=0$. Here $m\ne0$ by the mean. If any Taylor degree of $H$ is nonzero, its first such homogeneous polynomial has some nonzero coefficient at fixed indices by Fourier uniqueness. Taking this coefficient commutes with taking the radial jet by smoothness on compact circles. A nonzero finite leading term makes the coefficient nonzero for **all sufficiently small positive radii**. Thus $w$ is exactly constant rational there and all its higher derivatives vanish. Infinite families of shrinking plateaus with no initial plateau can at most give a flat difference. The case of no tested jet, including a nonzero flat difference, goes directly to X151.

On a plateau $w=p_*/q\ne0$ in lowest terms ($q>0$), a degree-$j$ difference has the form
$$
 H_j=r^j\!\!\sum_{\substack{1\le m\le j\\ j-m\ {\rm even}\\q\mid m}}\!
 (a_{jm}(l)\cos m\theta+b_{jm}(l)\sin m\theta),
 \qquad D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm}) .
 \tag{2}
$$
Indeed the polar restriction of a homogeneous polynomial has exactly the indicated possible parity and range, and $D=-nR$ on a transported term. The period is $2\pi g$ in $l$, so $mng=m w$ must be an integer. The numerator need have neither sign nor magnitude fixed in advance. A nonzero real pair has constant positive squared amplitude and therefore occurs at **every** real Taylor germ. The clock in the formulas below always uses the same $l,g,w$ for every pair. In particular, even for the pressure law locally constant, a possible $H$ must be retained.

## 3. Checking the level-six dictionary

Take $X_{[1]}$ in the Frenet frame $(N_f,L_f,T_f)$ with $L_f=T_f\times N_f$, and write curvature and torsion as $k,\tau$. The radial pairing gives no first tangential term, $\nabla b=kN_f$ fixes the normal component, and $S(0)=1$ fixes the binormal $v_d$ coefficient. Thus
$$
 X_{[1]}=(u_d/k,\ k(\sigma u_d+v_d),\ 0).
$$
The disk curl of the covariant pairing at zero is $2\tau+k^2D\sigma+n(k^{-2}+k^2(1+\sigma^2))=2I_2$ with $I=I_2 q_d+I_4 q_d^2+I_6 q_d^3+\cdots$. The useful variables for the forced algebra are
$$
 K_c=k^2,\quad x=-n\sigma,\quad p=D\log k+x,\quad Y_c=\tau-I_2+n/K_c,\quad G_c=p^2+Y_c^2 .
$$
Here $K_c$ is written $K$ in the algebraic proofs, $Y_c$ is X151's $T$ and X152 S's $Y$, and the unshifted $T$ of [X152 A](../X152/axis.md#L46) is $Y_c-n/K_c$. The component $p$ differs from $p_{\rm phys}$. Riccati is equivalent to
$$
 Dk=k(p-x),\qquad Dx=x^2+n^2(1-K_c^{-2})+2nY_c/K_c .
 \tag{3}
$$
Use ordinary homogeneous coefficients of $b$, the same real functions $G,I,\omega,p_{\rm phys}$ at each arclength, and the same real profiles in all rows. In the exporters $\mathrm{pp},\mathrm{pp2},\mathrm{pp4}$ are coefficients of $1,q_d,q_d^2$ in $(p_{\rm phys})_\psi$, and $j_2,j_4$ those of $q_d,q_d^2$ in $\omega$. Only on a plateau may the latter be set to zero without further information. The sign of $n$ is retained. There is no assumption on $\mathrm{pp}$.

For disk variables $z=(u_d,v_d)$ define the residual covector
$$
 P_i=W\cdot X_i-S\big(\beta z_i+(I/q_d)(-v_d,u_d)_i\big)
$$
and $E=z\cdot P$, $E_\theta=(-v_d,u_d)\cdot P$. At shape degree $m\ge2$, the equations $[E]_m=0$, $[W\cdot X_l-SG]_m=0$, $[\det(X_{u_d},X_{v_d},X_l)-S]_{m-1}=0$ successively solve for tangent, normal and the $v_d$ derivative of binormal with pivots $m,-2k,1/k$. In the second equation both differentiations of the new normal displacement along the frame supply $-k$. In the third, the new normal term is already known. Only $f(l)u_d^m L_f$ remains. Euler homogeneity gives
$$
 \frac{[E_\theta-R E/(m+1)]_{m+1}}{q_d}
 =\frac{[\partial_{u_d}P_{v_d}-\partial_{v_d}P_{u_d}]_{m-1}}{m+1}
 =\sum_{i=0}^{m-1}c_i u_d^{m-1-i}v_d^i .
 \tag{4}
$$
The next displacement contributes only an exact tangent differential to $P_{[m]}$. Evaluating (4) on the free term and the new radial difference gives
$$
 \frac{mk}{m+1}\big[(Df+(2n\sigma-D\log k)f)u_d^{m-1}
 -(m-1)n f u_d^{m-2}v_d\big]+\frac{R H_{m-1}}{m+1}.
$$
This follows by pairing the change of $W_m$ with $dX_{[1]}$ and $W_1$ with the differential of the free term. Solve $c_1=0$, then put $Q_m=(m-1)n c_0$, $C_{mi}=c_i$ for $i\ge2$. If $\delta_i$ are just the direct coefficients of $R H_{m-1}/(m+1)$, then after solving,
$$
 \Delta Q_m=(m-1)n\delta_0+D\delta_1-2p\delta_1,\qquad
 \Delta C_{mi}=\delta_i .
$$
These are increments holding **all earlier data fixed**. The solved binormal term changes already here, and the same new $H_{m-1}$ also changes the next tangent term via $q_d S\beta$. Later rows require the entire forced reconstruction.

| $j=m-1$ | permitted indices before divisibility | rows first affected | increments after solving, in row order |
|---|---|---|---|
| 1 | 1 | $Q_2$ | $2(pa+nb)/3$ |
| 2 | 2 | $Q_3,C_{32}$ | $2pa+3nb,\ -b/2$ |
| 3 | 1, 3 | $Q_4,C_{42},C_{43}$ | $(2p(a+9c)+4n(b+9d))/5,\ (b-9d)/5,\ (3c-a)/5$ |
| 4 | 2, 4 | $Q_5,C_{52},C_{53},C_{54}$ | $(4p(a+4c)+8n(b+5d))/3,\ -4d,\ (-2a+8c)/3,\ (-b+2d)/3$ |

Each row starts its own $(a,b)$ for the lower index, $(c,d)$ for the higher. These ten identities through shape degree five are **level six**, including the degree-six angular residual, with $\beta$ through four. [terminal.py](terminal.py), [exact output](terminal.txt) check (3)'s Riccati input, transport, (4), the variation, pivot and all entries above directly from the two covariant slots. Run from the repository root with

~~~sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X162 swarm/X162/terminal.py
~~~

This verifies the changes, independently of the existing exporters. For the complete reconstruction use [X28 H0–H6](../X28/higher_order_reduction.md), [X151 review §§1,6,10](../X151/REVIEW.md#L111), [X152 §1](../X152/axis.md#L46) and [its referee's free-jet comparison](../X152/REVIEW.md#L80). In particular, the later reductions use derivatives of the **forced** rows. There is no inference from merely changing the rightmost column of a particular-system computation.

### Independent level-six reconstruction

As an extra interface check [cartesian.py](cartesian.py) also constructs all ten rows without using a meridian chart or a degree-five shape from another exporter. In this check write $q=q_d$, $\mathcal H=G+\omega I$, $\mu_j=\langle S_j\rangle$ at unit radius for the homogeneous pieces of degree $j$ and $\mu_0=1$. Use the finite binomial expansion of $1/b^2$ and $S=\mathcal H/b^2$. From (1) we have
$$
 \mathcal H_\psi=-(p_{\rm phys})_\psi\langle S\rangle_\theta+\omega_\psi I .
$$
Thus $\mathcal H=1-\mathrm{pp}\,q/2+(2j_2 I_2-\mathrm{pp}\,\mu_2-\mathrm{pp2})q^2/4+\cdots$. At degree six the coefficient is
$$
 (2j_2 I_4+4j_4 I_2-\mathrm{pp}\,\mu_4-\mathrm{pp2}\,\mu_2-\mathrm{pp4})/6.
$$
For the particular radial covariant invert $R$ on centered degrees one through four by the polynomials $-R$, $-R/4$, $-(10R+R^3)/9$, $-(20R+R^3)/64$ respectively. This follows by substitution of $im$ on the allowed modes. Multiply by $1/\omega$ to the necessary order. The code checks the full equation (1) before averaging, including the derivatives of $G,I$, and verifies the mean. The $\mathrm{pp4}$ term cancels. The degree-six coefficient of $I$ survives the angular pairing with coefficients $-4n,-2,0,-1$ in $Q_5,C_{52},C_{53},C_{54}$.

For the longitudinal equation use $W\cdot W-\omega W\cdot RX$ and for the determinant use $W$ in the last slot. The normal displacement and the integral for the binormal part use these exact residuals. The free function is solved by (4) using $E,E_\theta$. Only then does [level6.py](level6.py) import [Q5's Cartesian exporter](../../rounds/R22/strategy/review/rows.py), which uses $X_l$ in the last slot, the Cartesian covector components and their curl. It checks the derivations on the free generators and every polynomial identity before any reduction by earlier rows. Two separate settings are tested.

* [Variable transform](variable.txt), with $j_2,j_4$ and even $c_{03}$ free and no homogeneous additions. This includes the zero-shear specialization. Setting $j_2,j_4$ to zero for an arbitrary particular solution would lose terms.
* [Constant transform](plateau.txt) with $c_{03}=0$ and both phases of all six pairs at once. Setting disallowed pairs to zero covers every denominator. In particular $C_{43}$ is obtained before imposing $C_{42}$ or $Q_4$.

~~~sh
for mode in variable plateau
do
    SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X162 -u swarm/X162/level6.py "$mode" || exit 3
done
~~~

There is a further check of the exact version of [X151 Proposition R](../X151/quartic.md#L3) used here. It allows the two quartic pairs with arbitrary transform derivatives and the lower differences zero. I use the particular result above plus the increments in the table, then in [quartic.py](quartic.py) repeat the calculation using [X87's exporter](../X87/boozer.py#L108) as in [X151](../X151/jet.py#L5). There I insert the quartic before the fifth shape solve. Only $[S\beta]_4$ changes among sources needed for the ten rows, by the entire quartic, since $S_0=1$. The derivations and [all ten free-jet identities](quartic.txt) agree. This also checks the interface with the particular branch by setting the quartic amplitudes to zero.

~~~sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X162 -u swarm/X162/quartic.py
~~~

## 4. Which result applies

1. **No transported difference in degrees 1–3.** Apply [X151's smooth theorem](../X151/closed.md#L1) with [its quartic extension](../X151/quartic.md#L1), [review §§1,6,10](../X151/REVIEW.md#L111). This includes any degree-four difference. When there is no initial rational plateau, variable transform coefficients must be kept in the particular solution. Even nonzero differences of higher order cannot enter these rows. All of $k,\sigma,\tau$ are constant.
2. **No degree-one or degree-two difference but cubic present.** Here $q=1$ or $3$. The first three rows are particular. The table gives $C_{43}^{\rm part}=(a-3c)/5$, a nonconstant real-valued finite Laurent polynomial in $e^{inl}$ because the frequencies are distinct and the two real components of each pair are tied by (2). Apply [X152 V](../X152/cubic.md#L1), [review](../X152/REVIEW.md#L19). For clarity, a constant Taylor germ of $k$ contradicts [X152 D](../X152/REVIEW.md#L35). Otherwise on a moving arc use $G_c>0$ after shrinking, or if $G_c$ is identically zero there, (3) gives $(Dk)^2+n^2(k^2+k^{-2})$ constant. In the former case the particular $Q_2,C_{32}$ already give the analytic polar flow with pivots $8G_c/3,-G_c$ in [X153 §1](../X153/REVIEW.md#L43). This supplies real analytic germs for V without analyticity of the original filling. V makes the data algebraic over $k$ there. In either case this contradicts [X152 R](../X152/REVIEW.md#L58), which is needed below anyway. Equivalently use X152's accepted smooth corollary directly. One does not set the particular $C_{43}$ to zero in the presence of cubic transport.
3. **First difference quadratic.** Here $q=1$ or $2$. Use [X159's theorem](../X159/theorem.md#L3) and [referee statement](../X159/REVIEW.md#L9) as an identity obstruction on the Taylor germ. It allows both phases of the quadratic, both quartics, and simultaneous cubics when $q=1$. The second harmonic changes even the early polar flow. This theorem does not assume the quadratic source vanishes on the original surface, nor does it exclude simultaneous quadratic and linear transport on its own.
4. **First difference linear.** Necessarily $q=1$ and $w$ is a nonzero signed integer. The hypotheses of [X160](../X160/REVIEW.md#L9) hold with every allowed higher pair retained. [The algebraic checks](fields.md) put this germ under the [four-row theorem of X161](../X161/REVIEW.md#L64), which excludes it.

The only arc analyticity in 1–2 needed to apply the lower algebraicity arguments is supplied by the regular polar flow, or alternatively [Q5 §5d](../../rounds/R22/strategy/REVIEW.md#L129) on the axis. In the latter argument the Hessian of the critical first integral $\psi$ transports by the first spatial variation alone, and its mixed Frenet entry is $-\sigma$ by inverting $X_{[1]}$. Thus the leading data are analytic in arclength. In 3–4 even a formal Taylor germ suffices. Namely take Taylor series of smooth coefficients at any real $l_0$. This is a differential ring homomorphism. A nontrivial pair remains nontrivial by its constant amplitude. Real constants include all profiles and the arclength scale. Complexification permits complex algebraic places and keeps the real initial data and conjugate oscillator coefficients. These uses of Taylor series neither infer that an arbitrary flat function is zero nor take the fraction field of smooth germs.
