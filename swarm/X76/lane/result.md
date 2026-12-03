# The orbit space of a toroidal quasisymmetry

**Answer.** Each regular pressure torus on which the field strength varies projects to a circle. A whole shell of such tori projects to an annulus. If the shell fills the solid torus up to one nondegenerate elliptic pressure axis, $B$ is nonzero on that axis, and the Boozer symmetry field is smooth there, the quotient is a disk. The magnetic axis is the circle fibre over the center, and the plasma boundary lies over the boundary circle. Normalizing the generator to a common period gives a free circle action. The generator in $B\times u=\nabla p$ can have different periods on different tori, even in an exactly axisymmetric equilibrium.

The disk carries the pressure, field strength, an area form, and a Hamiltonian vector field describing the projected magnetic lines. The remaining rigidity question is whether the Euclidean metric can change as one moves along a fibre. The axis already gives an exclusion. Smooth Boozer symmetry and force balance at a nonzero elliptic axis require constant on-axis field strength and nowhere-vanishing axis curvature.

Throughout, $B$ is the vector field, $H=|B|$, $g$ is the Euclidean metric, and $\mu$ is its oriented volume form. The solid torus includes its invariant boundary. Fields and actions are smooth where asserted. A regular shell consists of connected compact nested tori $T_s=\{p=s\}$ with $dp\ne0$, parametrized by an interval $I$. We use the following distinctions from the brief.

* The **weak equations** used here are $B\times u=\nabla p,\ \operatorname{div}B=\operatorname{div}u=0,\ u(H)=0$.
* For the **two-term** condition we use the symmetry field with $B\cdot u=C(p)$, as specified in the brief. In fact $u=(CB+\nabla p\times B)/H^2$ gives precisely the two-term equation upon imposing $u(H)=0$. For an equilibrium its numerator has zero divergence since $B(p)=0$ and $J(p)=0$. The product rule and $u(H)=0$ then give $\operatorname{div}u=0$. We specify separately where we use the full current equation $J=\operatorname{curl}B=-u-D(p)B$.
* Force balance is $J\times B=\nabla p$. The regular-orbit argument alone does not require it. At a vacuum or force-free surface the pressure may cease to be a surface coordinate. The same orbit argument applies with a regular flux $\psi$ if one has $B\times u=\nabla\psi$. Pressure-based conclusions there require separate justification.

## 1. Orbits and their periods

The flow of a smooth field tangent to the boundary of a compact domain is complete. Its orbit space is always defined, with a set open precisely when its preimage is open. Here $\operatorname{curl}(B\times u)=0$ and the two divergences vanish, so $[u,B]=0$. On $T_s$ the two fields are tangent and independent because $dp\ne0$. Their complete commuting flows act by $\mathbb R^2$. Every orbit is open by independence, so connectedness gives a single orbit. The stabilizer is discrete by the inverse function theorem. The orbit map therefore identifies $T_s$ with $\mathbb R^2/\Lambda_s$, where $\Lambda_s$ is a rank-two lattice by compactness. In these parameters both flows are straight translations.

A line in a two-dimensional lattice torus either has rational direction and closes, or is dense. For instance, its returns to a transverse coordinate circle in lattice coordinates are iterates of a rotation. Since $H$ is constant on a $u$-line, a dense one would make $H$ constant on $T_s$. Thus **if $H|_{T_s}$ is nonconstant, all $u$-lines on $T_s$ are embedded essential circles of the same least positive period $T(s)$**. This includes the orbits through maxima, minima, and plateaus of $H$. It says nothing about rationality of the *magnetic* lines.

Here is why a shell gives a smooth action and why its winding cannot jump. Transport a meridian and longitude smoothly through the shell, for instance using a transverse field with $dp(V)=1$ on compact subintervals. The two 1-forms on each torus dual to $(B,u)$ are closed there, since their exterior derivatives vanish on the commuting basis. Their integrals on the two transported cycles form the columns of a smooth period matrix $L(s)$. These columns are a lattice basis since on the orbit cover the dual forms are the two time differentials. The $u$-direction in a fixed homology basis is therefore the direction of $L(s)^{-1}(0,1)^t$. It is smooth. On a connected interval of rational directions it is constant, since the rational directions form a countable subset of a circle. Choose its primitive integral representative $(n,m)$ with the flow orientation. Then $L(s)(n,m)^t=(0,T(s))^t$, proving smoothness of the least period. This argument also works if nonconstant-strength tori are merely dense in $I$. They form an open set, the derivative of the direction vanishes on that set, and hence it vanishes throughout $I$.

