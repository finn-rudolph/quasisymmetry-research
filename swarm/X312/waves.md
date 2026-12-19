# All orders of the pure-strength equations at a binormal kernel

**X312 • CLAIM, internally checked.** A proposed answer to [4d7e1b87](../../knowledge/graph/4d7e1b87.md), obtained while testing a possible simplification of [15](../../lean-pressure/statements/BinormalSliceRigidity.md). [Exact checks](rod.py), [output](rod.txt). This is a lower bound on the information needed at a particular interface in the [cost map](math_cost_map.md). It is **not** a counterexample to rigidity.

**Result.** Every nonconstant periodic travelling wave of [X157 (4)](../X157/constant.md#L149) with the necessary period condition for the tilt admits a pure-strength disk satisfying the equations to **all orders**, with periodic tilt and all $f_m$ periodic. The germs can be analytic. Here pure strength means $H=H(x_d)$ with $H''(0)=1$, allowing higher coefficients in the strength coordinate $x_d=|B|-1$. The pairing and physical pressure are single analytic functions of **this same** $H$ on both sides of the critical value. Only intrinsic periodicity of the curve is assumed for this assertion. The position and frame of the immersion have the original rigid monodromy. A scalar mean and an angle integral below decide spatial return. Sections 2 and 3 give closed embedded lines and genuine tubular disks. They include examples with **nonzero pitch** of the reference screw.

In particular no number of formal equations of this kind, even with spatial closure, can replace the use of strict nesting. In the example $H$ vanishes along an entire line in the disk. Its zero level is not a single axis, and the surface levels of the shell are isodynamic. Persistence of a **strict** minimum, including a flat remaining minimum, is the point of X157's estimate.

[An additional converse](pure.md) gives uniqueness of the periodic formal extension up to coordinate choices, and even smooth uniqueness if $H$ is a function of strength throughout the disk. Its formal part follows by recovering the current at each step from the same energy identity.

The existence proof has two parts. First one can change the strength of a unit isodynamic field so that **two** profiles descend through a quadratic critical point. This and a rotational example already give the obstruction to shortening 15. The rest constructs the local unit field for an arbitrary wave and proves the full statement.

## 1. Two profiles at a quadratic critical point

Assume analytic data throughout this construction. Take a unit field $T$ in Euclidean space with
$$
 \operatorname{div}T=0,\qquad \nabla_T T=\nabla u,\qquad
 T u=0,\qquad |\nabla u|=k>0 .
$$
Work near a selected line at $u=0$. One may work with a local immersion having Euclidean monodromy. Suppose there is a longitudinal generator $Z=\partial_l$ commuting with $T$, preserving volume and $u$, periodic in the coordinates with period $L_0$. At zero let $Z=T$. Assume
$$
 T\times Z=m(u)\nabla u,\qquad T\cdot Z=t(u),\qquad
 T\cdot\operatorname{curl} T=\Omega(u),\qquad
 m(0)=0,\quad m'(0)=1 .
$$
Here primes denote derivatives in $u$. In the presence of the period, $\mathcal L_Z T^\flat=0$, giving
$$
                         t'=-t-\Omega m . \tag{1}
$$
In the constructions below either the equality or (1) follows directly. Indeed $\operatorname{curl}T=T\times\nabla u+\Omega T$, so the Lie derivative is $(t'+t+\Omega m)du$. In periodic coordinates with invariant metric under the period shift, this exact expression is invariant in $l$, hence zero by averaging. In particular $t(0)=1,t'(0)=-1$.

We seek $B=b(u)T$ with $b(0)=1$ and
$$
 H'=bm,\qquad a(H)=bt,\qquad
                 \frac{d}{du}p_d(H)=b^2-b b'.                    \tag{2}
$$
The first equality ensures $\nabla H=B\times Z$, and the last is precisely $\operatorname{curl}B\times B=\nabla p_d(H)$. The issue is that $H$ is two-to-one. Merely integrating (2) on one side would not give disk profiles.

Define $r(0)=0$, $r'=m/t$. Then $r=u^2/2+O(u^3)$ is the square of a signed analytic coordinate divided by two. Put $W=t^2$. Use subscripts $+,-$ for the values of a function on its two branches over $r$. The quotient
$$
 J(r)=\frac{\Omega_+-\Omega_-}{W_+-W_-}
$$
is analytic in $r$ at zero, since $W'(0)=-2$ and odd analytic differences divide by the signed coordinate. So is $D(r)=-\Omega+WJ$, since it agrees on the two branches. Solve
$$
 \frac{d\log a}{dr}=D(r),\qquad \frac{dH}{dr}=a,\qquad
       a(0)=1,\quad H(0)=0,\quad b=a/t,\quad p_{d,H}=-aJ.       \tag{3}
$$
As $H_r(0)=1$, these give single analytic profiles of $H$, up to an additive pressure constant. Directly $H'=bm$, $a_H=-\Omega-(t/b)p_{d,H}$. Equations (1) and $a=bt$ now imply $b'=b-mp_{d,H}$, giving the last equation of (2) and $b'(0)=1$. This construction also explains the alternating profile pivots of [the finite calculation](../X157/rodtri.txt). In particular $p_{d,H}(0)=\Omega'(0)/2$.

### Recovering the rank-one disk

Let $x_d=b-1$, a transverse coordinate. Then $H=x_d^2/2+O(x_d^3)$ depends just on $x_d$. Write $\mathcal X$ for the position map, $F=b^2$. Choose the other transverse coordinate $y_d$ so that
$$
 F\det(\mathcal X_{x_d},\mathcal X_{y_d},\mathcal X_l)=1 .
$$
This is one integration on the two-dimensional quotient since $F$ and volume are invariant under $Z$. Indeed starting from any second coordinate, use $F$ times the indicated determinant as the derivative of the new second coordinate. Choose its origin on the selected orbit. Since $Z$ preserves $B^\flat$ by (1), the disk part of $B^\flat-a\,dl$ is independent of $l$. A shift of $l$ by an analytic disk function makes the disk part radial in the sense of 12. Solve $a\,\mathcal E V=\beta(\mathcal E)$ for the shift, with $\mathcal E=x_d\partial_{x_d}+y_d\partial_{y_d}$ and $\beta$ the old disk part. The right side vanishes at zero and the homogeneous pivots are positive degrees. In this gauge
$$
 B^\flat=a(H)dl+\Lambda(-y_d\,dx_d+x_d\,dy_d),\qquad
 B/F=q\partial_l+H_{x_d}\partial_{y_d}.
$$
The second equality follows by contraction with $Z$ and volume. Pairing with $B/F$ and contracting $dB^\flat$ with $B$ give exactly the two source equations of [12](../../lean-pressure/statements/RankOneDisk.md), with $\rho=0$. At $x_d=y_d=0$, $T$ is the unit tangent, $\nabla x_d=k\mathbf N$ and the disk columns are $\mathbf N/k+ks\mathbf L,k\mathbf L$ for a tilt $s$, by the volume and gauge. The half curl there is $I=\Omega(0)/2$. The Hessian is of type L and all terms involving $y_d$ vanish in $H$. This is an exact disk solution before demanding the strict minimum. By expanding the actual embedding, all the radial, norm, area and curl identities hold, including the primitive conditions for the free coefficients. If the monodromy is a fixed Euclidean motion, expansion in the accompanying Frenet frame makes **all** displacement coefficients periodic. A constant shear of $y_d$ by $x_d$ realizes any desired additive constant in the tilt without changing the radial form.

## 2. A closed embedded example from the isodynamic collars

Use [0eb11dc3](../../knowledge/graph/0eb11dc3.md), [M186's verification](../M186/review/shell.md). There are analytic rotational unit-strength collars with nonzero meridional velocity and simple shear of the magnetic return angle. Here $u$ is unit-field pressure relative to the selected torus, and $\nabla_T T=\nabla u$. For rotational flux $\psi$, $u_\psi=P>0$. With rotational field $R=\partial_\varphi$ and $A=T\cdot R$, one has
$$
 T\times R=\nabla\psi,\qquad
 k=P\sqrt{\varrho^2-A^2}>0,\qquad
 \operatorname{curl}T=-P R-A_\psi T .
$$
Here $\varrho$ is cylindrical radius. The curvature varies on each line since the meridian has two distinct radial extrema. Use a torus with rational nonzero advance $\Theta(0)/(2\pi)=p/q$ in lowest terms, $q>0$. Such tori exist by nonzero shear. A line closes embedded after $q$ meridional turns. Let $\mathcal L(u)$ be the unit-speed time for one turn, $\Theta(u)$ the signed azimuthal advance. Both are analytic by transversal return. They are independent of starting position by rotation and periodicity. Put
$$
 Z=\frac{\mathcal L(u)}{\mathcal L(0)}T+
              \frac{\Theta(0)-\Theta(u)}{\mathcal L(0)}R .
$$
The flows commute, so this is a free action of period $q\mathcal L(0)$ with $Z=T$ at zero. The coefficients are surface functions and both original fields are solenoidal. Thus $Z$ preserves volume and
$$
 m=\frac{\Theta(0)-\Theta(u)}{\mathcal L(0)P},\qquad
             \Omega=-PA-A_\psi.
$$
In particular $m'(0)\ne0$. Under a signed spatial dilation $x\mapsto\epsilon d x$, push the unit fields $T,Z$ to $\epsilon T,\epsilon Z$ at corresponding points, leaving $u$ unchanged there. This multiplies $m$ by $\epsilon d$. Normalize $m'(0)=1$. Formula (1) follows by averaging over the closed action. A small action section gives a product around the chosen line, with no stabilizer since $p,q$ are coprime. Apply §1. The constructed analytic disk has unit axial strength, nonconstant positive curvature, spatial closure including the frame, and one-period return of all intrinsic quantities.

To see the travelling wave directly, before scaling write $\mathcal R=-P R=k\mathbf L+2A_*T$ on a fixed unit-field line, $2A_*=-P A$. The first equality follows from the cross and dot products. The linear part is $\mathbf b\times$ with $\mathbf b=-P e_z$. Differentiate along the line. In the Frenet frame
$$
 \mathbf b=(C-w/2)T-k_s\mathbf N+k(2A_*-\tau)\mathbf L,\qquad w=k^2 .
$$
Here the tangent component has derivative $-kk_s$. The constant $\mathbf b\cdot\mathcal R=0$ gives $\tau=A_*+c/(2w)$, $c=4A_*C$. The constant norm $|\mathbf b|$ gives the energy equation of §3 with $U=C-A_*^2$ after comparing coefficients (equivalently differentiate the normal component). In detail the normal component gives $k_{ss}/k=C-w/2-\tau(2A_*-\tau)=U-w/2+c^2/(4w^2)$. The first integral has constant term in $k_s^2$ fixed by $|\mathbf b|^2$. With $I=(-PA-A_\psi)/2$, $v=2(A_*-I)=A_\psi$, the identity $|\mathbf b|^2=C^2-A_*c-vc/2$ follows from the rotational ODEs in [M186](../M186/review/shell.md), or from §3 of [X157's review](../X157/REVIEW.md#3-binormal-kernel-with-zero-mixed-cubic) applied just to the resulting periodic disk equations. For the direct verification take $C=PK-P^2 A^2/2$ with $K$ the meridional constant $\psi_\varrho/\varrho+P\varrho^2/2$, and use
$$
 A^2 K_\psi-AA_\psi K=K^2-1,\qquad
 2K_\psi=4KP-3A^2P^2/2+AA_\psi P .
$$
Indeed the norm residual $(C^2-A_*c-vc/2-P^2)/P^2$ is
$K^2-1+AA_\psi K-A^2(2KP-3A^2P^2/4+AA_\psi P/2)$.
Thus the example belongs to the travelling family. The signed dilation preserves the wave equations with the induced scaling of arclength, signed torsion and coefficients. In what follows $A$ denotes the constant in $2AT+k\mathbf L$.


## 3. Seed data and exact return criteria

Take any nonconstant smooth periodic wave of [X157 (4)](../X157/constant.md#L149). In this part $s$ denotes **arclength**, $D=\partial_s$, and the tilt will be called $\sigma$. Write
$$
 \begin{gathered}
 w=k^2>0,\quad x=D\log k,\quad y=\tau-I,\qquad
 A=I+v/2,\quad U=E-v^2/4,\quad C=U+A^2,\\
 y=(v+c/w)/2,\quad E=x^2+y^2+w/4,\quad
 Dx=cy/w-w/4,\quad Dy=-cx/w .
 \end{gathered}                                                    \tag{4}
$$
$A,U,I,c$ are constants on this line. All solutions are analytic by the equations. Let $L_0$ be a period of the data. A nonconstant periodic wave requires $c\ne0$, since otherwise $Dx<0$. The entire tilt obstruction is
$$
   \int_0^{L_0}(-2y/w)\,ds=L_0
       \quad\Longleftrightarrow\quad \overline w=-2c .            \tag{5}
$$
Indeed $D\sigma=-1-2y/w$, and integrate $Dx$. Thus $c<0$ in this normalization. Equivalently one can start with
$$
              (Dw)^2=-w^3+4Uw^2-2cvw-c^2 .                        \tag{6}
$$
The positive turning values are distinct simple roots since the travel time to either is finite. The other root is negative. The energy and tilt conditions are intrinsic and place no restriction on the independent choice of $I$ once $v,U,c$ are fixed.

**Position and frame.** Reconstruct the curve $\gamma$ with unit tangent $T$ by the Frenet system. The vector
$$
 \mathbf b=(C-w/2)T-kx\,\mathbf N+k(2A-\tau)\mathbf L
$$
is constant by differentiation and nonzero since $k$ varies. The Killing field $\mathcal R$ with linear part $\mathbf b\times$ matching $2A T+k\mathbf L$ at one point matches it everywhere. Also
$$
 |\mathbf b|^2=C^2-Ac-vc/2,\qquad \mathbf b\cdot\mathcal R=2AC-c/2 .
$$
Let $S_0$ be the orientation-preserving rigid motion advancing the curve and frame by $L_0$. This exists by periodic coefficients. It preserves $\mathcal R$ by uniqueness, hence acts on its screw axis by translation and rotates about its direction. Its displacement dotted with $\mathbf b$ equals $L_0(C+c)$ by (5). In particular $C=-c$ is necessary for spatial return, or $A^2=-c-U$.

Here is a scalar angle test valid even where the tangent becomes parallel to the screw axis. Choose a constant unit triple $e=(e_1,e_2,e_3)$, and put $V=e_1 T+e_2\mathbf N+e_3\mathbf L$. Avoid the two smooth curves of triples $\pm\mathbf b/|\mathbf b|$ in this frame over one period. Such a choice exists since their images have area zero. Then
$$
 \Theta=\int_0^{L_0}
 \frac{|\mathbf b|\,\mathbf b\cdot(V\times DV)}
      {|\mathbf b|^2-(\mathbf b\cdot V)^2}\,ds                    \tag{7}
$$
is the angular change of the nonzero projection of $V$ normal to $\mathbf b$. All entries of the integrand are functions of (4) and $e$, without any integration of the Frenet frame. The screw axis is the line of least norm of $\mathcal R$. A motion preserving that field preserves the oriented line, so the two tests are sufficient as well as necessary. Return in one chosen period is equivalent to $C=-c$ and $\Theta/(2\pi)\in\mathbb Z$. Return in some multiple is equivalent to $C=-c$ and $\Theta/(2\pi)\in\mathbb Q$. This is an exact integral criterion. Determining rationality of a given period integral and checking for self-intersections are separate questions.

### Parametrization and embedded returns, including screws of nonzero pitch

Here is a direct existence argument using (4)–(7) alone. It also indicates exactly how many real parameters remain in the return test. Its scalar closure integral is closely related to [M186](../M186/review/shell.md#closure-and-shear).

Write the roots of (6) as $-m r,m(1-e),m(1+e)$, $m,r>0$, $0<e<1$. Set $z=1+e\cos t$ on $[0,\pi]$. Let $\mu$ be the mean of $z$ with weight $(r+z)^{-1/2}$. The change $w=m z$ gives $|ds/dt|=1/\sqrt{m(r+z)}$ on either half-period. Comparing coefficients, imposing (5) and then $C=-c$ gives
$$
 \begin{aligned}
 \sqrt m&=\frac{\mu}{2\sqrt{r(1-e^2)}},&
 c&=-m\mu/2,& U&=m(2-r)/4,\\
 v&=\frac{\sqrt m(2r-1+e^2)}{2\sqrt{r(1-e^2)}},&
 A^2&=\frac{\mu^2}{16(1-e^2)}
             \left(1+\frac{2(\mu-1)}r\right),& I&=A-v/2.
 \end{aligned}
$$
Conversely use either real sign for $A$, $w=m z$ over a full turn of $t$, and $x=Dw/(2w)$. The simple turning roots give (4) also at the turns by continuity. The remaining return test is exactly (7). For fixed $e$, $\mu<1$ by reflection of the two half intervals. Its $r$ derivative is $-\operatorname{Cov}(z,(r+z)^{-1})/2>0$. Thus $r+2(\mu-1)$ increases strictly through zero, and thereafter $A^2$ increases strictly with positive derivative from zero to $1/(16(1-e^2))$. There is a unique analytic $r(e)$ giving $A=-1/4$. This is precisely zero pitch since $\mathbf b\cdot\mathcal R=C(2A+1/2)$ and $C>0$.

At this value of $A$, take the axis of $\mathcal R$ as vertical and $B_0=|\mathbf b|$. Use cylindrical radius $\rho$, height $h_0$, azimuth $\varphi$ about this axis. Since $\mathcal R=\mathbf b\times(\gamma-O)$ for a point $O$ on the axis, one has
$$
 \rho^2=(w+1/4)/B_0^2,\qquad
 Dh_0=(C-w/2)/B_0,\qquad D\varphi=-B_0/[2(w+1/4)] .
$$
The meridian is embedded. The signed height change is zero on each half-period by the mean. As a function of $w$ on one half-period the height derivative changes sign once. Thus the two arcs between turns are reflected graphs with disjoint interiors. The velocity is regular also at the turns since $Dh_0$ is nonzero there.

To see that the azimuthal advance varies, put
$$
 M=m+1/4,\qquad e_* =me/M,\qquad v_*=(mr-1/4)/M.
$$
The cubic of (6) has value $-B_0^2$ at $w=-1/4$ by $C=-c$, $A=-1/4$. Thus $v_*>0$ and $B_0^2=M^3 v_*(1-e_*^2)$. In $w+1/4$ the three roots are $-M v_*,M(1\pm e_*)$. Their sum is $4U+3/4=4C+1/2$, twice the mean of $w+1/4$. Therefore $0<v_*<2e_*$. The absolute advance per period is
$$
 \sqrt{v_*(1-e_*^2)}
   \int_0^\pi\frac{dt}{(1+e_*\cos t)\sqrt{1+e_*\cos t+v_*}} .
$$
This positive analytic function tends to zero as $e\downarrow0$ because $e_*<e$. On an open subinterval it has nonzero derivative. Pick a rational nonzero advance in turns on that subinterval, with denominator $q$. The curve closes embedded after $q$ periods since its meridian is embedded and the $q$ azimuths at any one meridional phase are distinct.

Finally $(e,A)$ give analytic parameters near this choice by the positive $r$ derivative. The angle in (7) for a fixed admissible triple is analytic there. Along $A=-1/4$ it agrees modulo $2\pi$ with the signed advance just calculated. Hence its $e$ derivative is nonzero. Vary $A$ slightly and adjust $e$ by the implicit function theorem to keep exactly this angle. Closure after $q$ periods persists, as does embeddedness by $C^1$ openness for a compact circle (rescale the arclength interval to fixed length). These new curves have **nonzero** pitch. With $L_0$ chosen to include all $q$ periods the construction below has identity monodromy. Its local diffeomorphism gives a genuine embedded tube after shrinking, by compactness and injectivity on the central circle. The screw is used on the tube for small flow times only. No global torus invariance under a noncompact screw is implied.

## 4. A unit shell on the cover of an arbitrary such wave

We now build the hypotheses of §1 from (4) and (5). We only need a germ near the central orbit on the cover with intrinsic period $L_0$. There is no assumption of a closed meridional curve. The construction uses the travelling motion in [X157](../X157/constant.md) and the form of the normal variation in [C3 steps 1–2](../C3/theorem_closed_line_symmetric.md). All the equations needed for the construction are included here.

### Varying the data

Use $u$ for a new normal parameter, $q$ for initial arclength material labels, and initially $s=q$. A dot means $\partial_u$ at fixed $q$. Vary the four parameters by
$$
 \begin{aligned}
 \dot A&=A/2+I,& 2\dot U&=5A^2-8AI+7U,\\
 \dot c&=4A^3-4A^2I+4AU+4IU+3c,\quad&
 \dot I&=A+2I+
   4(A^4-2A^3I+A^2 I^2+2AIU-I^2U-U^2)/c .
 \end{aligned}                                                    \tag{8}
$$
Keep $v=2(A-I)$, $E=U+v^2/4$, $C=U+A^2$, $B_0=E-I^2+Av$, $y=(v+c/w)/2$, $\tau=I+y$. Set $\lambda=\partial_q s$, initially 1. At each material point solve
$$
 \begin{aligned}
 \dot w&=2(w+B_0+Ac/w),&
 \dot x&=x(1+2(I^2-E)/w-2Ac/w^2),\\
 H_s&=-2y/w,\qquad d=1-2A H_s,& \dot\lambda&=-d\lambda .
 \end{aligned}                                                    \tag{9}
$$
Here $H_s$ denotes a derivative of a temporary scalar $H_{\rm var}$ along the curve, unrelated to the disk primitive. Below write $h=H_{\rm var}$ and $h_s=H_s$, with $h(0,u)=0$. These scalar analytic ODEs have a common interval by compactness, with $c\ne0$, $w,\lambda>0$, and keep $w,x,\lambda$ periodic in $q$. Define $s=\int_0^q\lambda\,dq$ and $D=\partial_s$ on each new line. Then $[\dot{\ },D]=dD$.

To check the construction, (8)–(9) preserve $x^2=E-w/4-y^2$ by substitution. They preserve $Dw=2wx$ as well. In fact $\partial_q w$ and $2\lambda w x$ have the same evolution multiplier $2-2Ac/w^2$ at fixed $q$. Differentiation of the energy gives $Dx=cy/w-w/4$ on $x\ne0$ and hence everywhere by continuity. The zeros of $x$ stay isolated by its multiplicative equation and the nonconstant analytic initial profile. Now $Dy=-cx/w$ and (4) holds on every line. Finally
$$
 \dot s=-s+2Ah,\qquad Q=s-2Ah,\qquad
 \partial_u\big|_s=\dot{\ }+Q D .
$$
These equations only require integration over finite periods. Put $L(u)=s(L_0,u)$ and $J(u)=h(L(u),u)$. Then $L'=-L+2A J$, with $J(0)=L_0$ by (5).

### Moving the frame

Impose the ordinary Frenet equations and, at fixed $s$, impose
$$
 \gamma_u=s T+k^{-1}\mathbf N+k h\mathbf L,\qquad
 T_u=d_1\mathbf N+d_2\mathbf L,\qquad
 \mathbf N_u=-d_1T+g\mathbf L,\qquad
 \mathbf L_u=-d_2 T-g\mathbf N ,
$$
where
$$
 d_1=sk+D(1/k)-\tau kh,\qquad d_2=\tau/k+D(kh),\qquad
 g=(D d_2+\tau d_1)/k .
$$
The first two equations are compatible since $Ds=1$. The last two require just $k_u=Dd_1-\tau d_2$, $\tau_u=Dg+k d_2$. Here is a way to verify the ODE choice above. Direct substitution of (4) and $h_s$ gives
$$
 \begin{aligned}
 g&=\tau s+(U-A^2-w/2-Ac/w)h-2Ax/w,\\
 (Dd_1-\tau d_2)/k-Qx &= 1+B_0/w+Ac/w^2,\\
 Dg+kd_2-QD\tau&=2I+(U-A^2-w/2-Ac/w)h_s-2A(Dx-2x^2)/w\\
 &=\dot A+\dot c/(2w)-c\dot w/(2w^2).
 \end{aligned}
$$
The first variation of $w$ is thus (9) and the variation of $\tau$ fixes $\dot A,\dot c$. Preserving the energy fixes $\dot U,\dot I$ by the constant and inverse-$w$ coefficients. This accounts for (8) without solving any higher disk equations. Integrating the flat frame system (or solving at $s=0$ and using uniqueness along $s$) gives the analytic family including the positions, with arbitrary initial rigid placement.

On each line form the Killing field $\mathcal R_u$ of §3 with its current coefficients. Differentiating at **fixed ambient position** gives
$$
 \partial_u\mathcal R_u=(3/2)\mathcal R_u,\qquad
                   \mathcal R_u=e^{3u/2}\mathcal R_0.              \tag{10}
$$
Indeed along $\gamma$ the derivative is $(2AT+k\mathbf L)_u-\mathbf b\times\gamma_u$. The components in $T,\mathbf N,\mathbf L$ are $3A,0,3k/2$ by the displayed frame equations. Killing fields agreeing along a curve of positive curvature are identical. In particular the screw line is fixed.

### Making the period independent of the leaf

Let $\Phi_\eta$ denote the flow of $\mathcal R_0$. For fixed $u$ the period in $s$ is $L(u)$. Compare the two curves at $s$ and $s+L(u)$. At the second point the velocity of the position, including the derivative of the period, differs from the transported velocity by
$$
       (L+L')T+J k\mathbf L=J\mathcal R_u .
$$
Here transport means the rigid motion matching the two frames at that $u$. This identity holds for all $s$ since $h(s+L)=h(s)+J$. Differentiating the matching rigid motion therefore gives exactly this infinitesimal motion. Hence
$$
  \gamma(s+L,u)=\Phi_{\theta(u)} S_0\gamma(s,u),\qquad
  \theta'=e^{3u/2}J,\quad \theta(0)=0 .
$$
$S_0$ commutes with the screw flow. Use coordinates
$$
  \mathcal X(l,\eta,u)=
      \Phi_{\eta-\theta(u)l/L_0}\gamma\!\left(lL(u)/L_0,u\right).
                                                                    \tag{11}
$$
A shift by $L_0$ in $l$ now acts by the **fixed** $S_0$. Thus the metric is periodic even without spatial closure. In the coordinate frame, transporting the Frenet frame by the same screw flow, we have
$$
 \begin{aligned}
 Z=\mathcal X_l&=(L/L_0)T-(\theta/L_0)\mathcal R_0,\qquad
 \mathcal X_\eta=\mathcal R_0=e^{-3u/2}(2A T+k\mathbf L),\\
 \mathcal X_u\cdot\mathbf N&=1/k,\qquad
 m=\theta e^{-3u/2}/L_0,\quad t=L/L_0-2A m .
 \end{aligned}
$$
The absolute volume density is $(L/L_0)e^{-3u/2}>0$, and $\nabla u=k\mathbf N$. In particular $T$ has coefficients depending only on $u$ in the two tangential directions, so it is divergence-free, commutes with $Z$ and satisfies $\nabla_T T=k\mathbf N$. The cross and dot products are those of §1, $m(0)=0$, $m'(0)=1$. Also $m'=J/L_0-3m/2$ and $t'=-t-2I m$.

For completeness $\Omega=2I$ in these coordinates. If $\mathcal R_0$ preserves the unit field and metric, then $\mathcal L_{\mathcal R_0}T^\flat=0$. Insert $T\cdot\mathcal R_0=2Ae^{-3u/2}$ and $T\times\mathcal R_0=-e^{-3u/2}\nabla u$ in the Cartan formula of §1 to obtain $\Omega=2\dot A-A=2I$. The assumed preservation holds by (11) since the screw is an ambient isometry and the coordinate coefficients of $T$ do not depend on $\eta$. This proves all hypotheses of the rescaling construction. In particular it uses no derivative of a solution of a higher disk equation presumed to exist. The unit field and the later strength rescaling produce the required fields directly.


## 5. Checks against the finite equations

Write $P=p_{d,H}(0)$, $P_1=p_{d,HH}(0)$, $A_1=a_{HH}(0)$ and $a_3=H_{x_dx_dx_d}(0)$. From (3), $P=\dot I(0)$. To check the next two coefficients without evaluating any integrals numerically, the variation of $h_s=-2y/w$ in (9) gives
$$
 \dot{(h_s)}-d h_s=
 (1-\dot c/c)h_s-(E-I^2)/c+
 D\left(4Ax/w^2+4(E-I^2)x/(cw)\right).
$$
Integrate one period at fixed material labels. This gives
$J'=(1-\dot c/c)J-(E-I^2)L/c$. Thus $m''(0)=-1/2-(\dot c+E-I^2)/c=:M_2$, $H'''(0)=2+M_2$ in $u$, and $a_3=M_2-1+3P$ in $x_d$. With $W_*=t/b$ we get
$$
 W_*''(0)=4-2I+P,\qquad
 W_*'''(0)=-8+8I-12P+(P-2I)M_2 .
$$
Differentiate $a_H=-2I-W_*p_{d,H}$ twice and three times in $u$. This yields
$$
 A_1+P_1=-2I''-W_*''P,\qquad
 6P_1=2I'''+W_*'''P+(A_1+P_1)(2+M_2)
$$
at $u=0$. [rod.py](rod.py) verifies the moving-frame compatibility, the Killing identity, the tilt-period derivative, and these profile choices against the triangular solve **from X157's disk generator** at degrees 3, 4 and 5, with all earlier substitutions. In particular at degree four the solved $A_1$ still depends on $P_1$, and at degree five the ordinary third derivative of $H$ in strength coordinates matters. The verification is an identity of rational functions in the four initial parameters, using $c\ne0$, before any spatial closure constraint.

From the repository root run

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/rod.py
~~~

The check uses X157's code and is internal. The all-order proof is geometric. The main additional review tasks are the sign and orientation in (2), the period shift in (11), and the passage to the two common profiles (3). The example in §2 only needs §1 and the accepted rotational collar result. A referee can check that smaller consequence first.


