# Independent check of X186

Equation numbers refer to [proof](../proof.md), [rotation](../rotation.md) and [sources](../sources.md). I use the lane's notation. I derive the rows in a coordinate metric below. For the part involving changing lines I also use the pulled-back marked angles directly. They give an exact triangular matrix without a transport error. I check the submitted approximation separately.

## 1. The first possible failure

The two short rays work for any sequence of enclosing leaves shrinking to the embedded axis. At a fixed axis point, their intersection distances tend to zero by compact nesting, even if their ratio has no limit. A nonzero normal derivative gives differences of opposite signs from the value there, impossible on a common leaf. The values on the sequence converge to the scalar's value at **every** point of the axis, so the tangential derivative vanishes too. Apply this first to pressure. With $F_B=|B|^2$, the normal acceleration of the axis orbit is $F_B$ times its curvature vector. By force balance this equals the normal part of $\nabla F_B/2$. A closed regular orbit has a curved point and $F_B>0$. Applying the ray test to $F_B$ there excludes a shrinking isodynamic sequence. This supplies a whole inner interval for [9bf982ee](../../../knowledge/graph/9bf982ee.md).

On a regular band write $\Omega=ds\wedge\nu_s$ and $\alpha=B^\flat$. The current is tangent (parallel to $B$ at $dp=0$), so $d\alpha$ restricts to zero. Solenoidality implies $d_S\iota_B\nu_s=0$. The wedge of the two closed forms is $F_B\nu_s$. Integration therefore gives a nonsingular period matrix and a local diffeomorphism of degree one after period normalization. This gives the smooth joint angles with translations as the only ambiguity at fixed marking. This step does not require any variation of $F_B$.

A rotation preserving $B$ and the leaves preserves the forms. On each such torus the rotation is a translation of fixed integral period vector. It cannot have a fixed point since then it would fix the whole torus. It has least period $2\pi$ with unit angular velocity, hence primitive vector. Extend that vector across the band as $Z$. Agreement $Z=R$ on a band suffices since $Y=B/F_B$ is a translation, $[Z,Y]=0$, and $B=Y/|Y|^2$. The generator on each varying leaf with $Z=R$ is determined up to sign by any nonzero Fourier frequency. In particular the original rotation continues up to a first possible interior frontier. At a varying leaf [22ddbfcd](../../../knowledge/graph/22ddbfcd.md) applies on an open interval. At a finite-order isodynamic leaf one Fourier coefficient in the transported chart is nonzero throughout both punctured sides. This is precisely the situation of [f78b2eda](../../../knowledge/graph/f78b2eda.md), already covered by its finite-order proof.

In the remaining case $F_B$ has flux jets at the join. The two pairings with $Z$ are leaf constants. A zero of the cross pairing would make $|B|=|A|/\rho$ everywhere on this torus of revolution, impossible on a compact embedded torus. Use the regular primitive $\nabla\Psi=B\times Z$, with orientation as in (1). On the known side and in the joining jets $Z=R$, $\Psi=\psi$ and $B=B_*$.

