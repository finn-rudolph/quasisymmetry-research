# M188 — proofs

All statements are internally checked, not refereed. Numerical statements are in `result.md`.

## 0. Setting and notation

- $\mathbf B=\nabla\Phi$ is a nonvanishing vacuum field on a connected open $U\subset\mathbb R^3$, and $V\subset U$ is a
  compact invariant solid torus. $F=|\mathbf B|^2$. Lines are parametrized by potential time $t$, $dx/dt=\mathbf B/F$,
  so $\Phi=t$ along a line.
- $\Phi$ is multivalued on $V$. Its period around the generator of $\pi_1(V)$ is $\oint\mathbf B\cdot dl\ne0$;
  normalize it to $2\pi$ ($G=1$).
- **Level disks.** $\Phi:V\to\mathbb R/2\pi\mathbb Z$ is a proper submersion, also on $\partial V$, where $\mathbf B$
  is tangent. Its fibres $\Sigma_s$ are compact, connected (the period is that of a generator) and, by the exact
  homotopy sequence of the fibration, simply connected. So each $\Sigma_s$ is a closed disk transverse to
  $\mathbf B$, and every line of $V$ crosses every $\Sigma_s$. $P:\Sigma_0\to\Sigma_0$ is the return after potential
  time $2\pi$. It preserves the flux form $\mu=\iota_{\mathbf B}\mathrm{vol}$.
- A *nonresonant angular QS torus* is a smooth invariant torus $S\subset V$ bounding a solid torus $V_S\subset V$,
  with a smooth angle $\alpha$ on $\Gamma=S\cap\Sigma_0$ in which $P|_\Gamma$ is the rotation by $2\pi\iota$, and
  $F=f(M\alpha+(M\iota-N)t)$ along the line through the point of $\Gamma$ with angle $\alpha$, with $f$ nonconstant,
  $2\pi$-periodic and $M\iota-N\ne0$. *Transverse* means in addition $M\ne0$. A leaf of a smooth filling with
  nonconstant $|\mathbf B|=b(M\vartheta_B-N\varphi_B)$ is of this kind: in vacuum $\mathbf B^\flat|_S=d\varphi_B$, so
  $\varphi_B=\Phi$ up to a constant and $\alpha=\vartheta_B-\iota\varphi_B$ is constant on lines.

Two consequences of nonresonance are used throughout. Let $S$ be a nonresonant angular QS torus.

- **(N1)** Along every line of $S$ the phase $M\alpha+(M\iota-N)t$ runs over all of $\mathbb R$. So every line of $S$
  attains $\max f$ and $\min f$.
- **(N2)** $F$ is subharmonic, $\Delta F=2|\nabla\mathbf B|^2\ge0$, and not constant on $V_S$. By the strong maximum
  principle $F<\max f$ in the interior of $V_S$. By Hopf's lemma $\partial_\nu F>0$ at every point of $S$ where
  $F=\max f$, with $\nu$ the outward normal.

## 1. Field-line chart (structure; used in §5)

**Lemma 1.** Suppose $P=\mathrm{id}$. Let $(u,v)$ be coordinates on $\Sigma_0$ with $\mu=du\wedge dv$, carried along the
lines, and let $X(u,v,t)$ be the position. Then $X$ is $2\pi$-periodic in $t$ and
$$X_t=X_u\times X_v ,\qquad |X_t|^{2}=1/F .$$
Conversely a $t$-periodic embedding solving $X_t=X_u\times X_v$ is a vacuum field $\mathbf B=\nabla t$ with identity
return. The Euclidean metric is $dt^2/F+h_{ij}\,da^ida^j$ with $\det h=1/F$.

*Proof.* $\mathbf B=\nabla t=\nabla u\times\nabla v$ (curl-free and divergence-free with first integrals $u,v$ and
$\mu=du\wedge dv$). With $J=X_t\cdot(X_u\times X_v)$ the dual basis gives $\nabla t=(X_u\times X_v)/J$ and
$\nabla u\times\nabla v=X_t/J$. Hence $X_t=X_u\times X_v=J\mathbf B$ and $J=|X_u\times X_v|^2=J^2F$. The converse
reads the same identities backwards. $X_t\perp X_u,X_v$ gives the block form of the metric. $\square$

