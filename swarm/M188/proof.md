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
$m_-$ is constant on $\Gamma$. $A_g$ is real analytic and $P$-invariant on $\Sigma_0$. Moreover $m_+<\max f$ inside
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

The flat analogue, $\Phi=z+\eta\Phi_1$ periodic in $z$, has $\psi_2=\tfrac12\langle\{\Phi_1,\partial_z^{-1}\Phi_1\}\rangle$
and the condition $\Delta\psi_2=0$.