I used the **jet** part of [0eb11dc3](../../../knowledge/graph/0eb11dc3.md) and checked [its derivation](../../M186/review/shell.md#what-must-hold-at-the-join). In these jets $b^2\beta=P_0 b\rho$. Vanishing $P_0$ would give straight complete orbits in a compact set. If $A=0$, then $b$ is constant on the join and $k=P_0\rho/b$, so integrating $kN_\perp$ gives zero signed enclosed area. Thus $J,A$ are separated from zero locally. Unit normalization uses positive flux scaling in jets, permissible with flux pressure. The height first integral and the cubic give two simple radial turns and reflected arcs with $2K_0/P_0>A^2$. The shear computation uses the normalized ODE and derivatives of the closing and return integrals. In the notation of [the shear calculation](../../M186/review/shell.md#closure-and-shear), the closure equation implies $(v/e)'>0$ with derivative in $e$, so the transformed integrand for $|\Theta|$ increases strictly. If $e$ were stationary in flux then $K'=(aP)'=0$, forcing $aP=16K/9$ and $K^2=-3$ by the three profile equations. Thus $\Theta'$ is nonzero. The actual slope differs from $\Theta/(2\pi)$ on the known side by a marking choice (integer shift with the chosen orientation). Both derivatives persist across the join by smoothness. Only jets are needed for this comparison. No assumption on an isodynamic interval's length or even its existence is involved.

## 2. From Lie derivatives to estimates on the correct slabs

Translations preserve $F_B\Omega$ since they preserve the leaf wedge and $s$. Also $[Z,Y]=0$ and $\mathcal L_Z\alpha$ kills tangents. These facts give the first three equations of (1). The metric equation follows from the product rule applied to $B^\flat$, with $\mathcal L_R g=0$. Writing $\mathcal L_B\alpha=dp+dF_B$ and $[B,Z]=-\sigma_a B$ gives
$$
 \mathcal L_B\mathcal L_Z\alpha
 =d(\sigma_a F_B)-\sigma_a(dp+dF_B)-F_B\,d\sigma_a
 =-\sigma_a\,dp .
$$
This proves $Bh_a=p'\sigma_a$. Integrating the pullback of $\mathcal L_Z\alpha=-h_a d\Psi$ under the whole period gives zero $Z$-mean of $h_a$. For a common line agreeing with the inner rotation $\sigma_a=0$ on every leaf, and $h_a=0$ by irrational density and the mean. In the filling, the varying inner interval guarantees that agreement.

Write $F_t=\sup_{0\le\psi\le t}|v|$. All powers $F_t^\delta$, $\delta>0$, are $o(t)$ by flatness. In product coordinates one-sided differences of mesh $F_t^{1/m}$ with a Taylor remainder of order $m$ give $\|v\|_{C^j}\lesssim F_t^{1-j/m}$. For $F_t=0$ all jets on the slab vanish by smoothness. Angular integration of $D\Psi=-v\Psi$ controls $\Psi-\psi$, including transverse derivatives, and the two reconstruction formulas control $B-B_*$. Equation (1) then gives (2) for the sources too. All subsequent products of two such factors may spend an arbitrarily small fixed power of $F_t$. This holds with the same constants on shorter slabs. Integrating the velocity of $\mathrm{Rot}_{-u}\exp(uZ)x$ around its period estimates the rotating mean of $v$. The two paths are $O(F_t)$ apart by the Lipschitz bound on $Z$ and forcing along the rotation orbit. Taylor expansion of $v$ at that orbit uses the small first derivative there and bounded second derivative on the larger fixed collar. It costs $O(F_t^{2-\gamma})$ even at the last level.

For $G$ in [proof §3](../proof.md#3-keeping-the-exact-source-supports), $X\Psi$ is bounded away from zero. The signed correction to the section is $\psi-\Psi$ times a smooth bounded factor, by integrating $X\Psi$ along the correction path and using implicit inversion. For the flow part, subtract the two ODEs and split the velocity difference into $v$ on the reference orbit and a bounded matrix times the position difference. The matrix and all its needed parameter derivatives are bounded on a fixed larger collar for $0\le\phi\le2\pi$. Variation of constants proves (2) for the map difference, with derivatives. The return is exactly periodic. On each level the local diffeomorphism has degree one by continuation from the join, hence covers exactly the entire actual torus once. In particular $G(D_t)=\{0\le\Psi\le t\}$ locally.

For either scalar $a=\sigma_a,h_a$, Taylor expansion of $a\circ G-a$ starts with $da\,(G-\mathrm{id})$. Every differentiated term of this first part still has two small factors. The remainder has two displacement factors and uses only fixed-collar bounds on $a$. This proves the quadratic replacement, without using a small bound beyond the slab. The divergence, metric and transport equations now hold with $v$ unchanged, reference coefficients and pulled sources to quadratic errors, since each coefficient change multiplies a small factor. Angular integration by parts gives the stated $E_n$ in any fixed derivatives. One must use (1) **before** replacing fields in a Lie bracket with a term of order one.


## 3. Independent metric calculation

Let $m$ parametrize the reference meridian by transport under $X$ and put $dl=a\,dm$. Then $X\log a=-\ell k$, $T\log\ell=q$ and $T=a^{-1}\partial_m$. In the order $(m,\phi,\psi)$ use
$$
 G_0=\operatorname{diag}(a^2,\rho^2,\ell^2),\qquad
 v^i=((y-Lu)/a,u,d/\ell),\qquad P^i=(1/a,\omega,0).
$$
Here $G_0$ denotes just the metric matrix in this calculation. Form
$$
 E=v^j\partial_jG_0+G_0\,\partial v+(\partial v)^tG_0,\qquad
 (E+\sigma G_0)P=-(h/b)(0,0,1)^t,\qquad
 \operatorname{tr}(G_0^{-1}E)=-2\sigma .
$$
Use $Td=e-\omega Dd$ and $Xu=s+cB_0Dd$ as definitions. Solving the four equations for $Ty,Tu,Xy,Xd$ gives (4), including $Q=-(1+\eta)/2$, the source $-\omega\sigma$ in $Pu$ and $f\sigma/2$ in $Xd$. The calculation in [rows.py](rows.py) starts from this coordinate metric. It uses free coefficient derivatives apart from explicit product, profile and metric rules. In particular no equilibrium equation is imposed on the reference away from the join.

Since $[X,T]=\ell kT$, put $\mathcal B=\ell k P+m_sD$. Resolve $XPy-PXy=\mathcal B y$ for $Pe$ (coefficient $c$ in $Xy$), use $Xe=PXd+\mathcal B d$ and $Ps=XPu-\mathcal B u-P(cB_0Dd)$. Commuting on $e$ gives the constraint. With $P\sigma=-CD\sigma$ the added terms having $X\sigma$ or $CD\sigma$ in these three rows are precisely those in (15). In the constraint the only second angular derivatives of the source have coefficient
$$
 -f B_0 Q-f(\omega+C/2)C
 =\tfrac12 f\big(\rho^{-2}+(\omega+C)^2\big)=(Q/c)g_c.
$$
The remaining coefficient on $X\sigma$ has no $D,C$ or derivative of $C$. The coefficient on $\sigma$ has degree at most one separately in $D$ and in the joint collection $C,TC,XC$. The script checks these identities symbolically. It also checks the $JD$ coefficients on $u$ in $Pe$ and on $s$ in row zero. The latter has no higher power of $D$. The constant terms are real. This is why either pivot works for **every** fixed $n\ne0$.

In the homogeneous calculation use $Ph=0$, $w=Xh+A Xs$, $r_h=A Xh$. The script solves for $Xh,Xs$ using $A\ne0$ here. It computes
$$
 Pw=-m_sDh+A(XPs-\mathcal B s),\qquad Pr_h=-Am_sDh .
$$
The exact coefficient on $w$ is $p_u$ and the six equations for $U$ have no $w,r_h$. Scale the columns as in [rotation §3](../rotation.md#3-meridian-estimates-at-high-frequency). The code obtains the $\lambda$ term $M_1$ and constant term $M_0$ of the transport, and the weights five and four $C_5,C_4$ of the constraint. In particular $C_5=Js+Hw$, $C_5M_1=0$. The weight-five part of row one is
$$
 L=T C_5+C_5M_0+C_4M_1 .
$$
On $y,d,u,e$ I obtain the stated $L_f$, and the $h$ pivot is $JI'$. As a direct check of the slow factor, take $s=-H/J$, $w=1$, $h=r_h=0$, $y=e=0$, $d=A^2\chi Hs/\Delta$, $u=-A\beta Hs/\Delta$. This is in $\ker M_1\cap\ker C_5$. Substitution gives
$$
 L=TH-(H/J)TJ+A m_s H^2/J=J I'\mathcal G .
$$
The check clears $J\Delta$ first. The reduced system for [sources §2](../sources.md#2-transport-and-observations-on-a-varying-component) drops $Hw$ **before** the recursion. Its first differentiated row loses the contribution of $H$ times the $w$ transport. This leaves the same leading six-column matrix at the join because $H$ has zero jet there. Equality off the join is unnecessary.

## 4. Rotation estimate with errors

Use $\mathcal E_n$ of [rotation §1](../rotation.md#1-the-rows) on the entire slab and take any fixed excess angular decay needed below. If the sources and their required derivatives have this bound, replace $h,r_h,\sigma$ by zero, keeping the homogeneous columns for inversion. The change in $w$ is negligible too. The rows and transports used below involve only boundedly many derivatives. All exponents of $N$ lost in these operations are fixed.

For the transverse estimate, at a zero of $H$ the unshifted equation for $Pe$ gives $|u|\lesssim N^{1/2}Y_*+\mathcal E_n$ by the $nJ$ imaginary part. Transport by $P-p_u$ costs bounded modulus and adds at most $CNY_*+\mathcal E_n$. The degree bounds for the four transverse rows were checked in the script with $Pe$ kept as a datum in $P(Xe)$. Dividing by the four weights bounds the derivatives by $C(NY_*+\sqrt N\sup |u|)+\mathcal E_n$. Integrating at fixed $m$ and taking the supremum gives (7) by Gronwall. The starting data vanish at zero. This covers $N^{3/2}\epsilon\le1$, and later permits an $N^{-2}$ displacement.

For the other modes, the first six row orders are $5,5,6,7,8,9$ by §3. After row zero eliminates $s$, rows 2 through 5 on the first four columns are $L_f M_f^i$ for $1\le i\le4$. The two forms in $L_f$ have determinant $\Delta>0$. On $(d,u)$ the square has off-diagonal product $\beta J B_0<0$ and equal diagonal. Thus any real unit row and its second iterate span this plane's dual. Compactness and invertibility of $M_f$ give a uniform inverse for the four iterates of a unit row. With the two separated pivots the loss for this leading inverse is at most $C/|\widehat S|$, since $|L_f|\gtrsim|\widehat S|$. On the join $q=-(1+\eta)t$ gives $\widehat S=-2(1+\eta)t$, with just two simple zeros. Smooth persistence and compactness give the distance bound in (9).

On $d_*\ge K_0/\Lambda$ the matrix perturbation can be absorbed. Only $Pw$ contains $w$ in transport, so its raw constraint column iterates by $T+p_u$. This proves (9) pointwise with $|W|$. The two short excluded arcs have length $O(1/\Lambda)$. After removing the unit phase the closed $U$ system grows by a bounded factor on each, and so does the full system. Integrating $d_*^{-1}$ gives the logarithm in (10), with each excluded arc costing $O(1)$ times $H_5 W_*+\mathcal E_n$. For propagation from any point use the pointwise estimate with $|W|$ in (8) on good arcs. Its exponential costs only $N^{O(1)}$. There are boundedly many arcs.

At the last level put $a_H=\sup|H|$. The calculation with $L$ in §3 gives the $h$ component of the leading inverse on the $W$ column. The exact error of that inverse is $O(\Lambda^{-1}d_*^{-2})$ by the inverse difference identity, the column error $O(\Lambda^{-1}H_5)$. This yields (11). If $a_H\ge N^{-10}$, integrating $(H/J)'_l=I'\mathcal G-A m_s(H/J)^2$ from a zero shows $\|\mathcal G\|_\infty\gtrsim a_H$ for small collars. Circle interpolation with enough fixed derivatives bounds $H_5+\|T\mathcal G\|_\infty$ by $C a_H^{1-1/160}$. Thus a move of order $N^{-1/8}$ out of the bad set costs relatively $O(N^{-1/16})$ while the relative error on $|W|$ costs $O(N^{-3/16})$. This gives polynomial control at one point, hence throughout that meridian.

Otherwise $N^{-2}<\epsilon$ and the difference in the two lifted return phases is between $c/N$ and $C/N$ in absolute value. One level has $|1-e^{in\Theta}|\gtrsim1/N$. Interpolation and bounded transverse derivatives give $H_5\lesssim N^{-5}+N^{-2}$ there. The identity
$$
 |1-\varrho e^{in\Theta}|^2=(1-\varrho)^2+\varrho |1-e^{in\Theta}|^2
$$
with $\varrho$ bounded above and below justifies absorption using (8) and (10). Recover $Pe$ from (5) and use (7) across at most $N^{-2}$. This proves the required polynomial bound in both cases without tracking components of the zero set of $H$. No displacement specific to a harmonic is made until the source bounds hold throughout the slab.


## 5. Components and an exact phase calculation

Use $\mathcal O$ of [sources §1](../sources.md#1-components-and-uniform-errors). A nonzero transverse jet of $\sigma_a$ gives a coefficient $(k,n)$ with $n\ne0$, nonzero on a punctured neighborhood. Angularity forces $r=-k/n$ there. Overlaps have the same $r$ by testing at a varying level. Continuity gives (12) throughout the component, including finite-order zeros. Every lower endpoint is flat for $\sigma_a$, also at zero. Since $K_r$ commutes with $Y$ and kills $p'\sigma_a/F_B$, $K_r h_a=0$ by irrational density and zero mean on the torus. On the complement the right side of $Yh_a=p'\sigma_a/F_B$ is flat. In each marked mode with $n\ne0$, the divisor is nonzero or has a simple zero by actual shear. Division therefore preserves flatness of these smooth coefficients, and the entire $n=0$ part vanishes by the action average. This argument uses no uniform bound on small divisors. Fourier uniqueness at each order suffices.

The average of $\log F_B$ along $Z$ on the component has vanishing $\theta$ derivative by (12). The difference from the average is a zero-mean primitive of $\sigma_a$. Its pullback satisfies (2) in all fixed derivatives, since integration along $D$ is bounded on zero-mean functions and commutes with transverse derivatives. This controls $T(F_B\circ G)$ and thus $H$ on the component even on a slab ending inside the component. In particular $Hw$ is a quadratic error under any fixed differentiations within the component.

Here is an independent way to obtain the triangular observation. On a fixed meridian cut write the marked angles after pullback as
$$
 \theta\circ G=\theta_*(\psi,m),\qquad
 \beta_B\circ G=\phi+\gamma_*(\psi,m)
$$
using smooth lifts. This follows exactly from $G_*D=Z$. For a real trial $r$ define
$$
 S=r\theta_*-\gamma_*,\qquad \widehat C=TS-\omega,\qquad
 Q_* = S(\psi,m)-S(\psi,m_0)
$$
where the base $m_0$ is fixed under $X$. Then $G_*(T+(\omega+\widehat C)D)$ in the marked coordinates is $(T\theta_*)K_r$. Consequently on a component of this slope,
$$
 P\sigma=-\widehat C D\sigma,\qquad
 Ph=-\widehat C Dh,\qquad
 \sigma_n(\psi,m)=e^{-in Q_*}\sigma_n(\psi,m_0).
$$
Every surviving mode has $nr\in\mathbb Z$ by the original marked Fourier support. This holds also for $h_n$. Differentiating the **exact** last expression twice gives
$$
 e^{in Q_*}V(m)=
 \begin{pmatrix}
 1&0&0\\
 -j&1&0\\
 j^2-X^2Q_*/(D b_r^2)&-2j&1
 \end{pmatrix}V(m_0),\qquad j=XQ_*/b_r .
$$
All normalized quantities have bounded derivatives independently of $r$ because $S$ is affine in $r$. On the known side $T\theta_*=\tau_0 |B_*|^2/b$ and $T\gamma_*=q_B T\theta_*-\omega$, so $\widehat C=C$ there and in the full joining jets. In particular this calculation yields the same limiting geometry and transverse derivative test at the join. It would also suffice to use $\widehat C$ throughout (14)–(29), with (3) retained. In that version the source phase equation has no error at all.

**Check of the submitted $C$.** In marked coordinates $\partial_\theta^j\sigma_a=(-r)^j Z^j\sigma_a$ on the component. Taking the bounded zero-mean $Z$ primitive $j$ times controls $b_r^j\sigma_a$ in (2) for every fixed $j$. The estimate applies to transverse derivatives because the component slope is constant and the bounds in §2 cover complete actual levels with uniform coordinate norms. The identical argument applies to $h_a$. Moreover $G^*Y-B_*/|B_*|^2$ satisfies (2) and $G^*Z=D$ exactly. Thus (14) follows from $K_r=Y/\tau_0+(r-q_B)Z$. Any fixed number of slope factors on the $\sigma$ equation error can be absorbed even after fixed differentiations. Commuting twice gives (17) because
$$
 PX\sigma=-D(CX\sigma+J_c\sigma),\qquad
 PX^2\sigma=-D(CX^2\sigma+2J_c X\sigma+(XJ_c-\ell kJ_c)\sigma)
$$
modulo errors of the same class. Alternatively take $Q_*=\int(\omega+C)\,dl$ for this transport. Its first two $X$ derivatives are $\int J_c\,dl$ and $\int(XJ_c-\ell kJ_c)\,dl$ since $X\,dl=-\ell k\,dl$. The exact homogeneous matrix above becomes precisely (18). The dephased inhomogeneous terms retain arbitrary slope decay **in values** by integration over bounded length. Only the coefficient matrices will be differentiated.

## 6. Uniformity of the observations

Work on one component, with the six fields $U$ and three normalized fields $V$ of [sources §2](../sources.md#2-transport-and-observations-on-a-varying-component). The transport into $U$ from $V$ costs $O(b_r)$ because the largest new entry is $X\sigma/\lambda^2$ in the $e$ equation. After removing the scalar $-DC$ the $V$ transport has bounded coefficients. The $Hw$ term was omitted first. In iterating the reduced constraint, $U$ errors are multiplied only by homogeneous rows independent of slope. The potentially large multipliers land on the errors of (17), which have arbitrary inverse slope powers. The same holds for $CD E_\sigma$ from forming the initial constraint. Differentiating these errors a fixed number of times in the original coordinates is legitimate by §5.

With $\mu=b_r D$, put $\widehat B_i=B_i/\mu^{i+2}$ for the normalized observation on $V$. For any fixed derivative count the initial row is
$$
 \widehat B_0=(Q/c)(g_c/b_r^2,0,1)+O(|\mu|^{-1})
$$
by §3. In each recursion,
$$
 \widehat B_{i+1}=-(C/b_r)\widehat B_i+\mu^{-1}(T\widehat B_i+\widehat B_i L_2)+\mu^{-i-3}A_i L_1 .
$$
Here the second term costs $O(|\mu|^{-1})$ in the desired norm if the preceding row is bounded one derivative higher. The last costs $O(\Lambda^{d_i}b_r/|\mu|^{i+3})$, with $d_i=5,5,6,7,8,9,10$ as in (19). A finite induction starting with enough derivatives proves (19) including at fixed $n$ as $b_r\to\infty$.

Fix evaluation points off the joining turns and hold their $m$ coordinates fixed. After division by $\lambda^{d_i}$ the six homogeneous rows for $0\le i\le5$ have a uniform inverse for sufficiently large $N$ in a short fixed collar, by §§3–4 at the join. Differentiating the inverse only inserts bounded matrices in each fixed norm. The corresponding $V$ columns cost at most $\Lambda^5 b_r^7$, attained in the bound for $i=5$. After substitution into row 6 divided by $\mu^8$, the cost is
$$
 \Lambda^{10}\Lambda^5 b_r^7/|\mu|^8=1/(\Lambda b_r).
$$
This proves (20) in $C^{18}$, retaining the entire correction in the matrix. The trial matrices for fixed $r$ are defined on a full collar even when the equations hold only on the short component. Multiplying each observation by its unit phase leaves the triangular coefficient of §5 on the base data. No rapidly oscillating factor remains in the determinant, and no bound on a transverse derivative of an error after dephasing is needed.

For the joining geometry, $Q_*$ changes by $2\pi r$ minus a fixed multiple of $2\pi$ in one circuit, by the marked winding with positive poloidal orientation. Thus $\oint J_c\,dl=0$ at the join for every real $r$. To verify (22) use the unit-strength variables there and write $U_0=K_0-xP_0/2$, $g_0^2=x-A^2$. I obtain
$$
 X\log(\rho g_0)+\ell k=2xU_0/g_0^4+(xP_0-AA')/g_0^2 .
$$
Applying $X-\ell k$ to $(A+\zeta x)/(\rho g_0)$, then multiplying by $\rho g_0^5/x$, gives
$$
 (\zeta'-P_0\zeta)g_0^4+(1+A\zeta)\big(A'g_0^2+A(A^2P_0-2K_0)\big).
$$
The positive scaling leaves $\omega+C$ unchanged and rescales $J_c,g_c$ by inverse first and second powers of a flux factor. The formula depends only on $x$ on the join. By reflection the integral on either half vanishes. The other quantity is
$$
 g_c/b_r^2=(\zeta/b_r)^2/g_0^2+((1+A\zeta)/b_r)^2/g_0^4 .
$$
The squared numerators cannot both vanish on the compact semicircle of normalized directions, including its endpoints. Thus the two turn values have a uniform gap. The constant coefficient of the preceding polynomial divided by $b_r$ is nonzero at alignment and at both infinite slopes since $A(2K_0-A^2P_0)\ne0$ and $\tau_0\ne0$. There is a point strictly between turns with nonzero integrated $J_c/b_r$ in each of these cases. This proves the three-row independence after removing the scalar factors. Perturb the evaluation points off the turns **before** fixing a mode threshold. The base stays at the original turn and is transported by $X$.


## 7. High frequencies on arbitrarily many components

At alignment $r=q_B(0)$ the three scalar factors $(C/b_r)^6$ each vanish to order six, since $q_B'\ne0$ and the other factors are units. By §6 the remaining determinant is nonzero there. The limiting determinant is real with nonzero transverse derivative of order 18. Uniform $C^{18}$ convergence therefore gives the same sign and a uniform lower bound in modulus for that derivative of the real part on a fixed neighborhood of alignment and a short fixed collar. The entries and adjugate are uniformly bounded.

Take $d_F=F^{1/80}$. When the component reaches more than $18d_F$ backward, a difference of order 18 equals an integral of the signed derivative on a cube of side $d_F$. Some node therefore has modulus at least $c d_F^{18}$. Invert at that node and move the base values back by (2), using up to three transverse derivatives of $\sigma$ and angular integration by parts. This costs at most
$$
 C_m N^{-m}\left(F^{2-1/160-18/80}+F^{1-1/160+1/80}\right).
$$
For a shorter backward distance start with zero data at the lower endpoint and use only the second term. This proves (23) by (18), including a last torus cutting through a component. The argument works with the exact phase of §5 as well. This independently verifies the [alignment test proposed in M186](../../M186/review/modes.md#a-shorter-check-at-alignment-using-three-points) up to the asserted source estimate. X186 does not need a second determinant stencil on the vector fields.

On the compact complement of that neighborhood $|C/b_r|$ is separated from zero after shrinking. At the turns the limiting two rows on columns 0 and 2 have a uniform inverse after removing their scalar factors, and column 1 vanishes. First move slightly off the turns, then shrink the collar and increase the frequency threshold. This gives (24) with any preassigned small $\delta_1$. This selection order permits constants in (20) to depend on the fixed off-turn points. In the resulting inequality use only the base curve, where $\mu$ is independent of level and
$$
 V_0'=\mu V_1,\qquad V_1'=\mu V_2 .
$$
On a component segment of length at least $2/|\mu|$, Taylor over a step of modulus $1/|\mu|$ toward the longer side bounds $\sup|V_1|$ by $2\sup|V_0|+\sup|V_2|/2$. Otherwise $V_1=0$ at the lower end and integration gives $2\sup|V_2|$. Thus (24) absorbs on every segment with a uniform constant. The triangular formula then controls all meridians. This includes zero outer pairing, with no nontriviality condition on $J_c$ here.

Both bounds cover the whole slab since $\sigma$ vanishes on the complement of $\mathcal O$. For $h_n$ apply (3) on a full meridian from any starting point. Its divisor is $|1-e^{in\Theta}|$. Of two levels separated by $F^{1/320}/N$, one has divisor at least $c F^{1/320}$ by the derivative bounds. There is room in the slab by flatness. Equations (2) and (23) give the two exponents $1+1/160-1/320$ and $1-1/640+1/320$ after returning to the original level. Both are at least $1+1/640$. This displacement may now cross components since the equation, bounds and unknowns are global. To get derivatives of order $j$, take grids of mesh $F^\delta$ with $j\delta<1/1280$, using Taylor order $m'$ such that $\delta(m'-j)>1+1/1280$. The derivatives of order $m'$ are bounded with arbitrary $N^{-m}$ by smoothness. This yields the input of §4. Only the necessary finite derivative count is used.

## 8. Frequencies below the fixed threshold

Fix $n\ne0$ there. On each level $\xi$ use $Y_0,E_\xi$ from (25), taking the departure on the subslab ending there. When the sources have zero jets in this mode the estimate follows from the single-meridian $u$ bound and transverse rows of §4. Otherwise $nr\in\mathbb Z$ on this component. Products with $H$ in $Pe$ and the discarded $Hw$ are quadratic by §5. The two pivots of §3 give (26) and the possibility of solving for $s$. The transverse degrees in §3, with $Pe$ kept as data, give (27). In particular the additional $P(Xe)$ term can use $P\sigma$ just once and costs at most $C_n b_r^2|\sigma|$ plus a uniform error.

For $b_r$ large, $|C|\gtrsim b_r$. Equations (14) and (26) bound $|u|+|h|$ by $C_n(Y_0+b_r V_*+E_\xi)$. Row zero has coefficient $inJ+\text{real}$ on unscaled $s$. Its source costs $O_n(b_r^2 V_*)$. This gives (28) without a large-$N$ inverse. At either infinite direction the triple in §6 is invertible including the scalar factors. In row 6 divided by $\mu^8$ the homogeneous coefficients are $O_n(b_r^{-8})$ and the source row differs from its leading form by $O_n(b_r^{-1})$. Integration errors in (18) can retain $b_r^{-8}$ since the transport errors retain **any** fixed inverse slope power. Using (28) gives
$$
 V_*\le C_n\big((b_r^{-1}+b_r^{-6}) V_*+b_r^{-8}(Y_0+E_\xi)\big).
$$
This implies the bound on $b_r^2 V_*$ in the submission, uniformly on the large-slope components for this mode.

Only finitely many other slopes are visible. On a meridian solve the two scalar equations for $u,X\sigma$ with forcing bounded by $C_n(Y_0+E_\xi)$. Their homogeneous multipliers are $E_0,E_1$ of (29). In the rotational joining jets normal force gives $N_\perp\log b=k-(p'+AA'/\rho^2)\rho/b$, hence $j_u=(A'\Phi+A p')/b^3$. There $\chi=0$, $q+(1+\eta)t=0$, $p_u=2g$ and $\alpha=-g$. The constant coefficient of $u$ in $cPe$ is $-3g j_u-Tj_u=0$ in jets. Since $Jc/Q=2P_0/b^2$, the multiplier ratio in (26) after dividing by $(Q/c)E_1$ equals (29) to flat error. For a nonaligned slope its values at two sufficiently close fixed points differ on the join. For an aligned slope the derivative of the phase difference in $\xi$ there is nonzero because $XC$ has one strict sign. This gives separation $\gtrsim_n \xi$ even in that case. Estimate $h$ from (14) directly using $|\sigma|\le Y_0$, so the loss of $\xi^{-1}$ occurs only once. The finite list permits a common collar.

The five transverse derivatives in (25) are of globally smooth functions flat at zero. Integrate along $X$ before taking suprema. With $0<\gamma<1/2$ and any fixed $M$,
$$
 E_t\lesssim F_\epsilon^{3/2} F_t^{1/2-\gamma}\lesssim_M F_\epsilon^{3/2} t^M .
$$
The integral operator with kernel $C_n/t$ costs $C_n/M$ on the finite weighted supremum of $\xi^{-M}Y_0$. Choose $M>C_n+2$. This gives the stated bound for $Y_0$, hence $u=O_n(\xi^{M-1}F_\epsilon^{3/2})$. No matching of separate growth estimates at infinitely many endpoints is involved.

Finally choose slabs cut at a maximum of $|v|$ as in [proof §2](../proof.md#2-the-rotational-jet-and-the-departure). At the last level the finitely many low modes are $o(F)$, the high modes are summably $O(N^{-m}F^{1+1/1280})$ by §§4 and 7 with adjusted angular decay, and the rotating mean is $O(F^{2-\gamma})$. The bounded frame gives $F=o(F)$ along any positive sequence. Thus $Z=R$ on an actual collar. This proves the local assertion in the last case and precludes a first frontier in either direction.
