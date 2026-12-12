# Independent checks of X145

I used the Cartesian fields, the published embeddings and the implicit root equation. The accompanying [calculation](independent.py) checks the pressure determinant, the ambient shear derivatives and the vacuum coefficients symbolically. Nothing here uses a graph classification theorem.

## 1. What survives on one leaf

Suppose $\mathbf B$ is nonvanishing on a connected regular torus of a smooth equilibrium. Write $F=|\mathbf B|^2$, $G=\mathbf B F$. The ordinary strength test has the same zeros as the one in the submission since
\[
 d_S \sqrt F\wedge d_S(\mathbf B\sqrt F)=(4F)^{-1} d_S F\wedge d_S G.
\]
The normal factor for the scalar triple product is nonzero for a regular defining function. In vacuum use a defining function for the torus, never the constant pressure.

On the leaf $b=\mathbf B^\flat$ is closed since $\mathbf J$ is tangent. Even at zero pressure gradient, $\mathbf J\times\mathbf B=0$ implies tangency. For a regular flux foliation, contracting the volume form $ds\wedge dA/|\nabla s|$ by $\mathbf B$ gives $-ds\wedge c$. Taking the exterior derivative gives $d_S c=0$. The dual vector fields are $\mathbf B/F$ and $\nabla s\times\mathbf B/F$. They commute because the two forms are closed. Their flows span the compact connected torus, so their action is transitive with a lattice as stabilizer. In these coordinates both forms are constant. This also proves the period normalization in [surface.md](../surface.md) 17. A one-angle $F$ has $G=F(\mathbf B/F)F$ a function of that same angle. Its constant kernel direction has $c=0$ in resonance or scales to $c=1$, $b=C$ otherwise, giving exactly (2) there. At a point where $u$ commutes with $\mathbf B$ and preserves $F$ on the leaf, $uG=0$ follows. The rank conclusion from this argument is pointwise where $u\ne0$.

There is a shorter verification of the pressure claim. The curl of force balance gives $[\mathbf B,\mathbf J]=0$. Closedness of $b$ gives
\[
 \mathbf J F=\mathbf B\, b(\mathbf J).
\]
If $G=0$ everywhere on the torus, $\mathbf B(\mathbf J F)=\mathbf J G=0$. A bounded function $b(\mathbf J)$ cannot have a nonzero constant derivative along a complete orbit. Therefore $\mathbf J F=0$ and spanning at $\nabla p\ne0$ gives $d_S F=0$. This also checks the orbit argument at lines 30–32. When the orbits close, the current flow transports the least periods without reparametrization and preserves circulation by Stokes.

For the waveform lemma, on a line with nonconstant $H$ every zero of $H_t$ is isolated and of finite order. The Wronskian in (3) implies $H_\alpha/H_t$ is constant on each intervening interval. The two constants at a zero of order $m$ agree by taking $m$ derivatives there and using smoothness. Thus one continuous phase velocity describes the whole line. It is smooth locally in $\alpha$ by evaluation away from a zero. Integration gives translations, and the compact shift orbit is closed in the uniform norm. This proves the dichotomy on a connected label circle. In fact smoothness plus finite-order critical points on the nonconstant lines suffices. For $H=1/F$, $t$ potential time, $H_t=-G/F^3$ gives the stated $F^{-5}$ multiplier. Neither this dichotomy nor the rank condition asserts sufficiency for angular QS.

## 2. Closed pressure lines

