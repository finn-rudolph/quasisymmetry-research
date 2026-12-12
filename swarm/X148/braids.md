# Corrected EPT braids and one selected surface

**CLAIM**, with [EPT v1, §§3–7](https://arxiv.org/pdf/2611.21574) as input. This audits [S5](../../rounds/R21/strategy/strategy.tex#L781) and addresses the exceptional profiles too. It concerns thin perturbative branches of a particular reference. [The active-pressure construction](pressure.md) uses different profiles and a different limit.

Use $K=\kappa_*>1$, $\zeta=-Z/N$, $r=|y|$, $U=\partial_Z$, $X=Jy\cdot\partial_y$, $V=X-KU$, $b=\omega V$ and $j_0=\beta U$ in EPT coordinates. Here $J$ is positive quarter-turn. $F=|b|_G^2$ denotes squared strength and $w=[b,\xi]$ for material displacement $D\Phi_0\,\xi$. The signs below use $e^{imZ}$, $\mu=Km$, so the derivative in the trial argument $\phi=-Z$ is $-im$. For a real trial it suffices to consider positive $m$.

## 1. Which trace

Let $(\Theta,\zeta)$ be volume angles with angular flow $v$ constant on the selected surface, and $\gamma$ the tangential field covector. Its exterior derivative vanishes by tangency of the current. Put $\gamma=\bar\gamma+d_S L$ with zero-mean potential, so $F=\bar F+vL$, $\bar F=\bar\gamma(v)>0$. Then
\[
                    \mathcal T(\xi)=\xi+v\,L(\xi)/\bar F
\]
has determinant $F/\bar F>0$ and degree one, pulls $\bar\gamma$ back to $\gamma$ and preserves the constant flux covector annihilating $v$. It gives the actual Boozer angles. If the slope is irrational, single-line support of $F$ is equivalent in the two charts. In one direction a constant Boozer generator preserving the strength commutes with the Boozer flow $Fv/\bar F$. Its pullback commutes with $v$, so is constant by density. Conversely if $K_0$ is a constant direction preserving $F$, then $v(K_0 L)=0$ implies $K_0 L=0$, and it stays constant under the angle map. This argument does not assume QS anywhere else.

For any slope a nonzero longitudinal sector of the covector variation at the reference is exact, $d_Sh$, by closedness and vanishing periods; here $\dot F=vh$ at fixed source field. At fixed Boozer angles the variation pulled back by the initial map is
\[
                 \dot F-h(vF)/F=F v(h/F).                         \tag{1}
\]
Indeed $(D\mathcal T)v=(F/\bar F)v$. Thus a resonant Fourier term of $h/F$ is invisible in the rational test. Resonant *strength* constant along the closed flow would be constant on the surface: $F=\bar F+vL$ has the same orbit mean on every line. More generally see [X145](../X145/surface.md#2-resonance-at-active-pressure).

In either chart the reference strength has a nonzero $(1,0)$ coefficient to first order in $r$, since the poloidal contribution vanishes quadratically and $R=R_{\rm axis}+y_1+O(\sigma r+r^2)$ in (3.5) of EPT. At the corner $r=t=0$ the angle change is the identity. Here $t$ denotes deformation amplitude. The Fourier coefficient in Boozer angles is smoothly divisible by $r$ since at the core there is no meridional dependence. For this assertion one may recover $L$ by a fixed angular Poisson inverse on the cylinder of angles even at $r=0$; the longitudinal potential there is independent of $\Theta$. The angle map and its inverse are smooth in $r,t$ at that corner. Thus this coefficient persists in a punctured rectangle. It forces the primitive line $(1,0)$ in the transported marking. If the transported longitude is $\ell$ meridians plus the preferred longitude, preferred angles have periods of $\Theta+\ell\zeta,\zeta$. The primitive pair is $(1,\ell)$, the signed transform is $N/K+\ell$, and the reciprocal slope is $(K/N)/(1+\ell K/N)$ projectively, exactly (7.3). Orientations here are in the basis of EPT (simultaneously adjust the sign of meridian, helicity and transform if changing meridian orientation). On the unbraided one-sheet branch $\ell=0$.

At one selected radius there is no second equation fixing a radial derivative. For a differentiable branch with a fixed selected radius the necessary first variation on every nonzero longitudinal frequency is (1) equal to zero, or simply $\dot F=0$ at irrational slope. This remains true if the selected radius tends to a positive limit, since those coefficients vanish identically in $r$ at zero amplitude. If it tends to zero, the $(0,j)$ coefficients divided by $t$ and $(\pm1,j)$ divided by $rt$, $j\ne0$, give necessary tests **at the corner**. They are smooth quotients by the two independent vanishings. More generally meridional harmonic $k$ is divisible by $r^{|k|}$: the rotation actions, angular potential inverse and angle change preserve Cartesian smoothness (rotate $y$ by a smooth scalar and shift $Z$). Thus these tests work even for $r/t\to0$. In a nontrivial cover any sublevel embedded through the axis must shrink as $t\to0$. Indeed disjoint neighborhoods of two distinct preimages of a point on the reference axis both cover a fixed ball for all small perturbations if a fixed positive sublevel is retained.

## 2. Axis speed, including the correction

For any corrected physical axis displacement $f_c e_R+h_c e_\phi+g_c e_z$ the exact derivative of the squared speed is
\[
                2(K\omega(0))^2 R_{\rm axis}(f_c+h_c') .         \tag{2}
\]
The prime is a derivative in $\phi$. In particular a vanishing nonconstant part is necessary for any sequence of shrinking QS tori. The material formula throughout the source is
\[
     \dot F=2\,\partial_b\Phi_0\cdot\partial_b D
            =\xi F+2G_0(b,w),\qquad D=D\Phi_0\,\xi .              \tag{3}
\]
At the axis the correction in EPT (6.9) contributes only $O(\sigma)$: the defect is bounded in every fixed rescaled norm by (6.8), and (5.44) controls both $w_{\rm corr}$ and $\xi^y_{\rm corr}(0)$ by $O(\sigma)$. Use $\partial_Z F=0$ and bounded transverse gradient in (3). No estimate on an unmeasured tangential derivative is needed. The trial $\xi_{\rm tr}=(f,g,0)$ gives $f_c=f+O(\sigma)$, $h_c=-2K g+O(\sigma)$ before correction since $\phi=-Z-Ku$, $u=2y_2+O(\sigma^2)$ in rescaled coordinates. Hence the total is $2K^2(f-2K g')+O(\sigma)$. The angle derivative does not alter the variation of a constant on the undeformed axis. This proves the ordinary-braid exclusion for all the stated EPT trial data, taking the finite support, cover and profiles fixed, $\sigma$ sufficiently small and then $r,t$ sufficiently small and positive. It applies also to a higher exact resonance, provided $\mu\ne\pm1$ as in EPT.

Below we treat the centered exception $f=2K g'$ for **the radial primitive (5.40) and an equivariant localized extension as in EPT**. The choice of extension is made precise in §4. The first mixed harmonic suffices. The correction can have an order-one transverse derivative and must be included.

## 3. A mixed coefficient at the axis

Fix a positive frequency, normalize $g_m=1$ by linearity and put $a=f_m=-2i\mu$. Suppress $e^{imZ}$. In jets through degree two at the axis, EPT (3.2),(3.6) give
\[
 \begin{split}
 R&=1+\sigma^2+y_1-\tfrac12 y_1^2-y_2^2+O_{\rm sc}(\sigma^3),\\
 z&=y_2+O_{\rm sc}(\sigma^3),\qquad
 u=2y_2-y_1y_2+O_{\rm sc}(\sigma^3),\\
 F&=K^2(1-2\sigma^2-2y_1+4y_1^2+2y_2^2)+|y|^2+O_{\rm sc}(\sigma^3).
 \end{split}                                                     \tag{4}
\]
Here $O_{\rm sc}$ controls every fixed number of rescaled derivatives. Indeed with $p=\sigma(x_1,x_2)$ in the original disk coordinates one first gets $u=2p_2+3p_1p_2+O_{\rm sc}(\sigma^3)$ by integrating $u_\theta=\omega R^2-1$, and $y=p+2p_2 Jp+O_{\rm sc}(\sigma^3)$. The poloidal contribution to $F$ is $|y|^2$ to this order. Thus the angular covector in the full Cartesian disk chart has components
\[
   b^\flat_y=Jy-K^2\nabla u+O_{\rm sc}(\sigma^2),\qquad
   b^\flat_Z=-K .
\]

Set $c=2K$, $A=(a,1)^t$, $W=(-i\mu-J)A=(1-2\mu^2,i\mu)^t$. Then $w_{\rm tr}^y=W+O_{\rm sc}(\sigma^2)$, $w_{\rm tr}^Z=6K A\cdot y+O_{\rm sc}(\sigma^2)$. Write $d=\nabla(w_{\rm tr}^\flat)_Z$ at leading order and $g^0$ for the leading constant of the defect $\operatorname{curl}w_{\rm tr}-[j_0,\xi_{\rm tr}]$. Then
\[
 \begin{split}
 d&=(6K a+3K W_2,\ 6K-K W_1),\\
 \tau=(-g^0_2,g^0_1)&=(d_1-im(W_1-2),\
                         d_2-im((1+c^2)W_2+2a)),\\
 g^0_Z&=2 W_2+c d_1 .                                          \tag{5}
 \end{split}
\]
Indeed $(w^\flat)_Z=R^2(w^Z+K\nabla u\cdot w^y)$ and $(w^\flat)_y=(dR^2+dz^2)w^y+K\nabla u(w^\flat)_Z$, where the first matrix is the meridional metric. Its first variation in $y$ has rows $(-2y_1,-2y_2),(-2y_2,0)$. The curl uses product volume, and $[j_0,\xi_{\rm tr}]^y=2im A+O_{\rm sc}(\sigma^2)$. This gives (5) with errors $O_{\rm sc}(\sigma)$.

Use subscript $c$ on $w,\xi$ now for the **subtracted** EPT correction. At zero $\xi_c^Z=O(\sigma)$ as well, by the vertical bracket there, since $m\ne0$. The curl equation with (5.44) gives
\[
 \nabla(w_c^\flat)_Z(0)=\tau+O(\sigma),\quad
 M=D_y w_c^y(0)=\Omega J+M_- T_-+M_+ T_++O(\sigma)I,
\]
\[
  T_\pm=(1,\pm i)^t(1,\pm i),\qquad
  2\Omega=g^0_Z-c\tau_1+O(\sigma)=-4i\mu^3+O(\sigma).
                                                                    \tag{6}
\]
The trace is $O(\sigma)$ by divergence. Lie rotation acts on the two matrices by weights $\pm2$, and on $J,I$ by zero. The corresponding components of $D_y\xi_c^y(0)$ are obtained by dividing by $\omega(0)i(n-\mu)$ for $n=0,-2$, since the derivative of $\omega$ in $y$ vanishes at zero and $V^y=Jy$. Only these weights enter the negative scalar harmonic after contraction with a constant covector. This observation avoids dividing by zero at $\mu=2$.

The remaining entry, proved in §4, is
\[
                  M_-=\frac c8(\tau_2-i\tau_1)+o(1).             \tag{7}
\]
The error means arbitrarily small for $L$ sufficiently large, then $\sigma$ sufficiently small, in the notation of EPT Lemma 3.2. No information on $M_+$ is needed.

To compute the final coefficient, (3) for the trial gives the gradient of $\dot F/2$ to leading order as
\[
 T_0=((1-2K^2)a+(1+K^2)W_2,\quad 1-4K^2+(K^2-1)W_1).
\]
Subtracting the correction adds $K\tau+K^2\nabla(\xi_c^y)_1$ in the negative harmonic, up to $o(1)$. This follows from $G_0(b,w_c)=\omega(Jy\cdot(w_c^\flat)_y-K(w_c^\flat)_Z)$ and (4),(6). In particular
\[
 T_0+K\tau=\big(i\mu(2\mu^2-4K^2),\ 2K^2+(4K^2-1)\mu^2\big).
\]
Taking the coefficient of $y_1-i y_2$ using (6),(7) gives for $\dot F/2$
\[
 \boxed{\displaystyle
 \frac i2[\mu^2(2\mu-1)+2K^2(\mu-1)^2]
 +\frac{i K^2}{4(\mu+2)}
       [K^2(6\mu^2-9\mu+5)+\mu(\mu-1)(2\mu-1)]+o(1).}            \tag{8}
\]
Both brackets are positive. In the first one, for $0<\mu<1/2$ the negative part is at most $1/4$ and the other term exceeds $1/2$. In the second the quadratic has minimum $13/8$, and the potentially negative cubic term has size below one for $1/2<\mu<1$. Thus the negative mixed harmonic cannot vanish. If (2) already has this nonzero longitudinal frequency, use the constant meridional row instead. Otherwise $h$ of (1) vanishes on the axis in this sector, since $v$ is nonzero along the axis. The change in (1) then costs $O(r^2)$ and the base angle map, identity at the axis, leaves this linear coefficient unchanged. This excludes every nonzero fixed centered exceptional trial for the correction specified below, including $\mu=2,3,\ldots$. The conclusion concerns sufficiently small positive $r,t$ for each fixed thin reference. The $rt$ quotient is essential.


## 4. The projection producing the factor in (7)

EPT does not fix a unique extension operator. Use their (5.40)–(5.43), with the following permissible normalization of the extension of the one-form $\eta_g$. In the rescaled chart $x=y/\sigma$ take an equivariant extension using a collar of bounded $x$ width, supported, for example, inside $|x|\le 3$ and uniformly bounded on the physical components in rescaled smooth norms as $L\to\infty$. Such extensions are obtained by Seeley reflection with a cutoff on a fixed collar in $x$ after rescaling the source radius to one and averaging under rotations. The comparison sphere has radius $L$ in these units, so these prescriptions are in a regular north polar cap for large $L$. A width proportional to $1/L$ in unit-sphere coordinates is fixed for each $L$, as required. For the metric use EPT (3.14) with its uniform relative error $O(L^{-2}+\sigma)$; the same local collar choice works. The only uses of localization of the datum below are uniform scaled $L^2$ bounds, local compactness and the angular weights. In particular no special values of a cutoff derivative are required.

Here are details of the successive limits. Fix $L$ first, choose the band isolating only exact resonances on the finite trial sectors, and let $\sigma\downarrow0$. Express the sphere in radius-$L$ coordinates using physical unit components for transverse vectors. In the variational identity (5.21) divide $w_c$ and the augmented variables and the one-form datum by $\sigma$, and normalize volume by $\sigma^2$. Call the scaled transverse and longitudinal components $Y,Z'$ and the scaled extended covector $\eta$. The scaled norm of $(Y,Z')$ is bounded uniformly in $L$ after this limit, by coercivity (5.27),(5.28) and the uniform datum bound. Indeed the Hodge projection on the datum can be dropped against solenoidal tests, and the helicity term (5.7) tends to zero in operator norm at fixed $L,\delta$. In the physical disk the limit datum is
\[
               \eta_Z=\tau\cdot x,\qquad
               \eta_y=\tfrac12 g_Z^0 Jx .
\]
Globally its weights are contained in $0,\pm1$ by equivariance, using pullback weights for covectors. For fixed $L$ take weak subsequential limits. In the disk $Y,Z'$ converge also in each fixed $C^j$ on compact subsets along a subsequence by (5.44) at higher orders. Their transverse divergence tends to zero since $\operatorname{div}_\Sigma Y=-im\sigma Z'$ on the radius-$L$ sphere. The same weak divergence condition holds globally.

Only tests in EPT's $E$ component at strictly negative weights are needed. All those weights belong to $E$ since $\mu>0$. For a vertical test at a negative weight with scalar coefficient $\varphi$, take the horizontal part $-im\sigma\nabla_\Sigma\Delta_\Sigma^{-1}\varphi$ to enforce divergence, using $\Delta=\operatorname{div}\nabla$. This tends to zero for fixed $L$. For a horizontal solenoidal test set its vertical part to zero. The $B,C$ terms of the augmented form do not enter either test. With $h_L$ the second embedded Cartesian coordinate on the radius-$L$ sphere, the comparison metric now gives, up to a bounded $L^2$ pairing error $O(L^{-2})$ after the limit,
\[
 \begin{split}
 (Z'+c\,dh_L(Y))_n&=(\eta_Z)_n,\qquad n=-1,-3,\\
 \langle Y,v_-\rangle_\Sigma+
 \langle c(Z'+c\,dh_L(Y))\,dh_L,v_-\rangle
     &=\langle\eta_y,v_-\rangle=0
 \end{split}
\]
for any horizontal divergence-free test $v_-$ of weight $-2$. Here $dh_L$ has weights $\pm1$, so the first line suffices in the second. These errors are uniform multiples of the test norms by the relative metric bound and the scaled energy estimate. In particular higher positive resonances cannot affect this test.

Next let $L\to\infty$. On each compact set in $x$ the sphere metric tends to the planar one, $dh_L\to dx_2$. Pass to weak limits on compact sets and use the uniform global bound to obtain fields in $L^2(\mathbb R^2)$. The divergence-free tests can be taken as Hamiltonian fields of compactly supported scalars, with unchanged area element $dx_1dx_2$. Thus the weight $-2$ of $Y$ is precisely the planar divergence-free projection of
\[
                         -c e_2\,\eta_Z .                        \tag{9}
\]
Uniqueness follows also by taking the difference of two such fields: a divergence-free, curl-free field in planar $L^2$ vanishes by Fourier transformation. In $|x|<1$ the weight $-2$ projection of the unprojected vector (9) has zero curl, being a symmetric traceless matrix times $x$. At each fixed $L$ **after** the thickness limit, the same divergence and curl equations hold exactly in that disk for this weight, with the flat metric there. This follows from the same tests supported inside the physical cap, where the actual metric tends exactly to the constant shear (3.11). Thus this part of $Y$ is harmonic in the disk, and its first derivative at zero converges under the weak local $L^2$ limit by the interior harmonic mean value formula. This justifies the order of limits for (7), without assuming bounds uniform in $L$ for high derivatives.

Finally the $-2$ part of (9) has the form $A(r')T_- x$, $r'=|x|$, with $A(0)=c(\tau_2-i\tau_1)/4$ and $A$ constant up to the edge of the unit disk. Indeed only the $-1$ part of $\eta_Z$ contributes. Its divergence is $r' A'(r')e^{-2i\Theta}$. The scalar potential removed in the Helmholtz projection solves the corresponding planar Poisson equation. For $r'<1$ the solution is
\[
 -\tfrac14(r')^2 e^{-2i\Theta}\int_1^\infty A'(s)\,ds
                  =\tfrac14 A(0)(x_1-i x_2)^2
\]
by variation of the two radial solutions $(r')^{\pm2}$. The extension is compactly supported. Hence the gradient removes **half** the matrix, proving (7). All weak subsequences give the same coefficient, which proves the asserted successive small-error estimate.

## 5. What remains free

The trial exception is not geometrically vacuous. For $g(\phi)=\cos(j\phi/N)$, $f=2K g'$, the strands are distinct exactly when $\gcd(j,N)=1$ and $j\ne0$. This is an elliptical image of equally spaced points. Use $N\ge2$ and $K j/N\ne\pm1$ to satisfy EPT's conditions. For general centered $g$ separation is exactly the absence of a simultaneous zero of a deck difference $g(\phi+2\pi l)-g(\phi)$ and its derivative for each $1\le l<N$. Every separated fixed trial remains separated as a first-order axis after (6.9) for sufficiently thin tubes by (5.44). Thus it is the QS trace which fails, even on separated examples. For (8) no single-frequency assumption was needed since the reference correction preserves longitudinal sectors.

For other extensions or extra homogeneous displacements the tests in §§1–2 always apply. The numerical factor $1/2$ from the projection was derived with the specified extension control and the EPT radial primitive. It would not follow from (5.44) alone. An arbitrary full homogeneous solution has no reason to obey (7); [one-sheet.md](one-sheet.md) gives independent control of finitely many mixed rows at nonresonant frequencies, equally on a cover. In particular one can retune a separated nonresonant exceptional first-order axis to have zero linear axis-speed variation and zero mixed first harmonics at the corner by that construction. Such first-order cancellation is not a branch with QS. No estimate here excludes profiles changing with the thickness, or perturbations using other homogeneous solutions that change the mixed jet. All statements concern sufficiently small fixed trial data in the sense of taking the amplitude small after fixing the trial directions.


## 6. Computing the framing on a separated branch

For clarity the integer in §1 can itself be computed from the leading braid. Identify the transverse plane with $R+i z$ and put $H=f_c+i g_c$ for the corrected leading normal trace of (2). Take the longitudinal orientation to be increasing physical azimuth. In EPT's **transported** meridian orientation (increasing $\Theta$, which is negatively linking for this azimuth),
\[
 \ell=\sum_{l=1}^{N-1}
 \operatorname{wind}_{[0,2\pi N]}
                   \big(H(\phi)-H(\phi+2\pi l)\big).               \tag{9}
\]
Indeed on the small solid tubular neighborhood of the reference circle the angle of
$\prod_{j=0}^{N-1}(w-w_j(\phi))$ is defined off the braid, $w=R+i z$, where the $w_j$ are its distinct sections at each azimuth. This degree measures the transported meridian coefficient relative to zero linking. A small meridian has degree one in the indicated orientation. An outer longitude at fixed section coordinate beyond the braid extent has degree zero and zero linking (take it in a parallel plane above the braid). These determine the class: filling the deleted braid gives the solid torus with first homology generated by that outer longitude, and the kernel is generated by a meridian by excision and the relative homology sequence. To evaluate on a longitude take a sufficiently small push-off along $+y_1$ at constant source framing, returning to the same physical azimuth when taking section differences. Its self-difference has zero winding since the derivative is close to a fixed nonzero transverse vector. The other factors have the winding of the leading differences by separation, since the reparametrization by physical azimuth preserves the leading normal trace. This proves (9).

For the separated single-frequency ellipse $g=\cos(j\phi/N)$ of §5 each difference is a translate and rescaling of a positively wound ellipse traversed $|j|$ times, so $\ell=(N-1)|j|$. The $O(\sigma)$ correction leaves the windings unchanged. Thus if a transported QA line were retained on a branch with this framing, it would have $(M,N_{\rm hel})=(1,-\ell)$ and $\iota=-N/K-\ell$ in the **positively linking** meridian and preferred longitude. Equivalently before the meridian sign change these are $(1,\ell)$ and $N/K+\ell$, giving EPT's (7.3). This is a marking calculation, not an assertion of QS on these excluded trials.