Set

$$
 \tau(p)=T(p)/(2\pi),\qquad K=\tau(p)u,\qquad d\Psi=\tau(p)\,dp .
 \tag{1}
$$

The time-$2\pi$ map of $K$ is the identity and the action is free on the shell. It preserves volume, commutes with $B$, and satisfies $B\times K=\nabla\Psi$. Rescaling changes the flux in the cross-product equation. The original $\mathbb R$-orbits and the normalized $S^1$-orbits have exactly the same quotient there. A free action of this compact group has a smooth Hausdorff quotient and is a principal circle bundle. Each $T_s/S^1$ is a circle by the lattice description. A transverse field with $dp(V)=1$, averaged over the action, transports these quotient circles through $I$. This gives $I\times S^1$, with the corresponding boundary circles when endpoints are included. The bundle admits a section, since a circle bundle over an interval times a circle is trivial. Equivalently, choose a complementary primitive lattice cycle on one torus and transport it with the invariant transverse field.

In Boozer angles an explicit quotient coordinate is the phase $\chi=M\vartheta_B-N\varphi_B\bmod 2\pi$, using a primitive pair $(M,N)$ after removing the common divisor. The associated fibre runs in direction $(N,M)$ in (meridian, longitude) coordinates, up to orientation. A field-strength profile can have several wells or a smaller period in $\chi$. The pair $(p,H)$ generally identifies distinct orbits, since a real continuous function cannot be injective on a circle.

An isodynamic band removes the argument forcing rational direction. If a $u$-flow there is irrational on a torus, each of its orbits is dense and is not closed. The quotient is then not even $T_1$. On that torus the only saturated open sets are the empty set and the whole torus, as a nonempty closed invariant complement would contain a dense orbit. Quotienting by orbit *closures* would collapse that torus to a point. A prescribed Boozer circle direction may of course still extend through such a band. Closed $B$-lines, in contrast, cause no defect in the regular $u$-quotient.