For [arbitrary periods](../../../refs/equilibria_arbitrary_field_periods.tex#L176) use lines 178–233 and 249–287. In the rotating horizontal axes obtained by dividing the horizontal component $B_x+iB_y$ by $i e^{im_2t}$, the differentiated embedding gives the real pair
\[
 d+(a-b)\cos Nt,\qquad e-(a+b)\sin Nt
\]
in the notation of [pressure.md](../pressure.md) 24–38. The vertical square is $4ab\cos^2 Nt$, since $m_1-m_3=-2N$ and $m_3>0$. The sign of $C_1$ cancels the sign of $m_1$ in $a$. Consequently
\[
 F=E+2(U\cos Nt+V\sin Nt),\quad U=(a-b)d,\quad V=-(a+b)e .
\]
On a fixed contour, with parameter $l$, direct differentiation gives
\[
 (dF\wedge dG)(\partial_l,\partial_t)=-2N^2\partial_l(U^2+V^2).
\]
This bypasses the waveform lemma, including at zero amplitude. Substituting $e^2=E-(a+b)^2-d^2$ gives $(a+b)^2[E-(a+b)^2]-4ab d^2$. Fixed $\rho$ allows at most two $\eta$ since $m_2 C_4\ne0$, so the contour spans an interval in $\rho$. Constancy of the power implies a rational identity on the positive ray off the finite pole set. This is impossible by taking $r=\rho/\rho_0$ to infinity for $m_1=1$ and to zero for $m_1<0$. The square bracket tends to $-\infty$ and the last term is nonpositive for both signs including $d=0$. No claim about physical points beyond the regular chart or about sufficient embedding criteria is needed.

For the stretched solutions use [Issan et al.](../../../refs/equilibria_without_stellarator_symmetry.tex#L108) 108–194 and [Landreman](../../../refs/analytic_3d_equilibrium.tex#L106) 106–151, 227–269, 308–315. In the former let $A+iD=(u+iv)e^{-2i\zeta}$. The horizontal position in rescaled axes is $(L e^{i\zeta}+(u+iv)e^{-i\zeta}/L)/\Omega$, so the paper's $s=(1+2A)/\Omega^2$. The vertical coordinate satisfies $\Omega^2 z=-\tau_0/2+\Omega D-\tau_0 A$. This gives $B_z=1-s-2\tau_0 z=-2(A+\tau_0 D/\Omega)$, agreeing with $\Omega z_\zeta$. The horizontal velocity contains only frequency one. The vertical sinusoid has amplitude $2\sqrt{u^2+v^2}/\Omega$, so the fourth coefficient of its square has modulus $(u^2+v^2)/\Omega^2$. The standard pressure circle has $u^2+v^2=r^2+\Omega^4\epsilon^2/4-\Omega^2\epsilon r\cos\alpha$. The derivative of the modulus is $\epsilon r\sin\alpha$, which cannot vanish identically. This excludes either alternative of §1 for $H=F$. Both zero-stretch limits in the submission are rotationally invariant by the Cartesian formulas.

## 3. Shear without differentiating the inverse map

I checked [Landreman](../../../refs/analytic_3d_equilibrium.tex#L466) 466–554, 586–655 and [Issan et al.](../../../refs/equilibria_without_stellarator_symmetry.tex#L373) 373–441, 480–499. Work in **ambient** coordinates $(\sigma,\tau,\zeta)$ with $\tau=-\lambda z$. For the horizontal complex position $\omega$, the semiaxes obey $a'=b/h$, $b'=a/h$. The candidate $K=b\cos\zeta-i a\sin\zeta$ squares correctly and $\Re(K/\bar\omega)=\sigma/|\omega|^2>0$, fixing the sheet. Thus
\[
 K\omega_\sigma=D/h,\quad K\omega_\zeta=iD,\quad
 \Xi=\pi/2+\sigma-S+i\nu,\quad D=(h+w)/2,
 \quad w=\epsilon\cos2\zeta,\quad v=\epsilon\sin2\zeta.
\]
Here $h=\sqrt{4\sigma^2+\epsilon^2}$ and $\nu=\tau_1+v/2$. Write $p=\cos(\sigma-S)$, $q=\sin(\sigma-S)$ here only, $A=\cosh\nu$, $n=\sinh\nu$, $L=\cos\tau$, $y=\sin\tau$. Taking real and imaginary parts after multiplying the Cartesian field by $K$ gives
\[
 X=-q A L+p n y,\quad R=q n L-p A y,\quad T=p A L+q n y,
\]
\[
 (\mathbf B\sigma,\mathbf B\tau,\mathbf B\zeta)
 =\left(\frac{hR}{2D},-X,\frac{T}{2D}\right).
\]
Indeed $K(B_x+iB_y)=(R+iT)/2$. Now $X_\sigma=-T$, $X_\zeta=-wR$, so $\mathbf B X=-TR-X X_\tau=y L$ while $\mathbf B y=-XL$. This proves tangency, $\mathbf B\chi=L$ and $T^2=A^2-k^2$. The branch through the axis has $T>0$. Its inverse for $\xi=\sigma-S$ is the principal shifted-sine solution since $X^2<A^2-y^2$ and $L>0$. Also $2s=q^2+R^2$ so the inverse cannot exit $|\xi|\le\arcsin k$. These checks cover every real $\tau_1$, without invoking shear or irrationality.

For the cutoff argument in [pressure.md](../pressure.md) 120, take the continuous lift of the angle of $(p A,q n)$ when $n\ne0$, which never vanishes as a vector. For $n=0$ take $\tau=0$. This gives $R=0$ along the path. The points with $q^2=1$ there have $ds=0$ even in the ambient variables. An outward path to infinity must cross an enclosing torus, and for $S<\pi/2$ the inward path to the excluded segment leaves every compact filled interior contained in the chart. Thus neither cutoff equality gives a missing regular enclosing torus of the specified kind.

Test the ambient determinant $ds\wedge dF\wedge d(\mathbf B F)$ on $\tau=0$, $\xi=\delta\arcsin(k/A)$, $\delta=\pm1$. Take derivatives before this restriction. The determinant vanishes precisely when the surface rank condition holds there because $ds\ne0$. The coefficients of the ambient derivatives have no new singular divisors besides $h,D$ and constant parameters. After clearing $D$, reduction modulo $w^2=\epsilon^2-v^2$ is legitimate. Real $\nu$ in the open phase interval sees both signs, so both remainder coefficients vanish separately. The same applies to the lane's intrinsic derivatives with extra divisors $T,L$. Along the specified rectangular continuation, $|A|\ge1$ on the horizontal legs and $|A|\ge\sinh R_0$ on the vertical leg at $\Re\nu=R_0$. Choose $R_0$ large so that $\sigma$ on the latter stays in a disk about $S$ disjoint from $0,\pm i\epsilon/2$. The principal inverse and positive-real branches of $h$ and $T/A$ return to the claimed values. No division by the continued metric or square root of $\epsilon^2-v^2$ is necessary on the path.

At $\nu=2\pi i\ell$, $\tau=0$, $q=\delta k$, $p=\sqrt{1-k^2}$, we have $ds=pq\,d\sigma$. Both $\partial_\tau,\partial_\zeta$ are tangent at this point. Put $P=(p^2+n^2)/(4D)$ so that $F=P+X^2/\lambda^2$. Using the **ambient** derivatives just found,
\[
 G=\frac{h R P_\sigma+T P_\zeta}{2D}+\frac{2XyL}{\lambda^2},
 \qquad
 F_\tau=0,\quad F_\zeta=\frac{p^2 v}{4D^2},
\]
\[
 G_\tau=-\frac{hp}{2D}P_\sigma-\frac{2q}{\lambda^2}
  =\frac{qp^2h}{4D^2}+\frac{p^3\sigma}{4D^3}-\frac{2q}{\lambda^2}.
\]
Here $v=2(2\pi i\ell-\tau_1)\ne0$ and $|D|\to\infty$ on either sheet. The tangent determinant $-F_\zeta G_\tau$ is nonzero for sufficiently large $\ell$. This uses nonvanishing at finite $\ell$, even though the determinant tends to zero. In the lane's variables $\partial_\chi=q\partial_\tau$ at this point, so $qG_\tau$ gives (5) including its sign. I also get $\sigma_{\chi\chi}=-qp$ and $\sigma_{\chi\zeta}=qw$ by differentiating the inverse in line 115.

The volume coefficient in $(\sigma,\tau,\zeta)$ is $D/(\lambda h)$ by the horizontal tangents and the sign of $z_\tau$. In $(s,\tau,\zeta)$ it is $D/(\lambda h p q)$ at this point. Thus $b_\tau=q/\lambda^2$ and $c_\tau=-1/(2\lambda h q)$, giving $C=-2h k^2/\lambda$ for $s=\psi$. This confirms the sign in [S5](../../../rounds/R21/strategy/strategy.tex#L289). The two values satisfy $h_+^2-h_-^2=16S\arcsin k>0$. This is a separate transverse obstruction.

## 4. A different derivation for the vacuum, including the covering

Starting from [López](../../../refs/vacuum_closed_line_field.tex#L137) 142–187 and 919–947 gives $g=2z^2+2iz^3$ for the paper's cubic and $g=c_2z^2+c_3z^3+c_4z^4$ for its supplements. Write the general equation as
\[
 g(z)=W+2Z z^d-\bar W z^{2d},\quad W=X_1+iX_2,\quad Z=X_3.
\]
Here $d\ge1$ is an integer. Let $D_*$ be the derivative in $z$ of left minus right. The nullity of $N(z^d)$ implies its derivative is orthogonal to it. Implicit differentiation therefore gives $\Delta z=\nabla z\cdot\nabla z=0$, hence $\Delta\log z=0$ locally. For $z=\rho e^{it}$, $R=\rho^d$, $s_0=1+R^2$, the Hermitian norm squared of $N(z^d)$ is $2s_0^2$. Consequently
\[
 H=|\nabla t|^{-2}=|zD_*|^2/s_0^2.
\]
This gives a route to the coefficients **without differentiating the embedding**.

In horizontal axes rotated by $dt$ (product of the integer with $t$), put $W=e^{idt}(P+iV)$. With $a=(1-R^2)/s_0,\ b=2R/s_0$, the equation gives $aP+bZ=U$, $U+iV=e^{-idt}g/s_0$. The free coordinate is $\xi=bP-aZ$. Its unit fibre direction $n$ is perpendicular to both gradients of $\log z$. With $Y=\mathbf B/F$, nullity gives $Y\rho=0$ and $Yt=1$, so $Y\xi=n_t\cdot X=dbV$. Boundedness for all time on a compact torus forces $\Im c_d=0$. Subtracting the real translation $(\Re c_0,\Im c_0,c_d/2)$ sets $c_0=c_d=0$ while adding $\bar c_0$ to $c_{2d}$. Now for $K_k=c_{d+k}\rho^{d+k}/s_0$, $U_k=\Re(K_k e^{ikt})$, the conserved coordinate is $\beta=\xi+db\sum_{k\ne0}U_k/k$. The operations on the series are justified locally uniformly with derivatives in the annulus.

The reconstruction from $(\rho,\beta,t)$ is unique and smooth, and the differential is invertible since $\rho,t$ are submersive as a pair and $\partial_n\beta=1$. Thus a full turn returns to the same physical point. Single-valued $z$ prevents any earlier return. Completeness and the product by the time circle show $t=0$ cuts the torus in a single embedded circle in the label plane. The two disjoint arcs between a minimum and a maximum of $\rho$ supply two distinct values of $\beta$ at every interior radius. The circle cannot lie in a line of fixed $\rho$.

Directly $2Z-2z^d\bar W=2R(U+iV)-2\xi$. It follows that $H=|J|^2$ with
\[
 J=e^{-idt}zD_*/s_0
 =db\beta+\sum_{k\ne0}\left((k+da)K_k e^{ikt}-\frac{d^2b^2}{k}U_k\right).
\]
For $j>0$, write $K=K_j$, $Q=\overline{K_{-j}}$, $u=d^2b^2/(2j)$. The end factors at this pair of frequencies are
\[
 J_j=(j+da-u)K+uQ,\qquad
 \overline{J_{-j}}=-uK+(-j+da+u)Q .
\]
The mean of $H$ is $(db\beta)^2+V_*(\rho)$. The coefficient of $db\beta$ in $\widehat H_j$ is $L_j=J_j+\overline{J_{-j}}$. Multiplying by $j s_0^3\rho^{j-d}$ gives exactly [vacuum.md](../vacuum.md) 149–155. At $j\ne d$ the constant and highest degree terms each see only one input with a nonzero multiplier, including $j<d$. At $j=d$ the only possible remaining input is $c_{2d}$. No unmeasured modes enter $L_j$.

In fact for $j\ge2d$ a nonzero $L_j$ has **at most one** positive zero. In $x=\rho^{2d}$ the polynomial factors $p_j,p_{-j}$ in the submission have strictly positive coefficients. The ratio $x^{j/d}p_j(x)/p_{-j}(x)$ increases strictly since each $x p'_{\pm j}/p_{\pm j}$ lies strictly between 0 and 2. This suffices independently for the high-frequency step. For all $j$, the lane's bound of five follows by induction on the number of nonzero monomials of a nonzero real component, factoring off the lowest power before differentiation.

Linewise constancy forces $L_j=0$ by subtraction. Otherwise fixed mean on the circle gives two opposite $\beta$ at each interior radius and zero at the extrema by differentiating in the nonzero vertical tangent. For a nonconstant common profile, the subgroup of shifts fixing it lies in the roots of unity for any frequency with a nonzero coefficient and positive index. The compact quotient circle therefore parametrizes the translates homeomorphically. Lift their phase difference over the radial interval, choosing zero at its first endpoint. A constant lift forces identical profiles and hence $L_j=0$. A nonconstant lift takes a whole interval of values away from the endpoints. For each sufficiently large $j$ it hits two distinct multiples of $2\pi/j$ there. At each hit $\widehat H_{+,j}=\widehat H_{-,j}$, so $L_j=0$ since the $\beta$ differ. The one-zero bound forces finite Laurent support. This works even for inactive frequencies of the common profile.

If $j$ is the largest active $|k|$ of the translated input, $\widehat H_{2j}=J_j\overline{J_{-j}}$. Both factors are nonzero rational functions. In the first factor the $K$ and $Q$ contributions near zero have orders $d+j$ and $3d-j$ when present. In the second they have orders $3d+j$ and $d-j$ for $j\ne d$. The multipliers at those orders are nonzero and the orders are unequal in each factor. For $j=d$, $Q=0$ and the $K$ terms in both factors still survive. This checks noncancellation directly, including $j=2d$. The product is independent of $\beta$, locking $e^{2ij\theta}=1$ on a dense set and hence everywhere. This contradicts variation of the lift. For ordinary polynomials with $d=1$ the top product has vanishing limit at zero, also verifying [S5](../../../rounds/R21/strategy/strategy.tex#L338). Only finite rational expressions were tested outside the annulus.

For translated $g=0$ the equation forces $W\ne0$ and $z^d$ to be $W$ times a real nonzero factor. Hence $\mathbf B=d^{-1}\nabla\arg W$. A physical circle has potential increment $2\pi/d$, impossible for a global nonzero $z$ if $d>1$. At $d=1$ the meridian is a compact embedded circle with varying $|W|$. The covector $b=d\arg W$ and the transverse flux form supply Boozer angles for any regular invariant foliation as claimed. Such a collar also exists by rotating a tubular neighborhood of the meridian. Only the resonant angular condition holds. Unique continuation of the harmonic Cartesian components gives the asserted equality on any connected smooth vacuum extension off the line. An interior polygonal path can avoid a line by small perturbations of its vertices, and the blow-up prevents a smooth extension onto that line.