Componentwise this is $\dot X_i=\tfrac12\epsilon_{ijk}\{X_j,X_k\}$, the Nahm equation of the area-preserving
diffeomorphisms of the disk. With the isotropic $N(\zeta)=(1-\zeta^2,i(1+\zeta^2),2\zeta)$ and $\eta=N(\zeta)\cdot X$
it has the Lax form $\eta_t=\tfrac1{2i}\{\eta,\partial_\zeta\eta\}$ (use $N\times N'=2iN$). A closed-line vacuum
field is a periodic orbit of this flow. For a transverse torus with $P=\mathrm{id}$ the condition is
$|X_t|^{-2}=f(M\alpha-N't)$ on $\Gamma\times S^1$, $N'=N-M\iota\in\mathbb Z\setminus0$.

## 2. Reversing isometries

**Lemma 2.** Let $R$ be a Euclidean isometry with $R(V)=V$ and $R^*\Phi=-\Phi+c$ on $V$ (equivalently
$R_*\mathbf B=-\mathbf B$). Then exactly one of the following holds.

- (a) $R$ is the reflection in a plane $\Pi$. Two level disks lie in $\Pi$, and $P=\mathrm{id}$.
- (b) $R$ is the half-turn about a line $\ell$, and $\mathbf B\perp\ell$ on $\ell\cap V$.

*Proof.* $R$ acts on the circle of values of $\Phi$ by $s\mapsto c-s$, which has exactly two fixed values $s_0$ and
$s_1=s_0+\pi$. So $R$ maps each of the two disjoint disks $\Sigma_{s_0},\Sigma_{s_1}$ to itself and by Brouwer has
fixed points $p_0\in\Sigma_{s_0}$, $p_1\in\Sigma_{s_1}$. An isometry of $\mathbb R^3$ with two fixed points fixes the
line $\ell$ through them. It is not the identity, so it is a rotation about $\ell$ by an angle $\beta\ne0$ or a
reflection in a plane containing $\ell$.

Rotation: $dR$ maps $\mathbf B(p_0)$ to $-\mathbf B(p_0)\ne0$. A rotation about $\ell$ does this only for
$\beta=\pi$ and $\mathbf B(p_0)\perp\ell$. The same holds at every point of $\ell\cap V$. This is (b).

Reflection: at $x\in\Pi\cap V$, $dR$ maps $\mathbf B(x)$ to $-\mathbf B(x)$, so $\mathbf B(x)\perp\Pi$. At $p_0$,
$T_{p_0}\Sigma_{s_0}=\mathbf B(p_0)^\perp$ is the direction plane of $\Pi$, on which $dR=\mathrm{id}$. $R$ restricts to
an isometry of the connected surface $\Sigma_{s_0}$ with a fixed point and identity differential there, so it is the
identity: $\Sigma_{s_0}\subset\Pi$. Likewise $\Sigma_{s_1}\subset\Pi$. Let $h:\Sigma_{s_0}\to\Sigma_{s_1}$ be the flow
map. $R$ maps the segment from $a$ forward to $h(a)$ onto the segment from $a$ backward to $h(a)$, both endpoints
being fixed. So the forward line from $h(a)$ returns to $a$, and $P=\mathrm{id}$. $\square$

**Corollary 2 (parity; (B) of the brief, re-derived).** In case (a) no nonresonant angular QS torus $S\subset V$ has
$M\ne0$, for any filling and any amplitude.

*Proof.* $P=\mathrm{id}$, so $\iota\in\mathbb Z$ on $S$ and $N'=N-M\iota\in\mathbb Z\setminus0$. Measure $t$ from
$\Sigma_{s_0}\subset\Pi$. $R$ maps the line through $a\in\Gamma=S\cap\Sigma_{s_0}$ to itself, reversed, and
$F\circ R=F$. So $f(M\alpha(a)-N't)=f(M\alpha(a)+N't)$ for all $t\in\mathbb R$ and all $a\in\Gamma$. As $M\ne0$ and
$\alpha:\Gamma\to\mathbb R/2\pi$ is onto, $f$ is even about every point, hence constant. $\square$

**Remarks.**
1. *Case (b) forces nothing.* The paraboloidal members of the exact family of `refs/vacuum_nested_surfaces.tex` with
   $v_0=\delta=0$ have the reversing half-turn $(u,v,\zeta)\mapsto(u,-v,-\zeta)$ about the $x$-axis, and the
   field-preserving half-turn $\zeta\mapsto\zeta+\pi$ about the $z$-axis. Their transform is constant and can be
   irrational. Check: the map sends $X\mapsto(X_1,-X_2,-X_3)$, $z_1\mapsto\bar z_1$ and $z_2\mapsto 2K+2iK'-z_2$, so
   $(\Phi_u,\Phi_v,\Phi_\zeta)\mapsto(-\Phi_u,\Phi_v,\Phi_\zeta)$, which is $\Phi\mapsto-\Phi+c$.
2. *So closure by a reversing Euclidean symmetry of $(V,\mathbf B)$ means a mirror, and a mirror excludes transverse
   QS.* A field-preserving finite symmetry forces no closure either (same example).
3. If a reversing mirror $\Pi$ does not preserve $V$, the argument of Corollary 2 still applies to every leaf that
   meets $\Pi$ in a level circle (BRIEF_NOTES (B), steps 4–7).
4. *Identity return does not need a mirror.* The paraboloidal members with two periods have $P=\mathrm{id}$
   ([a712a9f3]). By (a) a mirror needs a level disk lying in a plane normal to $\mathbf B$. For generic phase
   $\delta$ no level disk through five tested lines is planar (`nomirror.py`, numerical; `result.md`, result 1).

## 3. Continuous similarity symmetry

**Lemma 3.** Let $\sigma_s$, $|s|<\epsilon$, be similarities $x\mapsto e^{\lambda s}R_sx+b_s$ of $\mathbb R^3$,
continuous in $s$, $\sigma_0=\mathrm{id}$, $\lambda\ne0$, $R_s$ orthogonal, mapping lines of $\mathbf B$ to lines of
$\mathbf B$ wherever both are defined: $\Phi\circ\sigma_s=a(s)\Phi+c(s)$ locally, $a(s)>0$. Then no compact invariant
torus $S\subset U$ bounding a compact solid torus $V_S\subset U$ is a nonresonant angular QS torus. This includes
$M=0$.

*Proof.* $F\circ\sigma_s=a(s)^2e^{-2\lambda s}F$. First $a\equiv1$ near $V_S$: for small $s$ the generator of
$\pi_1(V_S)$ and its image under $\sigma_s$ are homotopic in $U$, and the period of the closed form $d\Phi$ on both
is $2\pi$. Take $s$ small with $\lambda s<0$. $S_s=\sigma_s(S)$ is an invariant torus, and by (N1) every line of $S_s$
attains the value $e^{-2\lambda s}\max f>\max f$. By (N2), $F\le\max f$ on the invariant set $V_S$. So
$S_s\cap V_S=\emptyset$. Fix $x_0$ in the interior of $V_S$. For small $s$, $\sigma_s^{-1}x_0$ is in the interior of
$V_S$, so $x_0$ is in the interior of $\sigma_s(V_S)$. The connected set $V_S$ misses the boundary $S_s$ of
$\sigma_s(V_S)$ and contains an interior point of it, so $V_S\subset\sigma_s(V_S)$. But
$\operatorname{vol}\sigma_s(V_S)=e^{3\lambda s}\operatorname{vol}V_S<\operatorname{vol}V_S$. $\square$

**Example (conical class).** $\Phi=\operatorname{Re}h(\zeta)$ with $\zeta$ the stereographic coordinate of $x/|x|$ and
$h$ holomorphic with a logarithmic period. The radial projection is a harmonic morphism, so $\Phi$ is harmonic. Lines
lie on spheres and on the cones $\operatorname{Im}h=\Psi$, and close; $V=\{(r,\Psi)\in\text{disk}\}$ is a solid
torus with $P=\mathrm{id}$ and, for generic $h$, no Euclidean symmetry. $F=E(\Phi,\Psi)/r^2$. Lemma 3 applies with
dilations. Directly: by (N1), $r^2\max f=\max_tE(t,\Psi)$ on $\Gamma$, so $\Gamma$ would be a graph over $\Psi$.

**Remark (translation-invariant fields).** These are excluded by the hypothesis of the brief. For completeness:
$\Phi=\operatorname{Re}h(x+iy)$ has planar closed lines around a logarithmic singularity, $V=\{(\Psi,z)\in\text{disk}\}$
and $P=\mathrm{id}$. In the conformal coordinate $w=\Phi+i\Psi$, $\log(dz/dw)=\pm iw+p(w)$ with $p$ holomorphic and
periodic, because the tangent of a simple closed line turns once. So
$A_{\log}(\Psi)=\oint\log F\,d\Phi=\pm4\pi\Psi+\text{const}$ is strictly monotone. By Lemma 4 below a nonresonant
torus would have $\Psi$ constant on its section, which is a closed curve in the $(\Psi,z)$ plane. So there is none.

**How the conclusions handle continuous symmetry.** Continuous Euclidean symmetry is excluded by hypothesis and is not
needed in any proof here. Lemma 3 shows that a continuous similarity symmetry with dilation, which is not Euclidean
and so is allowed by the brief, excludes every nonresonant angular QS torus.

## 4. Finite return: invariants constant on the section

**Lemma 4 ((A) of the brief, with extrema).** Let $P^q=\mathrm{id}$ on $\Sigma_0$ and let $S$ be a nonresonant
angular QS torus with section $\Gamma$. For $a\in\Sigma_0$ and continuous $g$ put
$A_g(a)=\int_0^{2\pi q}g(F(a,t))\,dt$, $m_+(a)=\max_tF(a,t)$, $m_-(a)=\min_tF(a,t)$. Then every $A_g$, $m_+$ and
$m_-$ is constant on $\Gamma$. $A_g$ is $P$-invariant on $\Sigma_0$, and real analytic for analytic $g$. Moreover $m_+<\max f$ inside
$\Gamma$, and $m_+>\max f$ at points outside $\Gamma$ close to it.

*Proof.* $\iota=j/q$ on $\Gamma$ and $(M\iota-N)2\pi q=2\pi(Mj-Nq)$ is a nonzero multiple of $2\pi$, so the integral
over $[0,2\pi q]$ is a full number of periods of $f$ and does not depend on $\alpha$. $m_\pm$ by (N1). The inequality
inside is (N2). Outside: a line through a point close to $S$ stays close to $S$ for time $2\pi q$, passes within
$O(\delta)$ of a point where $F=\max f$, on the outer side, and $\partial_\nu F>0$ there by (N2). $\square$

So a candidate section is a closed curve around the fixed set of $P$ on which all of these functions are constant.
This is the test T1 of `result.md`.

## 5. Closure to second order at $c\nabla\phi$

Cylindrical coordinates $(R,\phi,z)$, $\{a,b\}=a_Rb_z-a_zb_R$, $\Delta^*=\partial_R^2-R^{-1}\partial_R+\partial_z^2$,
$\langle\cdot\rangle$ the $\phi$-average.

**Proposition 5.** Let $\Phi=\phi+\eta\Phi_1+\eta^2\Phi_2+O(\eta^3)$ be harmonic near a compact solid torus of
revolution, $\langle\Phi_1\rangle=0$,
$\Phi_1=\sum_{m\ge1}(a_m\cos m\phi+b_m\sin m\phi)$ with $a_m,b_m$ functions of $(R,z)$. Then the return map on the
half-plane $\phi=0$ is
$$P=\mathrm{id}+2\pi\eta^2\Big[R\,(\partial_z\psi_2,-\partial_R\psi_2)+R^2\nabla\langle\Phi_2\rangle\Big]+O(\eta^3),
\qquad \psi_2=\frac{R^3}{2}\sum_{m\ge1}\frac1m\{b_m,a_m\}.$$
On a simply connected section there is an axisymmetric harmonic $\langle\Phi_2\rangle$ with $P=\mathrm{id}+O(\eta^3)$
if and only if $\Delta^*\psi_2=0$.

*Proof.* With $x=(R,z)$, $dx/d\phi=R^2\nabla\Phi/\Phi_\phi=\eta f_1+\eta^2f_2+O(\eta^3)$, $f_1=R^2\nabla\Phi_1$,
$f_2=R^2\nabla\Phi_2-R^2\nabla\Phi_1\,\partial_\phi\Phi_1$. As $\langle f_1\rangle=0$, second-order averaging gives
$P=\mathrm{id}+2\pi\eta^2(\langle Df_1\cdot U\rangle+\langle f_2\rangle)$ with $U=R^2\nabla W$, $W_\phi=\Phi_1$,
$\langle W\rangle=0$. $W$ is harmonic, so $W_{\phi\phi}=-R\,\partial_j(R\,\partial_jW)$. Then
$$(Df_1\cdot U)_i-R^2\partial_iW_\phi\,W_{\phi\phi}
=R\big[\partial_j(R^2W_{\phi i})\,RW_j+R^2W_{\phi i}\,\partial_j(RW_j)\big]=R\,\partial_j\big(R^3W_{\phi i}W_j\big).$$
$\langle W_{\phi i}W_j\rangle$ is antisymmetric in $(i,j)$ because
$\langle\partial_\phi(W_iW_j)\rangle=0$, so it equals $\epsilon_{ij}\tfrac12\langle\{W_\phi,W\}\rangle$. With
$W=\sum(a_m\sin m\phi-b_m\cos m\phi)/m$ one gets $\langle\{\Phi_1,W\}\rangle=\sum\{b_m,a_m\}/m$. This is the formula.
For the last claim put $\chi=\langle\Phi_2\rangle$. $P_2=0$ reads $\chi_R=-\psi_{2,z}/R$, $\chi_z=\psi_{2,R}/R$. The
integrability condition is $\Delta^*\psi_2=0$, and then $\chi$ is harmonic. $\square$

**Consequences.**
1. Every $\Phi_1$ with zero mean keeps $P=\mathrm{id}$ to first order. The second-order condition is one scalar
   equation in two variables, quadratic in $\Phi_1$.
2. *Reflection class.* $\Phi_1$ odd about the plane $\phi=\phi_0$ has
   $(a_m,b_m)=c_m(-\sin m\phi_0,\cos m\phi_0)$, so every bracket vanishes.
3. *Solutions with no mirror.* $(a_m,b_m)=c_m(R,z)(-\sin\beta_m,\cos\beta_m)$ with phases $\beta_m$ not of the form
   $m\phi_0$ also have $\psi_2=0$. Example: $\Phi_1=c_1\sin\phi+c_2\cos2\phi$. For small $\eta$ a reversing mirror of
   $\phi+\eta\Phi_1$ must contain the $z$-axis, and $\sin\phi$, $\cos2\phi$ have no common plane of oddness.
   Brackets of different $m$ can also cancel each other.
4. So the second-order analysis does not rule out finite return without a mirror near $c\nabla\phi$. At order
   $k\ge3$ the condition is linear in the nonaxisymmetric part of $\Phi_{k-1}$, through the polarized form of
   $\psi_2$, and its solvability is open (`result.md`).

**Flat analogue and its symplectic form.** For $\Phi=z+\eta\Phi_1+\dots$, periodic in $z$, with
$\langle\Phi_1\rangle=0$, $W=\partial_z^{-1}\Phi_1$ and $\{a,b\}=a_xb_y-a_yb_x$, the same computation gives
$P=\mathrm{id}+L\eta^2[(\partial_y\psi_2,-\partial_x\psi_2)+\nabla\langle\Phi_2\rangle]+O(\eta^3)$ with
$\psi_2=\tfrac12\langle\{W_z,W\}\rangle$, and closure to second order iff $\Delta\psi_2=0$. Put $V=\nabla W$ (all
three components). Using $\Delta_2\{a,b\}=\{\Delta_2a,b\}+\{a,\Delta_2b\}+2\sum_{i=x,y}\{a_i,b_i\}$, $\Delta_2W=-W_{zz}$
and integration by parts in $z$,
$$\Delta\psi_2=\sum_{i=1}^3\langle\{\partial_zV_i,V_i\}\rangle,\qquad
\Delta\psi_2\,dx\wedge dy=d\,\Big\langle\sum_i\partial_zV_i\,dV_i\Big\rangle .$$
So closure to second order holds iff the two-parameter family of loops $x_\perp\mapsto V(x_\perp,\cdot)$ is
isotropic for the loop-space symplectic form $\Omega(\delta_1c,\delta_2c)=\oint\partial_z\delta_1c\cdot\delta_2c\,dz$.
In Fourier modes $\nabla\Phi_1=\sum_n\beta_ne^{inkz}$, $\beta_n:\mathbb R^2\to\mathbb C^3$, this reads
$\sum_{n>0}\beta_n^*\omega/n=0$ with $\omega$ the Kähler form of $\mathbb C^3$. The mirror class is the case where
every $\beta_n$ is a real vector times a phase $e^{in\vartheta_0}$.

## 6. Infinite return: what the first normal jet fixes, and why no finite-order local obstruction exists

Let $S$ be an analytic invariant torus of a vacuum field with all lines closed after $q$ turns, section $\Gamma$, and
$Q=P^q$. Take any parameter $\alpha'$ on $\Gamma$, carry it along the lines, and let $u$ be the coordinate on
$\Sigma_0$ near $\Gamma$ with $u=0$ on $\Gamma$ and $\mu=du\wedge d\alpha'$. Lemma 1 holds without periodicity:
$X(u,\alpha',t)$ solves $X_t=X_u\times X_{\alpha'}$ and $X(u,\alpha',t+2\pi q)=X(Q(u,\alpha'),t)$. On $S$ put
$E=|X_{\alpha'}|^2$, $\nu$ the unit normal, and $\tau_g=\mathrm{II}(X_{\alpha'},X_t)\sqrt{F/E}$ the geodesic torsion of
the lines.