Burby, Kallinikos and MacKay obtain a common period even across surfaces in their Theorem 8.2(i). They assume preservation of $B^\flat$, a regular joint-level component, and $u\cdot B\ne0$ there. Equations (3) and (5) below explain the effect of the pressure normalization. [Some mathematics for quasi-symmetry](https://arxiv.org/pdf/1912.06468#page=12) · [Necessary and sufficient conditions for quasisymmetry](https://arxiv.org/abs/2004.11431)

## 2. Filling in the magnetic axis

First suppose the normalized action extends smoothly, effectively, and with the same orbits as $u$ on the axis $A$. The action on this invariant circle is either transitive or fixes it pointwise. In the transitive case the stabilizer is a finite cyclic group of order $q$. A tube of the orbit has the form $S^1\times_{\mathbb Z_q}D^2$. To see this, average an auxiliary metric over the group and use its normal exponential map. The normal plane is oriented, and the stabilizer acts on it by rotations. The representation is faithful because an element fixing a normal disk and the orbit fixes a whole tube, where there are free orbits. The tube quotient is $D^2/\mathbb Z_q$, topologically a disk, with a cone point of orbifold order $q$ if $q>1$. A regular orbit projects onto the axis with degree of absolute value $q$, so $q=|m|$. The local picture in angular coordinates has the familiar model $(z,e^{i\varphi})\mapsto(e^{int}z,e^{i(\varphi+mt)})$ for primitive $(n,m)$, with the meridional winding depending on the framing. The period on the axis is $2\pi/q$.

For a fixed axis the circle rotates each normal disk, with absolute weight one because the action is free off the axis. The tube quotient is $A\times[0,\delta)$, by taking the normal radius. Here $m=0$ and $|n|=1$. Gluing the regular annulus gives an annulus with a boundary circle of fixed points. In the transitive case gluing gives a disk with the outer plasma boundary over its rim. These are topological possibilities prior to imposing the axis force balance.

**Two sufficient extension hypotheses.**

1. If the original smooth $u$ is nonzero on $A$, it is tangent there since $dp=0$ and $B$ is a nonzero axis field. Choose an oriented longitudinal angle $\varphi$ with $u(\varphi)>0$ in a small tube. Each nearby orbit has $|m|>0$ longitudinal turns. Its least period is the time to advance a lifted $\varphi$ by $2\pi|m|$. Smooth dependence of the flow and transversality at the crossing extend this time smoothly and positively over $A$. This proves extension in (1) even if the pressure Hessian degenerates.
2. Suppose $B\ne0$ on $A$, $dp=0$ there, and the Hessian of $p$ is definite on the normal bundle of $A$ (a Morse–Bott elliptic axis). The fields $B,-u$ are solenoidal, commute, and satisfy $(-u)\times B=\nabla p$, so the near-axis Hamada theorem applies to this pair. This use of the theorem only requires the weak equations. It gives smooth coordinates $(x,y,\varphi)$ with $s=(x^2+y^2)/2,\ p=p(s)$, $\mu=\rho(s)\,dx\wedge dy\wedge d\varphi$ after orienting the coordinates, and $B,u$ linear combinations of $E=-y\partial_x+x\partial_y$ and $\partial_\varphi$ with smooth coefficients of $s$. By §1 the coefficients of $u$ equal $f(s)(n,m)$. The scalar $f$ extends smoothly by taking either nonzero integer component. Evaluating $i_ui_B\mu=dp$ in $s,\arg(x+iy),\varphi$ shows that $p'(s)$ is $\rho(s)$ times the determinant of the two angular coefficient vectors of $B,u$, with the chosen orientation. Since $p'(0)\ne0$, $f(0)\ne0$. Thus the normalized generator is, up to orientation, $nE+m\partial_\varphi$ all the way to $A$, and its orbits there are the orbits of $u$. This verifies the axis hypothesis for this particular symmetry field. [Burby, Duignan and Meiss, Theorem 2.2](https://arxiv.org/pdf/2103.02888#page=6)

**Force balance excludes both a cone point and a fixed axis in the smooth two-term case.** Assume $B\ne0$ on the closed magnetic axis, $dp=0$ there, and a smooth action as above. Let $b_0=B/H$ on $A$, and let $\boldsymbol\kappa=\nabla_{b_0}b_0$ be its Euclidean curvature vector. The perpendicular component of $\nabla_B B=\nabla(p+H^2/2)$ on $A$ gives

$$
                 \nabla_\perp H=H\boldsymbol\kappa .                 \tag{2}
$$

* On a transitive axis, $H$ is constant on $A$, so $dH$ annihilates $TA$. A stabilizer of order $q>1$ rotates the normal quotient nontrivially and fixes no nonzero covector on it. Invariance of $H$ would force $dH=0$ everywhere on $A$. Equation (2) would make $A$ a straight line, impossible for a regular closed curve in $\mathbb R^3$. With $q=1$, transitivity still implies that if $dH$ vanishes at one axis point, it vanishes at all of them. Thus $H$ is constant and the curvature is **nowhere zero** on a transitive axis.
* At a fixed axis, put $\alpha=B^\flat=g(B,\cdot)$ and $F=\alpha(K)$. The two-term flux condition gives $F=\tau C$ off the axis, so $F$ is invariant. It is smooth and zero on $A$ by its definition. Thus $dF$ annihilates $TA$ there. The same normal rotation argument, for the full circle, gives $dF=0$ there. Cartan's formula now gives $\mathcal L_K\alpha=i_Kd\alpha+dF=0$ on $A$. Since its points are fixed, the linear isotropy preserves $\alpha$ at each of them, hence preserves the physical normal plane $\ker\alpha=B^\perp$. This plane carries the nontrivial rotation representation. Invariance of $H$ forces $dH|_{B^\perp}=0$ at every axis point, again contradicting (2). The distinction between an abstract transverse disk and the Euclidean normal plane matters in this argument.

Consequently the nondegenerate two-term case has $|m|=1$, a free action, and an ordinary smooth disk as quotient. In primitive Boozer labels this is $|M|=1$. The argument allows different meridional windings $N$. Over a disk the principal circle bundle is trivial. This recovers the near-axis helicity restriction via isotropy. [Landreman, thesis, §2.7, for the near-axis curvature restriction](https://terpconnect.umd.edu/~mattland/assets/pdf/Landreman_PhD_thesis_MIT.pdf#page=26)

**An axis filter even for weak candidates.** Suppose $A$ is Morse–Bott elliptic and $B\ne0$ on it. On $A$ one has $u=cB$, and $[B,u]=0$ makes $c$ constant along the closed $B$-orbit. If $H|_A$ varies, the identity $u(H)=0$ therefore forces $u=0$ on $A$. At a stationary point of $H|_A$, $dH(B)=0$. Differentiate $B\times u=\nabla p$ at this point. The map $w\mapsto B\times D_wu$ equals the Hessian of $p$ with one index raised, and has rank two. Thus the image of $Du$ together with $B$ spans three-space. Differentiating $u(H)=0$ gives $dH\circ Du=0$. It follows that $dH=0$, and (2) forces zero curvature at that stationary point. This gives a simple exclusion test using just the field on the axis, even in an interval full of rational magnetic tori.

For example, **both nonsymmetric families of Landreman (2026) fail this weak test** on any solid torus containing their axis.

* In the integer-transform family the field on the axis is $\gamma'(\zeta)$ with $\gamma=(r\cos\zeta,r\sin\zeta,(\epsilon/2)\sin 2\zeta)$, $r=\sqrt{1-\epsilon^2}>0$. Thus $H^2=r^2+\epsilon^2\cos^2 2\zeta$ varies for $0<\epsilon<1$. The vertical component of $\gamma'\times\gamma''$ is $r^2$, so curvature never vanishes. The pressure is a nonzero affine function of $(v_1+\epsilon/2)^2+v_2^2$ in the paper's regular field-line labels $(v_1,v_2)$, verifying the Morse–Bott condition. [Landreman, §§2.2–2.3, equations (12)–(20)](https://arxiv.org/html/2609.26742v2#S2.SS2)
* In the sheared family the axis is a plane ellipse $(a\cos\zeta,b\sin\zeta,0)$ with $a,b>0,\ b^2-a^2=\epsilon>0$, so its curvature is positive. On it the paper gives $B_z=0$, $B_x+iB_y=i\sin(\pi/2+i\nu)/(2K_c)$, where $K_c=b\cos\zeta-ia\sin\zeta,\ \nu=(\epsilon/2)\sin 2\zeta$. Thus $H(0)=1/(2b)$ and $H(\pi/2)=1/(2a)$ differ. Pressure is a nonzero affine function of $X^2+Y^2$ in smooth transverse coordinates. The weak exclusion follows in this family too. [Landreman, §§3.1–3.2, equations (31)–(33), (40), (48)–(50)](https://arxiv.org/html/2609.26742v2#S3.SS1)

## 3. A pressure-normalization counterexample

Even for the full equations in the brief, the assertion “the pressure-normalized $u$ must be Killing” would be false. In an axisymmetric Grad–Shafranov solution with rotational generator $R_0=\partial_\phi$ and flux $q$ chosen by $B\times R_0=\nabla q$, one has $u=p'(q)R_0$. An explicit family exhibits both the variable-period issue and a possible failure of the raw quotient at a degenerate axis.

Use cylindrical coordinates $R,\phi,z$ away from the straight rotation axis. Fix $x_0>0,\ F_0>0$, put $x=R^2/2$, choose $c=0$ or $1$, and define

$$
\begin{split}
 v(x)&=\cosh(x-x_0),\\
 h(x)&=\int_{x_0}^{x}\sinh(x-t)
        \left(c+\frac{2-v(t)}{t}\right)\,dt,\qquad
 q=h(x)+z^2v(x),\\
 p(q)&=-cq-q^2/2,\qquad F(q)=\sqrt{F_0^2-8q},\\
 B&=\frac{q_z e_R+F e_\phi-q_R e_z}{R}.
\end{split}
\tag{3}
$$

At $(x_0,0)$, $h=h'=0,\ h''=c+1/x_0>0$, and $q_{zz}=2$, $q_{xz}=0$. Rotating a small sublevel disk of this nondegenerate minimum gives a solid torus with nested tori and nonzero field. The integral solves $h''-h=c+(2-v)/x$ and $v''=v$. Hence

$$
 \Delta^*q=(R^2\partial_x^2+\partial_z^2)q=R^2(q+c)+4
           =-R^2p'(q)-FF'(q).
$$

The cylindrical divergence vanishes by equality of mixed derivatives. The curl has components $(-F'q_z,\Delta^*q,F'q_R)/R$, so $J=-p'(q)R_0-F'(q)B$, and $B\times R_0=\nabla q$. Thus $u=p'(q)R_0$ satisfies all three weak equations, $B\cdot u=p'F$ is a flux function, and the full current and force equations hold. On the regular branch $q$ is a function of $p$. Also $H^2=(F^2+q_R^2+q_z^2)/R^2$ has nonzero radial derivative at the magnetic axis. On the midplane it is strictly monotone near that axis, and each small $q>0$ oval meets the midplane on both sides. Thus these surfaces have varying $H$.

For $c=1$, pressure itself has a nondegenerate axis and the profiles are smooth in $p$ up to it. The least $u$-period $2\pi/(1+q)$ varies. Directly, $\mathcal L_{fR_0}g=df\otimes R_0^\flat+R_0^\flat\otimes df$ for $f=p'(q)$, which is nonzero on the shell. The physical rotation still preserves $B,p$.

For $c=0$, pressure is smooth but has a degenerate critical axis. The raw $u=-qR_0$ fixes every point of that circle although its neighboring orbits are full longitudinal circles. Two different core points have distinct singleton orbits. Any two open saturated neighborhoods of the respective points intersect because each contains all rotational circles with meridional coordinates sufficiently close to the common axis coordinates. The raw quotient is non-Hausdorff, even though the rotation quotient is a smooth disk. Here the profiles expressed in the regular pressure variable, in particular $C(p)=-qF(q)$, need not be differentiable functions of $p$ at its critical endpoint. This example concerns smooth physical fields and the regular-pressure equations. It distinguishes an assumption of smooth *endpoint profiles in $p$* from smoothness in the underlying flux $q$.

## 4. What descends and how to reconstruct the equilibrium

Write $\pi$ for the projection on a free region. A form is pulled back from the base if it is invariant and its contraction with $K$ vanishes. In particular

$$
 \pi^*\omega=i_K\mu,\qquad b=\pi_*B,\qquad
                   i_b\omega=-d\Psi .                                  \tag{4}
$$

Indeed $K$ preserves volume, $i_Ki_K\mu=0$, and $i_Bi_K\mu=-i_Ki_B\mu=-d\Psi$. The 2-form $\omega$ is an area form since $K$ is nonzero. Both $\Psi$ and $H$ are functions on the quotient. In (4), $B$ is projectable by $[K,B]=0$, and $b$ is nonzero on the regular circles $\Psi=\mathrm{const}$. On a free transitive core fibre $b=0$ at the disk center. The volume of a saturated region is $2\pi$ times its base area, by integration over the fibres.

Choose a section and a fibre angle $t$ of period $2\pi$. In this trivialization

$$
 K=\partial_t,\qquad \mu=dt\wedge\omega,\qquad B=b+v\partial_t ,
$$

where $v$ is a base function. We use the same notation for a base object and its pullback. In one circuit of a regular base circle the magnetic flow turns the fibre by $\Delta=\int_0^{P_b}v(\gamma_b(s))\,ds\bmod 2\pi$, where $s$ is $b$-flow time and $P_b$ its period. This follows by integrating $\dot t=v$. The return is a rotation for every starting fibre angle. Its angle is independent of the section modulo $2\pi$. Rational $\Delta/(2\pi)$ gives all closed magnetic lines on that torus, and irrational $\Delta/(2\pi)$ gives dense lines. Scalar derivatives such as $B(H)=b(H)$ are base data, even though the fibre displacement is invisible in the path of $b$.

**A profile identity.** Assume the full current equation. Put $\alpha=g(B,\cdot)$ and $F(\Psi)=\tau C(p)$. Since $d\alpha=i_J\mu$,

$$
 \mathcal L_K\alpha=i_Kd\alpha+d(\alpha(K))
                   =-D\,d\Psi+dF.
$$

The right hand side is pulled back from the base. Integrating its pullback under the $K$-flow over a full period gives zero on the left, because the last pullback of $\alpha$ equals the first. Thus

$$
 \mathcal L_K\alpha=0,\qquad
 D=\frac{dF}{d\Psi}=\frac{1}{\tau}\frac{d(\tau C)}{dp},\qquad
 J=-P'(\Psi)K-F'(\Psi)B,\quad p=P(\Psi),\quad P'=1/\tau .
 \tag{5}
$$

This works at zeros of $C$ too. It gives a profile/period consistency check without dividing by $C$. If $D=C'$ in the pressure variable, then $C\,d\tau/dp=0$. In general $D=C'$ in that variable would be an extra restriction. The normalized identity in (5) agrees with the current decomposition in Theorem 9.4 of Burby, Kallinikos and MacKay. [Some mathematics for quasi-symmetry](https://arxiv.org/pdf/1912.06468#page=15)

**Exact base equation with a metric condition on the total space.** Under (5), $\alpha=a+F\,dt$ for a base 1-form $a$. Invariance alone would not make $\alpha$ horizontal, since $\alpha(K)=F$. On regular shells the equations become

$$
 i_b\omega=-d\Psi,\qquad
                 da=-(P'+F'v)\,\omega,                                 \tag{6}
$$

$$
 \operatorname{vol}_{g}=dt\wedge\omega,\qquad
                 g(b+v\partial_t,\cdot)=a+F\,dt.                       \tag{7}
$$

To verify (6), use $i_B\mu=v\omega+dt\wedge d\Psi$. The horizontal and vertical parts of $d(a+Fdt)=-P'i_K\mu-F'i_B\mu$ give (6) and $dF=F'd\Psi$, respectively. A different section $t'=t+\lambda$ changes $v$ to $v+b(\lambda)$ and $a$ to $a-Fd\lambda$. Equations (6) agree since $d\Psi\wedge d\lambda=b(\lambda)\omega$.

Conversely, take smooth base data as in (6), $P'\ne0$, and an oriented positive metric satisfying (7). Define $K=\partial_t,\ B=b+vK,\ u=P'K,\ p=P(\Psi)$. Then $d(i_B\mu)=0$, by the displayed expression for $i_B\mu$, and $d(i_u\mu)=d(P'\omega)=0$. Also $i_ui_B\mu=dp$. The preceding exterior derivative calculation gives $\operatorname{curl}_g B=-P'K-F'B$, hence exact force balance for $g$. Finally $H^2=a(b)+Fv$ is basic and $g(B,u)=P'F$ is a flux function. This proves sufficiency of (6)–(7) for the full system in that metric. For sufficiency in the *physical problem*, $g$ must be the pullback of the Euclidean metric by a single-valued embedding of the solid torus into $\mathbb R^3$. One must also impose regularity at the center, the prescribed surface topology, varying $H$, and the absence of Euclidean symmetry. Flatness is a local necessary condition for that embedding. Global monodromy and injectivity matter.

**Closed-field-line qualification.** It is possible to do the reduction without silently assuming $D(p)$. Suppose just force balance, the weak equations and $B\cdot u=C(p)$. Write $\bar\alpha$ for the circle average of pullbacks of $\alpha$. Then $e=\alpha-\bar\alpha$ vanishes on $K$ and $B$, since $\alpha(K)=F$, $\alpha(B)=H^2$ are invariant and both vector fields are invariant. On the regular shell,

$$
        e=h\,d\Psi,\qquad \langle h\rangle_K=0,\qquad B(h)=0 .
        \tag{8}
$$

Indeed $i_Bd\alpha=dp$ by force balance. Averaging commutes with $d$ and with contraction by $B$, giving $i_Bde=0$, hence $B(h)d\Psi=0$. Write $\bar\alpha=a+Fdt$. Now $i_K d\bar\alpha=-dF,\ i_Bd\bar\alpha=dp$. These two contractions determine the 2-form since $K,B$ are independent in dimension three. They equal those of $-P'i_K\mu-F'i_B\mu$. Thus (6) still holds. Conversely, replacing the right hand side of the second equation in (7) by $a+Fdt+h\,d\Psi$, with (8), leaves $i_Bd\alpha=dp,\ H^2=a(b)+Fv$, and the two-term condition intact. On any dense magnetic torus, $B(h)=0$ forces $h$ to be constant on the torus and its zero average forces $h=0$. Continuity gives the same on limits of such tori. On an open interval of closed magnetic lines, $h$ remains a possible term in (8). The full profile hypothesis (5) eliminates it. For purely weak candidates even $\alpha(K)=F(\Psi)$ needs checking. Orbit closure is therefore an insufficient test of Boozer quasisymmetry.

## 5. A rigidity target on the disk

On the full profile branch, $[K,B]=0$, (5), and preservation of $\mu$ give the following identities for the Euclidean strain $S=\tfrac12\mathcal L_Kg$.

$$
                     S(B,\cdot)=0,\qquad \operatorname{tr}_g S=0 .      \tag{9}
$$

The first follows by Lie differentiating $g(B,\cdot)=\alpha$, and the second is $\operatorname{div}K=0$. Thus a nonzero strain has eigenvalues $0,\lambda,-\lambda$ and null direction $B$. Since $B$, its squared length and its metric dual are invariant, only the metric on the two-plane $\ker\alpha$ can vary along the fibre in bundle coordinates. The determinant of this transverse metric in an invariant frame is fixed by (7). A positive two-dimensional metric with fixed determinant has two independent components. Rigidity would have to eliminate both. For example, on a regular patch take a $K$-invariant vector $Y$ transverse to the tori. It suffices to prove $K(g(K,K))=K(g(K,Y))=0$. By (9) this kills the $K$-row as well as the $B$-row of $S$ in the basis $B,K,Y$. The trace then kills the last component. For comparison with strain conditions derived independently of force balance, see [Burby et al., Characterization of admissible quasisymmetries](https://arxiv.org/html/2403.03352v3).

There is also a scalar measure of exactly what averaging discards. Put $\bar g=\langle g\rangle_K$ on the total space. At a point, all the positive matrices $\Phi_t^*g$ in a fixed frame have the same determinant by volume preservation. Strict concavity of $\log\det$ gives $\operatorname{vol}_{\bar g}/\mu\ge1$, with equality precisely when all these matrices agree there. Indeed the second derivative of $\log\det(G+sA)$ at zero is $-\operatorname{tr}[(G^{-1/2}AG^{-1/2})^2]$, strictly negative for a nonzero symmetric variation. Consequently equality everywhere is equivalent to $K$ being Killing. An averaged metric always supplies an invariant horizontal metric on the quotient. Neither this construction nor solving its averaged Grad–Shafranov equation establishes equality or flat Euclidean reconstruction. General MHD equilibria already admit hidden circle actions under nondegeneracy hypotheses. [Burby, Kallinikos and MacKay, Generalized Grad–Shafranov equation](https://arxiv.org/abs/2005.13664)

**Why this is the right Killing test.** If $K$ is Euclidean Killing, it preserves $B,p$ by construction. Conversely, suppose a nonzero Euclidean Killing field $Z$ preserves $B,p$ on a connected shell of nonconstant-strength tori. It also preserves $H$. Where $dH|_{T_s}\ne0$, $Z$ is collinear with $K$ since both annihilate $p,H$. Every $B$-line reaches that open set because its projection travels around the entire base circle. Collinearity therefore holds everywhere by $[Z,B]=[K,B]=0$. Write $Z=fK$. Commutation with $B$ gives $B(f)=0$, and the two divergence equations give $K(f)=0$. Thus $f=f(p)$. In Euclidean space the Killing equation implies $Z=a+\Omega x$ with $\Omega$ a constant skew matrix (differentiate the equation and permute indices to get all second derivatives zero). The trajectories here stay on compact tori. A nonzero translation or a screw with nonzero axial drift has unbounded trajectories, leaving only a rotation about a line. It cannot vanish on an entire torus, so $f$ never vanishes. Its least period off its rotation axis is constant. Since $K$ has least period $2\pi$, $|f|$ and hence $f$ are constant. On a full such foliation a proof that $S=0$ would prove ordinary axisymmetry. Finding $S\ne0$ at one point of an exact embedded solution on such a shell would exclude every continuous Euclidean symmetry of that solution.

**An exact test on an existing equilibrium.** For the full profile system one can find or reject the circle direction before trying to solve for a new embedding. On a regular shell use Hamada angles $\theta,\phi$ of period $2\pi$, in which $B,J$ have angular components depending only on $p$ and $\mu=\rho(p)\,dp\wedge d\theta\wedge d\phi$. These coordinates follow by applying the commuting-frame construction of §1 to $B,J$, since the curl of force balance gives $[B,J]=0$. The two flows preserve volume, so the density in their straight angles is constant on each torus. Consider the Fourier support of $H(p,\theta,\phi)$. A nonzero coefficient of wavevector $(k,l)$ requires

$$
                            kn+lm=0                                   \tag{10}
$$

for the primitive generator $K=n\partial_\theta+m\partial_\phi$. Indeed $K=-\tau(J+DB)$ has constant angular components on each torus, and with a common primitive period they are the same integers throughout the shell. Equation (10) is precisely the Fourier coefficient condition for $K(H)=0$. Two nonparallel wavevectors, even on different tori in one consistently marked shell, exclude the full system. One nonzero wavevector determines the candidate up to sign.

For sufficiency on the shell, check (10) for all modes, check that $K$ is transverse to $B$ within each torus, and check that $g(B,K)$ is a flux function. In these angles $i_Ki_B\mu=\sigma(p)\,dp$ with $\sigma\ne0$ by transversality. Set $u=K/\sigma$. It satisfies the cross-product, divergence, field-strength and two-term conditions. Force balance now gives $J+u=-D B$, and the scalar $D$ depends only on $p$ because all three angular vectors have flux-function components. This proves the test. On dense magnetic tori the check of $g(B,K)$ also follows from $B(g(B,K))=(dp+dH^2)(K)=0$, using force balance and commutation. The fixed integer-direction test in *Hamada* coordinates uses the full current profiles. On a rational plateau the more general two-term reduction is (8).

## What remains open and what to pursue

1. **First check the axis of each proposed equilibrium.** Determine whether $B$ is nonzero, the transverse pressure Hessian is definite, $H$ is constant along the axis, and its curvature vanishes anywhere. Section 2 shows exactly which failures exclude a smooth two-term field and which already exclude a weak field. For candidates passing these checks, determine the fibre class, period and the profile identity (5). Check the projected return angle before using density of magnetic lines.
2. **Test Euclidean flatness in the two remaining metric components.** On the principal circle bundle over the disk use (6)–(7), and in product coordinates write $g_{ij}=\partial_i X\cdot\partial_j X$ for an embedding $X(\Psi,\chi,t)$ off the axis. A concrete first problem is the linearization at an axisymmetric solution. Keep $K=\partial_t$ in the family and decompose the metric variation into fibre Fourier modes. At every nonzero mode $k$, (7) gives $\dot g_k(B,\cdot)=0$ and $\operatorname{tr}_g\dot g_k=0$, since all variations of the base data and of the components of $B$ are fibre independent. Flatness gives $(D\operatorname{Riem})_g[\dot g_k]=0$ because the background is invariant. Solve this linear system with smooth disk-center conditions in Cartesian disk coordinates, allowing the outer flux torus to deform. A vanishing theorem here would be an infinitesimal rigidity result. A surviving mode would supply explicit data for the nonlinear compatibility test. For two-term-only rational bands retain (8) in that calculation.
3. **For construction, solve the pointwise lift as well as the base equation.** An invariant base solution with prescribed $P,F,\omega,a,v$ must lift to a periodic, globally embedded flat metric with the same volume and magnetic 1-form. Test the full $t$-dependent equations before the acceptance residuals. A reconstruction with $S\ne0$, varying $H$, and the required torus filling would meet the symmetry part of the target. On a closed-line interval keep the weak and two-term tests distinct. An alternative, not pursued here, is to match the first nonzero fibre mode of the curvature equations to the higher-order near-axis compatibility conditions. [Landreman and Sengupta, Constructing stellarators with quasisymmetry to high order](https://arxiv.org/abs/1908.10253)

Existence of a genuinely nonaxisymmetric exact Boozer equilibrium remains open here. The unresolved step on the full profile branch is to force $S=0$ using flatness and global closure, or to realize $S\ne0$ by an embedded solution. Degenerate or null magnetic axes and pressure-flat regions also lie outside the elliptic-axis theorem. All calculations in this report are analytic and the checks are given in the text.