**Lemma 6.** (i) $Q(u,\alpha')=(u+O(u^2),\ \alpha'+u\,\sigma(\alpha')+O(u^2))$ with
$$\sigma(\alpha')=\oint\frac{2\tau_g}{EF}\,dt=\oint\frac{2\tau_g|\mathbf B|}{|\nabla u|^2}\,dl .$$
(ii) If $\sigma$ has no zero, $Q$ has a formal first integral $\hat\psi=u\sqrt{|\sigma(\alpha')|}\,(1+O(u))$, a formal
power series in $u$ with analytic coefficients, and every smooth $Q$-invariant function is formally a function of
$\hat\psi$. (iii) If $S$ is a leaf of a smooth filling with infinite return and $\sigma\ne0$, the Boozer field-line
label on $S$ is $d\alpha=c\,|\sigma(\alpha')|^{-1/2}d\alpha'$.

*Proof.* (i) On $S$, $X_t\perp X_{\alpha'}$ and $X_t=X_u\times X_{\alpha'}$ give $X_u=\rho\nu+\lambda X_{\alpha'}$ with
$\rho=(EF)^{-1/2}=1/|\nabla u|$. Differentiating $X_{\alpha'}\cdot X_t=0$ in $u$ at $u=0$ and using
$\nu_{\alpha'}\cdot X_t=\nu_t\cdot X_{\alpha'}=-\mathrm{II}(X_{\alpha'},X_t)$, $X_{\alpha'\alpha'}\cdot X_t=-E_t/2$:
$$-2\rho\,\mathrm{II}(X_{\alpha'},X_t)+\lambda_tE=0 .$$
After $q$ turns $X_u\mapsto X_u+(\partial_uQ^{\alpha'})X_{\alpha'}$, so $\sigma=\lambda(t+2\pi q)-\lambda(t)$.
(ii) $Q^*-1$ raises the order in $u$ by one, so $\log Q^*$ is a formal Hamiltonian vector field with Hamiltonian
$K=\tfrac12u^2\sigma+O(u^3)$ and $K\circ Q=K$; take $\hat\psi=\sqrt{2|K|}$. If $\psi\circ Q=\psi$ then
$X_K\psi=0$ formally, because $(e^{X_K}-1)/X_K$ is formally invertible. (iii) A smooth label is formally $g(\hat\psi)$
with $g'\ne0$, so $d\psi|_\Gamma\propto\sqrt{|\sigma|}\,du$, and the Boozer label on $\Gamma$ is the density
$\mu/d\psi\propto d\alpha'/\sqrt{|\sigma|}$. $\square$

**Consequences.**
1. On a rational leaf the Boozer label is free when $Q=\mathrm{id}$ nearby (finite return, selection [3bb84886]) and is
   fixed by the shear integral $\sigma$ when there is shear. The transverse condition at a sheared rational leaf is
   then one equation on the surface data: $F=f(M\alpha+(M\iota-N)t)$ with $d\alpha\propto|\sigma|^{-1/2}d\alpha'$.
2. Beyond that equation there is no local obstruction of finite order at a sheared rational vacuum leaf. Given
   analytic surface data, the field near $S$ is the Cauchy–Kovalevskaya solution, and by (ii) it has an invariant
   foliation near $S$ to every order in the distance. The same holds at a Diophantine leaf by the Birkhoff normal
   form. Failure of an actual filling near $S$ is beyond all orders. This is why the vacuum form of [07660800] is
   empty, and it holds at every order.
3. Finite return is the opposite case: $Q=\mathrm{id}$ is one condition on the surface data at every order in $u$.

## 7. Where the maximum of the strength sits (any return)

Let $S$ be a nonresonant angular QS torus of a field that is vacuum on the solid torus $V_S$ (no filling is needed),
$\nu$ the outward normal, and $C_{\max}=\{F=\max f\}\subset S$. $C_{\max}$ is a finite union of closed curves, each of
the class $(M,N)/\gcd$ of the level curves of $M\vartheta_B-N\varphi_B$.

**Lemma 7.** At every point of $C_{\max}$ the surface is strictly concave along the field:
$\langle d\nu(\mathbf B),\mathbf B\rangle<0$. So $C_{\max}$ contains no locally convex point of $S$, and every closed
curve of locally convex points of $S$ has homology class proportional to $(M,N)$ or zero.

*Proof.* By (N2), $\partial_\nu F>0$ on $C_{\max}$. In vacuum $\nabla F=2(\mathbf B\cdot\nabla)\mathbf B$, and
differentiating $\mathbf B\cdot\nu=0$ along $\mathbf B$ gives
$\nu\cdot(\mathbf B\cdot\nabla)\mathbf B=-\langle d\nu(\mathbf B),\mathbf B\rangle$. Hence
$\langle d\nu(\mathbf B),\mathbf B\rangle=-\tfrac12\partial_\nu F<0$. A locally convex point has $d\nu\ge0$. A closed
curve disjoint from $C_{\max}$ has zero intersection number with it. $\square$

**Reading.** If a curve of meridian class consists of locally convex points (a bead of a bumpy torus), then $M=0$:
such a torus is not transverse. If a curve of longitude class does (the outboard ring of a tokamak-like torus), then
$N=0$ for that longitude. The lemma restricts the helicity by the shape. It is not an exclusion.

## 8. Flat weak-field model: closure to second order against a single-harmonic transverse profile

This section is about a model, the periodic cylinder of §5 (flat analogue). It is not an asymptotic regime of the
problem in $\mathbb R^3$; the scope is stated at the end.

Notation. $w=x+iy$, $\partial=\partial_w$, $\bar\partial=\partial_{\bar w}$. For a complex function $\varphi$ of
$(x,y)$, $J[\varphi]=|\partial\varphi|^2-|\bar\partial\varphi|^2$ is the Jacobian of $\varphi$ as a map of the plane.
For $\Phi_1=\sum_{n\ne0}\varphi_n(x,y)e^{ink_1z}$, $\varphi_{-n}=\bar\varphi_n$, $(\Delta-n^2k_1^2)\varphi_n=0$, the
stream function of §5 is
$$\psi_2=\tfrac12\langle\{W_z,W\}\rangle=\sum_{n>0}\frac{2}{nk_1}\,J[\varphi_n].$$
(Insert $W=\sum\varphi_ne^{ink_1z}/(ink_1)$ and $\{\varphi,\bar\varphi\}=-2iJ[\varphi]$.) $\psi_2(a)$ is, up to the
factor $-\eta^{-2}/L$, the signed area enclosed by the projection of the line through $a$ on the transverse plane.

**Proposition 8.** Let $\varphi$ be a complex solution of $(\Delta-k^2)\varphi=0$, $k\ne0$, on a connected open set
of the plane, with $J[\varphi]$ harmonic. Then $J[\varphi]=0$ at every zero of $\varphi$.

*Proof.* Scale $k=2$, so $\partial\bar\partial\varphi=\varphi$. Put $\varphi_n=\partial^n\varphi$ and
$\varphi_{-n}=\bar\partial^n\varphi$ for $n\ge0$. Then $\partial\varphi_n=\varphi_{n+1}$ and
$\bar\partial\varphi_n=\varphi_{n-1}$ for all $n\in\mathbb Z$. Put
$$Q_{m,n}=\varphi_m\bar\varphi_n-\varphi_{-n}\bar\varphi_{-m},\qquad D_n=Q_{n,n}=|\varphi_n|^2-|\varphi_{-n}|^2 ,
\qquad J=D_1 .$$
$Q$ is Hermitian, $Q_{m,-m}=0$, and $Q_{m,n}=h(V_m,V_n)$ is the Gram matrix of the vectors
$V_n=(\varphi_n,\bar\varphi_{-n})\in\mathbb C^2$ for the Hermitian form $h(V,V')=V_1\bar V_1'-V_2\bar V_2'$. So every
$3\times3$ minor of $Q$ vanishes, at every point. The derivatives are
$$\partial Q_{m,n}=Q_{m+1,n}+Q_{m,n-1},\qquad \partial\bar\partial D_n=D_{n+1}+2D_n+D_{n-1}.$$

*Step 1.* $D_0=0$. $\partial\bar\partial D_1=0$ gives $D_2=-2D_1$. Then $\partial\bar\partial D_2=0$ gives
$D_3=-2D_2-D_1=3D_1$, and by induction
$$D_n=(-1)^{n+1}\,n\,J\qquad(n\ge1)$$
as functions. All $D_n$ are harmonic.

*Step 2.* Fix a zero of $\varphi$ and evaluate there. Put $c=J$, $\kappa=\partial J$, $\rho=\partial^2J$ at that
point. $\varphi_0=0$ gives $Q_{1,0}=Q_{2,0}=0$, and $Q_{1,-1}=0$ always. Differentiating Step 1 once:
$Q_{n+1,n}+Q_{n,n-1}=(-1)^{n+1}n\kappa$, so
$$Q_{2,1}=\kappa,\qquad Q_{3,2}=-3\kappa,\qquad Q_{4,3}=6\kappa .$$
Differentiating twice: $Q_{n+2,n}+2Q_{n+1,n-1}+Q_{n,n-2}=(-1)^{n+1}n\rho$, so
$$Q_{3,1}=\rho,\qquad Q_{4,2}=-4\rho .$$

*Step 3.* The Gram matrices of $(V_1,V_2,V_3)$ and of $(V_2,V_3,V_4)$ are
$$\begin{pmatrix}c&\bar\kappa&\bar\rho\\ \kappa&-2c&-3\bar\kappa\\ \rho&-3\kappa&3c\end{pmatrix},\qquad
\begin{pmatrix}-2c&-3\bar\kappa&-4\bar\rho\\ -3\kappa&3c&6\bar\kappa\\ -4\rho&6\kappa&-4c\end{pmatrix}.$$
Their determinants are
$$2c|\rho|^2-6\operatorname{Re}(\bar\kappa^2\rho)-12c|\kappa|^2-6c^3,\qquad
-24\big[2c|\rho|^2-6\operatorname{Re}(\bar\kappa^2\rho)\big]+108c|\kappa|^2+24c^3 .$$
Both vanish. Eliminating the bracket: $120c^3+180c|\kappa|^2=0$, that is $c\,(2c^2+3|\kappa|^2)=0$. So $c=0$.
$\square$

**Proposition 9 (model exclusion).** Let $D$ be a simply connected plane domain, $\Phi_1$ harmonic and $L$-periodic in
$z$ on $D\times\mathbb R$ with $\langle\Phi_1\rangle=0$, $k_1=2\pi/L$. Let $\Gamma\subset D$ be a smooth closed curve
bounding $\Omega\subset D$, $\alpha:\Gamma\to\mathbb R/2\pi$ a diffeomorphism, $M,N'$ nonzero integers, and suppose the
first-order strength is transverse quasisymmetric on $\Gamma\times\mathbb R$ with a single-harmonic profile:
$$2\,\partial_z\Phi_1(a,z)=A\cos\big(M\alpha(a)-N'k_1z-\chi_0\big)\quad(a\in\Gamma),\qquad A\ne0 .$$
Then $\Delta\psi_2\not\equiv0$ on $\Omega$. So for no $\Phi_2$ is the return map of $\nabla(z+\eta\Phi_1+\eta^2\Phi_2)$
equal to $\mathrm{id}+O(\eta^3)$ on $D$.

*Proof.* On $\Gamma$ the Fourier coefficients in $z$ give $\varphi_n=0$ for $n\ne\pm N'$ and
$\varphi:=\varphi_{N'}=Ce^{i\beta}$, $C\ne0$ constant, $\beta=\mp M\alpha+\text{const}$. The Dirichlet problem for
$\Delta-n^2k_1^2$ on $\Omega$ is uniquely solvable, so $\varphi_n\equiv0$ on $\Omega$, and on $D$ by analyticity, for
$n\ne\pm N'$. Hence $\psi_2=(2/k)J[\varphi]$ with $k=N'k_1$.

(a) $\varphi|_\Gamma$ has winding number $\mp M\ne0$ about $0$, so $\varphi$ has a zero in $\Omega$.

(b) $|\varphi|^2$ is not constant and $\Delta|\varphi|^2=2|\nabla\varphi|^2+2k^2|\varphi|^2\ge0$, so
$|\varphi|<|C|$ in $\Omega$ and $\partial_\nu|\varphi|^2>0$ on $\Gamma$ (Hopf). With the unit tangent $\tau$ and
outward normal $\nu$, $\partial_\tau\varphi=i\beta_\tau\varphi$ on $\Gamma$, so
$J[\varphi]=\pm\operatorname{Im}(\overline{\partial_\nu\varphi}\,\partial_\tau\varphi)
=\pm\tfrac12\beta_\tau\,\partial_\nu|\varphi|^2$, which has one strict sign on $\Gamma$ because $\beta_\tau$ has no
zero.

If $\Delta\psi_2\equiv0$ on $\Omega$, then on $D$ by analyticity; $J[\varphi]$ is harmonic with one strict sign on
$\Gamma$, hence has no zero in $\bar\Omega$. By Proposition 8 it vanishes at the zero of $\varphi$ found in (a).
Contradiction. The last sentence of the statement is the flat form of Proposition 5. $\square$

**Remarks.**
1. *What the two sides say.* Closure to second order with zero transform makes the signed area of the helical
   excursion vanish on the line where the helical harmonic of the strength vanishes. A transverse torus around that
   line needs all its lines to wind with one handedness, and harmonicity carries this to the centre.
2. *Solutions of the closure equation that are not totally real exist.* Example:
   $\varphi=Ae^{kx}+iy\,e^{-kx}$, $J=k\operatorname{Re}A$. Its zeros need $\operatorname{Re}A=0$, in agreement with
   Proposition 8. For $\varphi=\int e^{k\,n(\theta)\cdot x}\,dm(\theta)$ with $m$ a complex distribution on the circle
   of directions, $\Delta J=0$ holds iff $\Lambda=\operatorname{Im}\,m(\theta_1)\bar m(\theta_2)$ is annihilated by
   $\sin(\theta_1-\theta_2)(1+\cos(\theta_1-\theta_2))\,h(n(\theta_1)+n(\theta_2))$ for every polynomial $h$. The
   functions $h(n(\theta_1)+n(\theta_2))$ exhaust the symmetric test functions away from antipodal pairs, so
   $\Lambda$ is supported on antipodal pairs. That leaves the totally real class $\varphi=c\rho$, $\rho$ real, which
   is the mirror class with $J\equiv0$, and $\varphi=Cu_1+C'u_2$ with $u_1=P_1e^{k\,n\cdot x}$,
   $u_2=P_2e^{-k\,n\cdot x}$ real, $\deg P_1+\deg P_2\le2$ (the top-degree part of $J$ is a multiple of
   $\partial_s s^{\deg P_1+\deg P_2}$ in the coordinate $s$ across $n$). This classification is a sketch and is
   for densities that are distributions; a general local solution has a density that is only a formal Fourier
   series. Proposition 8 needs no such assumption.
3. *A sharper form of Step 3, used as a numerical test.* If only the equations of order $\le3$ are imposed
   ($D_2=-2c$, $D_3=3c$ and the off-diagonal relations), the vanishing of the two minors gives
   $Q_{4,4}=-24c$, against $-4c$ from Step 1. `flat2.py` checks this ratio $6$.
   `gram_check.py` (sympy, exact) verifies Steps 2 and 3 from the Taylor coefficients of $\Delta J$ of order
   $\le4$ at the zero: the six equations are $Q_{2,2}+2Q_{1,1}$, $Q_{3,2}+3Q_{2,1}$, $Q_{3,3}+4Q_{2,2}+5Q_{1,1}$,
   $Q_{4,2}+4Q_{3,1}$, $Q_{4,3}+5Q_{3,2}+9Q_{2,1}$, $Q_{4,4}+6Q_{3,3}+14Q_{2,2}+14Q_{1,1}$, and
   $\det_2+24\det_1=-60c(2c^2+3|\kappa|^2)$. So the proposition needs only $\Delta J=O(|x|^5)$ at the zero.
4. *Several harmonics.* The condition is $\sum_nJ[\varphi_{nN'}]/n$ harmonic. Step 1 then mixes the harmonics with
   the weights $n^{2j+1}$ and the Gram matrix has rank up to twice the number of harmonics. The argument does not
   extend as it stands. Each $J[\varphi_{nN'}]/n$ still has the same strict sign on $\Gamma$, so the sum is positive
   in $\bar\Omega$. Open.

   The pointwise statement of Proposition 8 is false for two harmonics. Take $\varphi_{N'}=\sinh kx$ (real, so
   $J=0$) and $\varphi_{2N'}=Ae^{2kx}+iy\,e^{-2kx}$ ($J=2k\operatorname{Re}A$). Then
   $J[\varphi_{N'}]+\tfrac12J[\varphi_{2N'}]=k\operatorname{Re}A$ is a nonzero constant, also on the zero line $x=0$
   of $\varphi_{N'}$ (`twoharm_exact.py`, sympy, exact). So an exclusion for several harmonics cannot be local at a
   zero; it has to use the boundary
   conditions on $\Gamma$ for all harmonics together. Count: $\Gamma$ and $\beta$ are two real functions of one
   variable and fix every $\varphi_{nN'}$ through its Dirichlet problem; harmonicity of the sum is one real
   equation in two variables. So solutions are not expected, but this is a count, not a proof.
   `twoharm.py` is a numerical exploration of this case (see result.md).
5. *Parity in $\eta$ for one harmonic.* $\eta\to-\eta$ is the shift $z\to z+L/2$, and the returns from the
   sections $z=0$ and $z=L/2$ are conjugate by a map $\mathrm{id}+O(\eta)$. So the leading order of
   $P-\mathrm{id}$ is even. The example of remark 2 has $P=\mathrm{id}+O(\eta^4)$ (`flat_check.py`, numerical).
6. *Scope.* The model has a fixed number of field periods and return $\mathrm{id}+O(\eta^2)$ per period, so finite
   return means identity return. In $\mathbb R^3$ the base field is $c\nabla\phi$, whose strength $1/R^2$ is not
   constant on any closed section, so a torus of fixed size is not quasisymmetric at order zero, and the model is
   not a limit of the brief's problem at fixed period number. In the many-period limit ($\eta^{-2}$ periods,
   aspect ratio $\eta^{-2}$) the return over a full turn is the time-one flow of the Hamiltonian
   $\tilde\psi=\psi_2+\text{harmonic}$, and finite return asks that $\tilde\psi$ be isochronous, which is one
   condition on a function of one variable (the area enclosed by a level is linear in the level), not
   $\Delta\psi_2=0$. Proposition 9 says nothing there.

## 9. Many-period limit: the leading-order problem (formulation; linearized numerically at the helical solution)

This section states a reduced problem. The conditions are derived, two of the formulas are checked numerically, and
the linearization at the helical solution is computed numerically. Nothing else is proved.

*Correction (23:15).* The version of this section synced at 22:48 had conditions 1–3 only and concluded that
nonsymmetric solutions near the helical one are expected. Condition 4 was missing. With it the count and the
conclusion change; see below.

Regime: $\eta^{-2}$ field periods, aspect ratio of order $\eta^{-2}$, field $\nabla(z+\eta\Phi_1+\dots)$ in one period,
$\Phi_1$ periodic with the period (so the field has the discrete symmetry of the periods), $\langle\Phi_1\rangle=0$,
major radius $R_0=\tilde R/\eta^2$, $z=R_0\times$ toroidal angle, $x=R-R_0$. The return over one period is
$\mathrm{id}+L\eta^2X_2+O(\eta^3)$ with $X_2=(\partial_y\tilde\psi,-\partial_x\tilde\psi)$, $\tilde\psi=\psi_2+h$, $h$
harmonic (the conjugate of $\langle\Phi_2\rangle$). The curvature enters the return at order $\eta^3$ and the strength
at order $\eta^2$. Over a full turn the lines follow the flow of $\tilde\psi$ for a time of order one. So to leading
order the field is integrable for every $\Phi_1$: the label is $\tilde\psi$.

A transverse torus with a single-harmonic first-order profile is, to leading order, a domain $\Omega$ with boundary
$\Gamma$ and

1. $(\Delta-k^2)\varphi=0$ in $\Omega$, $\varphi=Ce^{i\beta}$ on $\Gamma$, $\beta$ of degree $\mp M$ (first-order
   strength, as in Proposition 9);
2. $\tilde\psi=(2/k)J[\varphi]+h$ constant on $\Gamma$ ($\Gamma$ is invariant);
3. infinite return: $\beta_\tau\,\partial_\nu\tilde\psi$ constant on $\Gamma$. The period map is a rigid rotation in the
   phase of the strength, so the Boozer line label is the angle in which the motion along $\Gamma$ is uniform,
   $d\alpha\propto ds/|\nabla\tilde\psi|$, and $\beta=\mp M\alpha$;

   finite return: $\tilde\psi$ isochronous in $\Omega$ (the area enclosed by a level is linear in the level), with
   the frequency fixed by the transform $j/q$, and $\alpha-\theta$ of period $2\pi/q$ in the angle variable $\theta$;
4. (both cases; second-order strength) $|\nabla\varphi|^2+x/\tilde R$ constant on $\Gamma$.

*Derivation of 4.* On the torus $F=f(M\alpha+\omega t)$ along every line. Over one period of a line the phase
advances by $\mp2\pi N'+O(\eta^2)$ and $f-\langle f\rangle=O(\eta)$, so the average $\bar A$ of $F$ in potential time
over one period is $\langle f\rangle+O(\eta^3)$, the same for all lines of the torus. Compute $\bar A$ for the line
through $a$. The metric is $dx^2+dy^2+dz^2/g$ with $g=(R_0/R)^2=1-2\eta^2x/\tilde R$, so
$F=|\nabla_a\Phi|^2+g\Phi_z^2=1+2\eta\Phi_{1z}+\eta^2(|\nabla\Phi_1|^2+2\Phi_{2z}-2x/\tilde R)$ and
$d\Phi/dz=F/(g\Phi_z)=1+\eta\Phi_{1z}+\eta^2(|\nabla_a\Phi_1|^2+\Phi_{2z})$ along a line. The line is
$a+\eta\,\nabla_aW+O(\eta^2)$ with $W_z=\Phi_1$, which gives
$\langle\Phi_{1z}\rangle_{\rm line}=\eta\langle\nabla_aW\cdot\nabla_aW_{zz}\rangle=-\eta\langle|\nabla_a\Phi_1|^2\rangle$.
Collecting terms,
$$\bar A=1+\eta^2\Big(3\langle\Phi_{1z}^2\rangle-\langle|\nabla_a\Phi_1|^2\rangle-\frac{2x}{\tilde R}\Big)+O(\eta^3).$$
On $\Gamma$, $\langle\Phi_{1z}^2\rangle=A^2/8$ is constant, and $\langle|\nabla_a\Phi_1|^2\rangle=2|\nabla\varphi|^2$ for
one harmonic. This is the leading order of (A) of the brief (the functionals $A_g$ are constant on $\Gamma$), and it
holds for any return. `avg_check.py` checks the formula for $\bar A$ numerically (relative error
$7.6\times10^{-2}$ to $2\times10^{-4}$, halving with $\eta$, with and without the curvature term).

In the flat model ($\tilde R=\infty$) conditions 1 and 4 say that $|\varphi|$ and $|\nabla\varphi|$ are both constant
on $\Gamma$: boundary conditions of Serrin type for a complex solution of the Helmholtz equation.

**Count.** $\Gamma$ and $\beta$ are two real functions on a circle. They fix $\varphi$ (Dirichlet problem) and then
$h$ (condition 2). Conditions 3 and 4 are two real functions on the circle. So the infinite-return problem is
determined, not underdetermined. At $\tilde R=\infty$ the helical solution $\varphi=I_M(kr)e^{iM\theta}$ on a circle
solves 1–4, with parameters $kr_0$ and $C$, and its translates and rotations.

**Linearization at the helical solution (numerical, float64; `manyper.py`, `manyper.txt`).** Unknowns: Fourier
coefficients of $\varphi$, $h$, $\Gamma$, $\beta$ and three constants; conditions 1–4 by collocation; Jacobian by
central differences. The ingredients pass a finite-difference test ($10^{-10}$). The Fourier modes $p$ of the
perturbation decouple; each mode $p\ge1$ is a system of 10 real equations for 10 real unknowns.
- $p=1$: the kernel has dimension 2 and is the translations (the translation vector is annihilated to $10^{-6}$ or better in the three cases printed).
- $p=2,3,4$: no kernel. Smallest singular value over largest: $10^{-4}$ to $3\times10^{-2}$ for $kr_0\ge1$
  ($M=1,2,3$), decreasing like a power of $kr_0$ below that ($2\times10^{-7}$ at $kr_0=0.2$, $M=1$). The
  finite-difference noise is about $10^{-11}$ on this scale, so the rank is not resolved below $kr_0=0.1$ ($M=1$),
  $0.2$ ($M=2$), $0.35$ ($M=3$); those rows of the scan are not used. Modes $p\ge5$ were not looked at
  separately; the full Jacobian with $P=6$ and $P=8$ has kernel dimension 2.
  So, to this accuracy, the helical solution is isolated in the flat problem up to its parameters and symmetries.
- Curvature. The term $x/\tilde R$ forces mode 1 of condition 4. It is not in the range of the mode-1 block: the
  part outside the range, relative to the forcing, is $0.0042,\ 0.097,\ 0.29,\ 0.48,\ 0.48$ at
  $kr_0=0.1,\ 0.5,\ 1,\ 2,\ 6$ for $M=1$, $0.0039$ to $0.48$ for $M=2$ ($kr_0=0.2$ to $6$) and $0.0058$ to $0.45$ for
  $M=3$ ($kr_0=0.35$ to $6$). It grows monotonically up to $kr_0=3$ and shows no zero on the grid of 12 radii. It
  does not depend on the truncation ($P=4,6,9$ give $0.2935$ at $M=1$, $kr_0=1$), on the number of collocation
  points ($15,28,56$) or on the finite-difference step ($10^{-4}$ to $10^{-7}$): six equal digits in three cases
  (`manyper_rob.py`, `manyper_rob.txt`). At small radius it scales like $(kr_0)^2$.
- The cokernel (`manyper_cok.py`, `manyper_cok.txt`). The left null vector of the mode-1 block of the same parity
  as the forcing is real. Written as coefficients $(c_-,c_+)$ on $e^{i(M\mp1)\theta}$ for condition 1 and
  $c_2,c_3,c_4$ on $\cos\theta$ for conditions 2, 3, 4, it has $c_4\ne0$ in all 12 cases ($M=1,2,3$,
  $kr_0=0.5,1,2,4$), which is the obstruction, and $c_3=-(r_0^2/M)\,c_2$ to six digits. The last relation is the
  elimination of the dipole of $h$: with $\beta_\tau=M/r_0$ it reads $c_2(\tilde\psi-r_0\partial_\nu\tilde\psi)$,
  which vanishes on $h=x$. For $M=1$, $kr_0=1$: $(c_-,c_+,c_2,c_3,c_4)=(-0.3772,-2.1177,0.8228,-0.8228,1)$. A
  closed form was not derived.
- Nonlinear least squares from the helical solution: at $\tilde R^{-1}=0$ and a random start nearby it converges
  ($\le10^{-13}$); at $\tilde R^{-1}=0.02$ or $0.05$ it does not (residual $3\times10^{-4}$ to $6\times10^{-3}$) in the
  three cases run.

*Consequence (heuristic step marked).* The conditions at $\tilde R=\infty$ commute with translations, and the kernel
is exactly the translations. A family of solutions that tends to a helical solution as $\tilde R^{-1}\to0$ then
needs the forcing to be orthogonal to the cokernel (Lyapunov–Schmidt; the reduced equation is
$\tilde R^{-1}\langle c,f\rangle+O(\tilde R^{-2})=0$; I did not write this step out with function spaces). It is not
orthogonal. So in this regime the straight helical torus does not continue to a toroidal one with the same
single-harmonic first-order profile: bending it by a curvature of order $\eta^2$ breaks the second-order period
average, and the shape freedom cannot restore it because the modes that could are tied up by translation
invariance. The $(kr_0)^2$ scaling is consistent with the solvability of the near-axis theory at first order in
the radius; I did not make that comparison quantitative.

*Scope.* Numerical and linearized. Assumed: the discrete symmetry of the periods, one harmonic in the first-order
profile, curvature of order $\eta^2$, infinite return, and closeness to the helical family. Not covered: solutions
of the flat problem far from the helical one (none are known to me), several harmonics, fields without the period
symmetry (slow modulation around the torus adds unknowns and equations), and stronger curvature per period, which
is where the known quasi-helical configurations are. In the finite-return case the helical solution itself fails
(its frequency is not constant), and solutions, if any, are not close to it.

Two remarks on higher orders.
- The return over one period is an analytic symplectic map close to the identity. Such a map is the time-one flow
  of an autonomous Hamiltonian up to a remainder that is exponentially small in the distance to the identity
  (Neishtadt 1984; Benettin and Giorgilli, J. Stat. Phys. 74 (1994) 1117, doi 10.1007/BF02188219; checked
  against the abstract only). So in this regime the
  nested tori exist to all orders in $\eta$ for every analytic field, and exact integrability is again a
  beyond-all-orders condition, as at a single leaf (Lemma 6).
- Proposition 9 is the opposite regime: a fixed number of periods, where finite return forces
  $\Delta\psi_2=0$.
