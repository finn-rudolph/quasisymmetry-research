# New objects behind the rigidity of quasisymmetric equilibria — result

Lane M275, 2026-12-19. Everything called "proved" below has a complete argument in this file or an exact computer
check in `code/` (commands and outputs in §13). **Nothing here proves the theorem of the brief** (conclusions 1 and 2). The parts of its conclusions that are proved are: conclusion 3 (Proposition O9.11, in general); conclusion 6 on bands with dense irrational tori (O9.11); and the topological part of conclusion 4 in the form "$M=\pm1$, and $N$ is the self-linking number of the axis", for every filling whose axis has no point of zero curvature (Proposition O9.13); such points are excluded when the flux tubes have bounded aspect ratio near the axis (Proposition O9.14, added last; a $C^0$ condition) or the label has a non-degenerate extension to the axis (Proposition O9.10). For every filling, with no extra assumption: $|B|$ is constant on the axis and $M\ne0$ (Proposition O9.14). §0 says what each
object gives and what it does not; §12 lists what is open and what I would try next.

## 0. Candidate objects and verdicts

| # | Object | Verdict |
|---|--------|---------|
| O1 | **Equilibrium data** $(B,\beta,\Omega)$ with $\beta=B^\flat$, its **flat completions**, and the **deformation module** $\mathcal Q(B)=\{Y:\operatorname{div}Y=0,\ (\nabla Y+\nabla Y^{\mathsf T})B=0\}$ | **Promising, partial.** Force balance and quasisymmetry see only the data; the Euclidean metric enters only through a transverse complex structure. A quasisymmetry field lies in $\mathcal Q(B)$, which always contains the Killing fields. Proved: if $\mathcal Q(B)$ has only Killing 1-jets on a dense set of points, conclusions 1 and 2 follow (Theorem O1.8). Exact computation at sample points: generic fields and Solov'ev equilibria have only Killing 1-jets; the field of test 8 has exactly one more, as it must; fields orthogonal to a Killing field are always flexible (O1.12), which also shows that a remark in test 8 needs the hypothesis $u\cdot B\ne0$. **Gap:** show that a quasisymmetric filling is not flexible along $u$; force balance, the tori and the period normalisation must enter there. Passes tests 1–12. |
| O2 | **Transverse quadratic differential** $h=L_ug$ and **defect field** $E=h\,u=(u\cdot\nabla)u+\tfrac12\nabla\lvert u\rvert^2$ | **Partial: reformulation with new exact identities.** $u$ Killing $\iff E=0\iff$ $u$ is a steady Euler flow with pressure $\tfrac12\lvert u\rvert^2$. Identities: $(B\cdot\nabla)u=\tfrac12(\operatorname{curl}u)\times B$; $\operatorname{curl}(p'E)=[u,\Delta B]$; $B\cdot(B\cdot\nabla)\Delta u=h_{ij}\partial_kB_i\partial_kB_j$. No mechanism forcing $E=0$ found. |
| O3 | **Label-space form** $\rho D^2X=\{P,X\}\times\partial_\zeta X$, $\det dX=\rho$, and the **pressure-weighted volume functional** | **Reformulation; negative as a proof route.** The equations become a polynomial system (degree at most 3) that is autonomous in the symmetry angle; the embedding is an unconstrained critical point of a "quadratic minus cubic" functional. The identities from its symmetries are the known Noether ones, or cubic without a sign. |
| O4 | **Noether momenta** $B\cdot\xi$ and the **flux moment map** $\Sigma:Q\to\mathfrak e(3)^*$ on the space $Q$ of symmetry orbits (vector area and its rotational analogue) | **Partial.** Six exact balance laws on the orbit space, among them a reduced Newton law: the centroid of the orbits is accelerated by the Poisson bracket of the total pressure with the vector area. They need orbits that close in space. Rotation symmetry forces $\Sigma$ to have rank one; the converse is not proved. |
| O5 | **The surface of orbits in loop space** (Marsden–Weinstein form), **Wirtinger and Hurwitz deficits**, the axis criterion $\kappa\le2\pi/L$ | **Equality-case reformulations; negative as a proof.** Rigidity $\iff$ the orbit surface is a complex curve $\iff$ a Wirtinger inequality is an equality; the axis is a circle $\iff\kappa\le2\pi/L$. The available inequalities all point the wrong way. Closure in space enters exactly here, in agreement with test 11. |
| O6 | **Axis jets**: the 1-jet of $h$ along the axis; the first-order **shape loop** in the hyperbolic plane | **Partial for conclusion 1.** Proved: $h=0$ and $\nabla h=0$ on $\Gamma$ imply that $\Gamma$ is a circle. The shape loop is explicit (O6.3): in the rescaled Frenet frame the linearised symmetry flow is a shear along the binormal, and the loop is $z(l)=\Theta(l)+i\kappa(l)^{-2}$ in the upper half-plane (accumulated shear, squared radius of curvature). It is a first-order object and, by test 10, cannot force anything. |
| O7 | **The Boozer net** on one flux surface: $g_S=\beta^2/b^2+\lvert\nabla s\rvert^2\gamma^2/b^2$ | **Per-surface reformulation.** The Boozer 1-forms are an orthogonal coframe on every flux surface; the only part of the surface metric not controlled by quasisymmetry is the dilatation $\lvert\nabla s\rvert$. By tests 1–3 no per-surface principle can suffice; this one does not claim to. |
| O8 | **Shape-loop field** $m_x(\tau)$ in the hyperbolic plane of transverse shapes, its barycentre, the **symmetrised completion** $\bar g$ and the **dispersion** $\mathcal E$ | **Partial: a canonical new object, no proof.** Every field with a quasisymmetry (closed orbits) has a canonical Riemannian metric $\bar g$ with the same $B$, $B^\flat$, $J$, $p$, volume, for which the symmetry is an isometry; $u$ is a Euclidean Killing field iff $\bar g$ is the Euclidean metric iff $\mathcal E\equiv0$. Gives the only upper bound on $h$ that I found (hyperbolic Wirtinger), along orbits only. By test 9 flatness must enter beyond this. |
| O9 | **The Arnold algebra** $\mathfrak a=\{aB+cJ\}$ of an equilibrium with $\nabla p\ne0$, its **circle fields** and **defect potentials**, the **affine parallel-current condition**; the **Boozer-form field** $u=(CB+D\,\nabla s\times B)/\lvert B\rvert^2$ (§9a) | **Not a new object: known in substance (Burby–Kallinikos–MacKay 2020), found by a literature check after the derivation. Kept because it closes most of gap G0; gives no rigidity.** Proved in the brief's surface-wise setting: on every band with dense irrational tori and one helicity class the hypothesis yields the smooth field $u$ of (H), explicitly (O9.7); where $\nabla p\ne0$ it is $aB+cJ$ with flux-function coefficients (O9.2–O9.5). Metric-independent, hence blind to flatness (test 9). By-product (O9.8, O9.9): the sub-case $u\cdot B=0$ of the open local question of test 8 is a question about equilibria with $J\cdot B=0$; a first perturbative test is obstructed at second order. |
| O9, at the axis | **The symmetry field on the axis**: its fixed points and isotropy, the invariant normal framing, winding and linking of the orbits (O9.10–O9.14; explicit first-order form in O6.3) | **Partial: soft parts of the conclusions, no rigidity.** In general: near the axis every quasisymmetric filling has one helicity class and the field $u$ (the class is constant on every interval of labels without a surface of constant strength, O9.12); conclusion 3 holds, by force balance on a closed axis alone (it uses the Boozer angles only through "$p$ is constant on the flux surfaces"), and conclusion 6 holds on bands with dense irrational tori (O9.11). Without any assumption on the label (O9.13, from the level curves of $\lvert B\rvert$ and plane topology): **if the curvature of the axis has no zero, then $\lvert B\rvert$ is constant on the axis, $M=\pm1$, and the helicity $N$ is the self-linking number of the axis**; if $\lvert B\rvert$ varies along the axis, the class is the meridian class and the curvature vanishes at a maximum and at a minimum of $\lvert B\rvert$ on the axis. **That case does not occur (O9.14, added last, hand proof): for every quasisymmetric filling $\lvert B\rvert$ is constant on the axis and the class is not the meridian class ($M\ne0$); and if the flux tubes have bounded aspect ratio near the axis, the curvature of the axis has no zero, so $M=\pm1$ and $\lvert N\rvert=\lvert\operatorname{SL}(\Gamma)\rvert$.** What remains unexcluded in general is an axis with a point of zero curvature, which needs cross-sections of unbounded aspect ratio. If the label has a non-degenerate smooth extension to the axis (O9.10), an axis with a zero of curvature does not occur: $u$ extends smoothly to the axis; its orbits wind exactly once the long way ($M=\pm1$: no quasi-poloidal filling, no higher helicity); the axis has nowhere-vanishing curvature; the helicity $N$ is the self-linking number of the axis. Proved without expansion (fixed points of the symmetry on the axis, force balance, closure of the axis); the statements are known from first-order near-axis theory. |
| N1–N7 | Linear average of the metric; Fourier-multiplier variations; Bochner pairing with the linearised curvature; reverse isoperimetric inequalities; per-surface arguments; first-order axis data; genericity | **Negative or not completed** (§10). |

New and proved, in short: Lemma O1.4 and Theorem O1.8; the classification of $\mathcal Q$ for the brief's Example and
first-order rigidity around it (O1.5, O1.7); the elementary flexible families and the corrected form of the remark
in test 8 (O1.12); the identities O2.2; the balance law O4.3; the Wirtinger criterion
O5.2; the axis-jet criterion O6.1; orthogonality and curvature of the Boozer net (O7.1, O7.2); the symmetrised
completion and the hyperbolic Wirtinger inequality (O8.1, O8.3). Proved here but **known in substance** (see the
attribution at the start of §9a): the description of the symmetries of the data inside the Arnold algebra and the
passage from the surface-wise hypothesis to (H) when irrational tori are dense (O9.2–O9.5, O9.7); the formula $L_{u_\ell}\beta=d\Theta_\ell$ for all circle
fields, the uniqueness/flexibility dichotomy O9.3 and its consequence O9.8 (the equilibria that are locally
quasisymmetric with $u\cdot B=0$ are exactly those with $J\cdot B=0$, which turns a sub-case of the open local question of
test 8 into a question without quasisymmetry) I did not find in the summary of the literature that I read.
Proposition O9.10 (extension of $u$ to the axis under a non-degeneracy assumption on the label; $M=\pm1$; the axis
has no point of zero curvature; the helicity $N$ is the self-linking number of the axis) is the exact,
expansion-free form of facts known from the first-order near-axis theory. Proposition O9.11 proves conclusion 3
of the theorem from force balance on the closed axis alone, and conclusion 6 on bands with dense irrational tori.
Proposition O9.12 shows that the helicity class is constant on every interval of labels without a surface of
constant strength, in particular near the axis, so that the field $u$ exists there for every quasisymmetric filling.
Proposition O9.13 shows, with no assumption on the label and without the field $u$: if the curvature of the axis
has no zero, then $|B|$ is constant on the axis, $M=\pm1$ and $|N|=|\operatorname{SL}(\Gamma)|$; and if $|B|$ varies along the axis, the class is
the meridian class and the curvature vanishes at a maximum and at a minimum of $|B|$ on the axis.
Proposition O9.14 (added last) shows that the second case does not occur: for every quasisymmetric filling $|B|$ is
constant on the axis and the helicity class near the axis is not the meridian class; and if the flux tubes have
bounded aspect ratio near the axis (assumption (A′), weaker than (A)), the curvature of the axis has no zero.

The main message. The equations of the problem split into two layers. Force balance and quasisymmetry are statements
about the triple $(B,\beta,\Omega)$ alone (O1.1). The flat metric is an additional structure on that triple, namely a
complex structure on the planes $\ker\beta$ subject to flatness. The theorem says: *a symmetry of the triple is a
symmetry of its flat completion*. The exact computations of §2 show that for generic fields the flat completion is
infinitesimally unique (so every symmetry of the triple is an isometry for a trivial reason: there are none), that it
is unique also for the symmetric equilibria tested, and that it is non-unique by exactly the symmetry direction for
the field of test 8. So the content of the theorem is a non-flexibility statement for a special, non-generic class of
fields, and the place where a geometric proof has to work is identified: gap G1 in §2. Where the pressure gradient
does not vanish, the symmetry of the triple is not an additional unknown: it is a combination $aB+cJ$ of the field
and its current with flux-function coefficients, one of a lattice of circle fields that every toroidal equilibrium
carries, and the surface-wise hypothesis of the theorem singles it out (O9, §9a; in substance a known result).
Near the axis the helicity class is constant and this field exists for every quasisymmetric filling (O9.12). At
the axis one gets, without expansion, the soft parts of the conclusions (the strength is not constant near the
axis; the strength is constant on the axis and the symmetry orbits do not have the meridian class; if the
curvature of the axis has no zero, in particular if the flux tubes have bounded aspect ratio, they
wind once the long way and link the axis as its binormal push-off does) and
an explicit form of the first-order structure: in the rescaled Frenet frame the linearised symmetry flow is a
shear, and the deviation from an isometry on the axis is a closed curve $z(l)=\Theta(l)+i\kappa(l)^{-2}$ in the hyperbolic
plane (O9.10, O9.11, O9.13, O9.14, O6.3). None of this reaches conclusions 1 and 2.

## 1. Setting, standing assumption, basic lemmas

**Notation.** $g$ is the Euclidean metric, $\Omega$ its volume form, $\beta=B^\flat=B\cdot dx$, $b=|B|$,
$J=\operatorname{curl}B$, $P=p+\tfrac12b^2$. For a vector field $Y$: $h_Y=L_Yg=\nabla Y+\nabla Y^{\mathsf T}$, that is
$(h_Y)_{ij}=\partial_iY_j+\partial_jY_i$; $[Y,Z]=(Y\cdot\nabla)Z-(Z\cdot\nabla)Y$. For forms: $i_J\Omega=d\beta$, and force
balance $J\times B=\nabla p$ reads $i_Bd\beta=dp$, because $(i_Bi_J\Omega)(v)=\Omega(J,B,v)=(J\times B)\cdot v$.
"Test $k$" means item $k$ of the brief's list of known results.

**Standing assumption (H).** $U,\Gamma,B,p,s$ is a quasisymmetric filling, $V=U\setminus\Gamma$, and there is a smooth
vector field $u$ on $V$ with

- (H1) $u\cdot\nabla s=0$ ($u$ is tangent to every flux surface);
- (H2) $\operatorname{div}u=0$ and $[u,B]=0$;
- (H3) $(\nabla u+\nabla u^{\mathsf T})B=0$, i.e. $L_u\beta=0$;
- (H4) $u$ has no zero in $V$, and every orbit of $u$ is closed of period $2\pi$: the flow $\Phi_\tau$ of $u$ satisfies
  $\Phi_{2\pi}=\mathrm{id}$.

$V^*\subset V$ is the open set where $u$ and $B$ are linearly independent. (H2)–(H3) is the symmetry-field form used in
tests 7, 8 and 12.

**Gap G0 (from the hypothesis of the theorem to (H)).** The theorem assumes quasisymmetry surface by surface. On one
surface $S_t$ with Boozer angles $X$ and $|B|=b(M\theta-N\phi)$, Proposition O7.1 shows: in the chart $B=|B|^2k$ with a
constant vector $k$; the field $u_t=X_*(N\partial_\theta+M\partial_\phi)$ is tangent to $S_t$, commutes with $B$ along
$S_t$, preserves $|B|$, $\beta|_{S_t}$ and $\gamma|_{S_t}$, and has $2\pi$-periodic orbits. That the $u_t$ fit together to
a smooth field on $V$ with $\operatorname{div}u=0$ and with the normal component of (H3) is **not proved here**; it needs
the helicity to be constant in $t$, the angles to depend smoothly on $t$, and a treatment of surfaces of constant
strength. **Largely closed in §9a:** Proposition O9.7 proves (H1)–(H4) on every band of flux surfaces (in particular
on all of $V$) on which the tori with a dense field line are dense and the helicity class is constant, with the
explicit field $u=(C(s)B+D(s)\nabla s\times B)/|B|^2$; without the density it proves everything except the normal component
of (H3). What remains is gap G10 (bands of closed field lines, a varying helicity class, regularity at the axis; for the
second, Proposition O9.12 shows that the class is constant wherever no surface has constant strength, in
particular near the axis; for the last, Proposition O9.10 gives the smooth extension of $u$ to $\Gamma$ when the label has a non-degenerate smooth
extension, and then $u\ne0$ on $\Gamma$, the orbits wind once around the long way, and they link the axis as often as
its binormal push-off does).
O7 and the orbit part of O5 use only the surface-wise data; O1–O4 and O6 use (H). On a surface with
$M\iota=N$ one has $u_t\parallel B$ and the symmetry-field form degenerates (test 1 and the brief's Example).

**Lemma S1 (structure relations).** Assume (H). Then:

1. $u\cdot\nabla b=0$.
2. There is a function $\psi$ of $s$ with $B\times u=\nabla\psi$ on $V$; $d\psi\ne0$ exactly on $V^*$.
3. $[u,J]=0$, $u\cdot\nabla p=0$, and $C:=u\cdot B$ satisfies $\nabla C=u\times J$ and $B\cdot\nabla C=u\cdot\nabla C=0$.
4. On $V^*$: $p$ and $C$ are locally functions of $\psi$, $J$ is tangent to the flux surfaces, and
   $$J=-C'(\psi)\,B-p'(\psi)\,u .$$
5. $|u|^2b^2=C^2+|\nabla\psi|^2$.

*Proof.* (1) $0=(L_u\beta)(B)=u(\beta(B))-\beta([u,B])=u(b^2)$. (2) $d(i_ui_B\Omega)=L_u(i_B\Omega)-i_ud(i_B\Omega)
=i_{[u,B]}\Omega+i_BL_u\Omega-(\operatorname{div}B)\,i_u\Omega=0$. The 1-form $i_ui_B\Omega=(B\times u)\cdot dx$ vanishes on
vectors tangent to $S_t$, so it equals $f\,ds$ for a function $f$; closedness gives $df\wedge ds=0$, and since the
levels of $s$ are connected, $f$ is a function of $s$. Put $\psi=\int f\,ds$. (3) $L_ud\beta=dL_u\beta=0$ and
$L_u\Omega=0$ give $i_{[u,J]}\Omega=0$. Then $L_udp=L_u(i_Bi_J\Omega)=0$, so $u(p)$ is constant on the connected set $V$;
its integral over a closed orbit vanishes, so $u(p)=0$. Next $0=L_u\beta=d(i_u\beta)+i_ud\beta=dC+i_ui_J\Omega$, which is
$\nabla C=u\times J$; and $B(C)=-\Omega(J,u,B)=\Omega(J,B,u)=dp(u)=0$, $u(C)=-\Omega(J,u,u)=0$. (4) $p$ and $C$ are
annihilated by $u$ and $B$, which span the tangent planes of the levels of $\psi$ on $V^*$. Also
$d\psi(J)=\Omega(B,u,J)=\Omega(J,B,u)=dp(u)=0$, so $J=\lambda B+\mu u$. Then $dp=i_Bi_J\Omega=\mu\,i_Bi_u\Omega=-\mu\,d\psi$
and $dC=-i_ui_J\Omega=-\lambda\,i_ui_B\Omega=-\lambda\,d\psi$. (5) is Lagrange's identity. $\square$

**Lemma S2 (a Killing symmetry field gives conclusions 1 and 2).** Assume (H), $h_u=0$ on $V$ and $u\not\equiv0$.
Then there are $o,e,r$ such that $\Gamma$ is the circle of radius $r$ about $o$ in the plane normal to $e$, and the
rotations $T_v$ about $o+\mathbb Re$ satisfy $T_v(U)=U$, $T_v(S_t)=S_t$ and $B(T_vx)=Q_vB(x)$.

*Proof.* On the connected open set $V$, $h_u=0$ gives $\partial_i\partial_ju_k=0$, so $u(x)=a+\omega\times x$. Its flow
is a one-parameter group of rigid motions and maps each compact $S_t$ to itself by (H1). If $\omega=0$ the flow is a
translation, which preserves a compact set only if $a=0$, i.e. $u\equiv0$. So $\omega\ne0$ and
$u=\omega\times(x-o)+c\,\omega$ for some $o$ and $c$; along the flow $(x-o)\cdot\omega$ grows at the rate $c|\omega|^2$,
so compactness gives $c=0$. The flow consists of the rotations about $\ell=o+\mathbb R\omega$; put $e=\omega/|\omega|$.
Let $x\in\Gamma$ and $x_n\to x$ with $x_n\in V$. Then $s(x_n)\to0$, because each $D_t$ contains a neighbourhood of
$\Gamma$. For fixed $t$ and large $n$, $T_vx_n\in S_{s(x_n)}\subset D_t$, and $D_t$ is compact, so
$T_vx\in\bigcap_tD_t=\Gamma$. Hence $T_v\Gamma=\Gamma$ and $T_vU=U$. A simple closed curve is not contained in a line;
the orbit of a point of $\Gamma\setminus\ell$ is a circle contained in $\Gamma$, and a simple closed curve that contains
a circle is that circle. Finally $[u,B]=0$ gives $D\Phi_\tau B=B\circ\Phi_\tau$ on $V$, which is $B(T_vx)=Q_vB(x)$, and
this extends to $\Gamma$ by continuity. $\square$

**Lemma S3 ($h_uu=0$ suffices).** Assume (H). On $V^*$, $h_uu=0$ implies $h_u=0$. If $V^*$ is dense in $V$ and
$h_uu=0$ on $V^*$, then $u$ is a Killing field on $V$.

*Proof.* $h_u$ is symmetric with $h_uB=0$ by (H3) and $h_uu=0$; $u,B$ span the tangent plane of the flux surface, so
$h_u=\lambda\,n\otimes n$ with $n$ the unit normal, and $\operatorname{tr}h_u=2\operatorname{div}u=0$ gives $\lambda=0$.
$\square$

The relations of Lemma S1 and the identities of §3 and §5 are checked symbolically on the field of test 8, where $u$
is not a Killing field, and on two further fields: `code/check_identities.py`, `code/check_identities2.py`.

## 2. O1 — Equilibrium data, flat completions, and the deformation module

### (a) Definitions

**D1.1 (data).** *Equilibrium data* on a 3-manifold $W$ are a triple $(B,\beta,\Omega)$: a vector field, a 1-form with
$\beta(B)>0$, and a volume form with $L_B\Omega=0$. The *current* is the vector field $J$ with $i_J\Omega=d\beta$. The data
are *in force balance* if $i_Bd\beta=dp$ for a function $p$. The *strength* is $\sqrt{\beta(B)}$. A *symmetry of the data*
is a vector field $Y$ with $L_YB=0$, $L_Y\beta=0$, $L_Y\Omega=0$; these form a Lie algebra $\mathfrak q(B,\beta,\Omega)$.

**D1.2 (completions).** A *completion* of the data is a Riemannian metric $g$ on $W$ with $g(B,\cdot)=\beta$ and volume
form $\Omega$. It is a *flat completion* if $g$ is flat. For a field $B$ on an open set of $\mathbb R^3$ the *Euclidean
data* are $(B,B^\flat,\Omega_{\rm eucl})$, and the Euclidean metric is a flat completion of them.

**D1.3 (deformation module).** For $B$ on an open $W\subset\mathbb R^3$ with $B\ne0$,
$$\mathcal Q(B)=\{Y\ \text{smooth vector field on }W:\ \operatorname{div}Y=0,\ (\nabla Y+\nabla Y^{\mathsf T})B=0\}.\tag{Q}$$
This is a linear system of 4 first-order equations for 3 unknown functions. $\mathfrak k$ denotes the 6-dimensional
space of Euclidean Killing fields $a+\omega\times x$.

**D1.4 (pointwise certificate, data-rigid points).** For $x_0\in W$ and $d\ge1$ let $T_d(x_0)$ be the space of $d$-jets
$j^d_{x_0}Y$ of vector fields for which the $(d-1)$-jet at $x_0$ of $(\operatorname{div}Y,\ h_YB)$ vanishes. (This uses
only the $(d-1)$-jet of $B$ at $x_0$ and is a finite linear-algebra problem; the definition does not depend on
coordinates.) Let $\rho_d(x_0)$ be the dimension of the space of 1-jets at $x_0$ of elements of $T_d(x_0)$. Since
Killing fields solve (Q) exactly, $\rho_d(x_0)\ge6$, and $\rho_d$ is non-increasing in $d$. $B$ is *data-rigid at $x_0$*
if $\rho_d(x_0)=6$ for some $d$.

### (b) Properties

**O1.1 (the hypotheses of the theorem see only the data).** For the Euclidean data of $B$:
$\operatorname{div}B=0\iff L_B\Omega=0$; $J=\operatorname{curl}B$; $J\times B=\nabla p\iff i_Bd\beta=dp$;
$|B|^2=\beta(B)$; and (H2)+(H3) say exactly $u\in\mathfrak q$. On a flux surface $S_t$ the two Boozer 1-forms of the
brief are the restrictions of $\beta$ and of the 1-form $\gamma$ determined on $TS_t$ by $\gamma(v)=(i_B\Omega)(v,N)$ for
any $N$ with $ds(N)=1$. So Boozer angles, the quasisymmetry hypothesis and force balance are defined by
$(B,\beta,\Omega)$ and the label $s$; the Euclidean metric is not needed to state them.

*Proof.* The first four statements are the definitions (see Notation in §1). For $\gamma$: the brief's form is
$\gamma(v)=|\nabla s|^{-2}\Omega(\nabla s,B,v)=(i_B\Omega)(v,N_0)$ with $N_0=\nabla s/|\nabla s|^2$, and $ds(N_0)=1$. If
$ds(N)=1$ too, then $N-N_0$ is tangent to $S_t$, and $(i_B\Omega)(v,N-N_0)=\Omega(B,v,N-N_0)=0$ because three tangent
vectors of a surface are dependent. $\square$

**O1.2 (completions are transverse complex structures).** Let $(B,\beta,\Omega)$ be data and put $b=\sqrt{\beta(B)}$,
$\sigma=b^{-1}\,i_B\Omega$ restricted to the plane field $\ker\beta$ (an area form on it). Completions correspond
bijectively to complex structures $j$ on the oriented plane bundle $\ker\beta$:
$$g=\frac{\beta\otimes\beta}{\beta(B)}+\sigma(\cdot,j\cdot)\circ\pi,\qquad\pi=\text{projection onto }\ker\beta\text{ along }B .$$

*Proof.* If $g$ is a completion then $g(B,v)=\beta(v)$, so $\ker\beta=B^{\perp}$ and $g=\beta\otimes\beta/\beta(B)+g_\perp\circ\pi$
with $g_\perp$ an inner product on $\ker\beta$. Its volume form is $(\beta/b)\wedge\mathrm{area}(g_\perp)$; contracting
with $B$ gives $i_B\Omega=b\,\mathrm{area}(g_\perp)$ on $\ker\beta$. So $g_\perp$ has the prescribed area form $\sigma$, and
an inner product on an oriented plane with prescribed area form is the same as a complex structure $j$
($g_\perp=\sigma(\cdot,j\cdot)$, $j$ = rotation by $90^\circ$). Conversely each $j$ gives a completion by the formula.
$\square$

So a completion has two free functions, and flatness is the vanishing of the Ricci tensor (six functions tied by three
Bianchi identities). Heuristically: three independent equations for two unknown functions. This count is the reason
to expect that flat completions are rigid for most data, and it is consistent with test 9: the two scalar
conditions $\operatorname{Ric}(B,B)=0$ and scalar curvature $0$ on the two free functions are a determined, not an
overdetermined, system.

**O1.3 (the module).** (i) $\mathfrak k\subset\mathcal Q(B)$ and $\mathfrak q\subset\mathcal Q(B)$; (ii) $\mathfrak
k\cap\mathfrak q$ is the set of Killing fields that preserve $B$; (iii) for $Y\in\mathcal Q(B)$, $h_Y$ is a symmetric
tensor with $h_YB=0$ and $\operatorname{tr}h_Y=0$, hence at each point an element of the two-dimensional space of
trace-free symmetric forms on $B^\perp$; (iv) if $W$ is simply connected, $Y\mapsto h_Y$ induces an isomorphism of
$\mathcal Q(B)/\mathfrak k$ onto
$$\mathcal T(B)=\{h\ \text{symmetric 2-tensor}:\ hB=0,\ \operatorname{tr}h=0,\ \operatorname{inc}h=0\},$$
where $\operatorname{inc}$ is the Saint-Venant operator (the linearisation of the curvature at the flat metric). If
$g_\epsilon$ is a smooth family of flat completions of the Euclidean data of $B$ with $g_0$ Euclidean, then
$\partial_\epsilon g_\epsilon|_0\in\mathcal T(B)$. In this sense $\mathcal Q(B)/\mathfrak k$ is the tangent space to the
flat completions, and "$\mathcal Q(B)=\mathfrak k$" says that the Euclidean metric is an infinitesimally rigid flat
completion of the data.

*Proof.* (i) Killing fields have $h_Y=0$ and zero divergence. If $Y\in\mathfrak q$ then
$(L_Yg)(B,\cdot)=L_Y(g(B,\cdot))-g(L_YB,\cdot)=L_Y\beta=0$ and $\operatorname{div}Y=0$. (ii) If $Y$ is Killing then
$L_Y\beta=g(L_YB,\cdot)$, so $L_Y\beta=0\iff L_YB=0$. (iii) $\operatorname{tr}h_Y=2\operatorname{div}Y$. (iv) By
Saint-Venant's theorem, on a simply connected domain a symmetric tensor $h$ is of the form $h_Y$ iff
$\operatorname{inc}h=0$, and $Y$ is unique up to $\mathfrak k$; $h_YB=0$ and $\operatorname{tr}h_Y=0$ are the two
conditions of (Q). For the family: $g_\epsilon(B,\cdot)=\beta$ gives $\dot g(B,\cdot)=0$; the fixed volume form gives
$\operatorname{tr}\dot g=0$; and the derivative of the curvature of $g_\epsilon$, which vanishes, is
$\operatorname{inc}\dot g$ up to a constant factor. $\square$

**O1.4 (Lemma D: the certificate).** If $\rho_d(x_0)=6$, then every $C^d$ solution $Y$ of (Q) on a neighbourhood of
$x_0$ satisfies $h_Y(x_0)=0$. Consequently, if $W$ is open and connected and the data-rigid points are dense in $W$,
then every $C^\infty$ solution of (Q) on $W$ is a Killing field: $\mathcal Q(B)=\mathfrak k$.

*Proof.* Let $Y$ be a $C^d$ solution near $x_0$ and $T$ its Taylor polynomial of degree $d$ at $x_0$. The remainder
$Y-T$ is $C^d$ with vanishing $d$-jet at $x_0$; applying the first-order operator $Y\mapsto(\operatorname{div}Y,h_YB)$,
which has smooth coefficients, gives a $C^{d-1}$ function with vanishing $(d-1)$-jet at $x_0$. So the $(d-1)$-jet at
$x_0$ of $(\operatorname{div}T,h_TB)$ equals that of $(\operatorname{div}Y,h_YB)=0$. Hence
$j^d_{x_0}Y\in T_d(x_0)$, and its 1-jet lies in a 6-dimensional space that contains the 6-dimensional space of 1-jets
of Killing fields; so it is the 1-jet of a Killing field, i.e. $\nabla Y(x_0)$ is antisymmetric. For the second
statement, $h_Y$ is continuous and vanishes on a dense set, so $h_Y=0$ on $W$, and then $\partial_i\partial_jY_k=0$.
$\square$

**O1.5 (classification for the field of the brief's Example).** Let $B_0=\nabla\varphi=e_\varphi/R$ on a domain $W$
that is invariant under the rotations about the $z$-axis, with connected meridian section
$\Sigma\subset\{(R,z):R>0\}$. Then
$$\mathcal Q(B_0)=\mathfrak k+\{f\,e_z:\ f\in C^\infty(\Sigma),\ \partial_zf=0\}.$$
(If the sets $\{z:(R,z)\in\Sigma\}$ are intervals for a dense set of $R$, then $f=f(R)$.) On a box
$\{R\in I_1,\varphi\in I_2,z\in I_3\}$ with $I_2$ shorter than $2\pi$ there are in addition exactly three more independent
solutions, e.g.
$R\varphi\,e_\varphi-R\,e_R+z\,e_z$, generating $(R,\varphi,z)\mapsto(R/\lambda,\lambda\varphi,\lambda z)$.

*Proof.* Write $Y=Y_Re_R+Y_\varphi e_\varphi+Y_ze_z$ and $Y_\varphi=Rv$. The equations $h_Ye_\varphi=0$ and
$\operatorname{div}Y=0$ are
$$\tfrac1R\partial_\varphi Y_\varphi+\tfrac1RY_R=0,\quad \partial_RY_\varphi-\tfrac1RY_\varphi+\tfrac1R\partial_\varphi Y_R=0,\quad
\tfrac1R\partial_\varphi Y_z+\partial_zY_\varphi=0,\quad \partial_RY_R+\tfrac1RY_R+\tfrac1R\partial_\varphi Y_\varphi+\partial_zY_z=0 .$$
The first gives $Y_R=-Rv_\varphi$; the second becomes (A) $Rv_R=v_{\varphi\varphi}$; the third is
$\partial_\varphi Y_z=-R^2v_z$; with the first, the fourth is $\partial_zY_z=\partial_R(Rv_\varphi)=v_\varphi+v_{\varphi\varphi\varphi}$ by (A).
Equality of the mixed derivatives of $Y_z$ gives (B) $-R^2v_{zz}=v_{\varphi\varphi}+v_{\varphi\varphi\varphi\varphi}$.
The operator $R\partial_R$ commutes with $\partial_\varphi$ and $\partial_z$ and acts on $v$ as $\partial_\varphi^2$ by (A). Applying
it to (B): $-2R^2v_{zz}-R^2\partial_\varphi^2v_{zz}=\partial_\varphi^2(v_{\varphi\varphi}+v_{\varphi\varphi\varphi\varphi})=-R^2\partial_\varphi^2v_{zz}$, the last by (B)
again. Hence $v_{zz}=0$, and (B) becomes $\partial_\varphi^2(1+\partial_\varphi^2)v=0$.
On the rotation-invariant domain $v$ is $2\pi$-periodic in $\varphi$, so its Fourier coefficients vanish except for
$k=0,\pm1$: $v=a+c\cos\varphi+d\sin\varphi$ with functions $a,c,d$ on $\Sigma$. By (A), $a_R=0$, $(Rc)_R=0$, $(Rd)_R=0$, and
$a_{zz}=c_{zz}=d_{zz}=0$. Thus $a_z$ has zero gradient on the connected $\Sigma$: $a=a_0+a_1z$; likewise
$Rc=\gamma_0+\gamma_1z$, $Rd=\delta_0+\delta_1z$ with constants. Periodicity in $\varphi$ of $Y_z$ and
$\partial_\varphi Y_z=-R^2a_1-R(\gamma_1\cos\varphi+\delta_1\sin\varphi)$ force $a_1=0$; and $\partial_zY_z=v_\varphi+v_{\varphi\varphi\varphi}=0$. So
$$Y_\varphi=a_0R+(\gamma_0+\gamma_1z)\cos\varphi+(\delta_0+\delta_1z)\sin\varphi,\quad
Y_R=(\gamma_0+\gamma_1z)\sin\varphi-(\delta_0+\delta_1z)\cos\varphi,\quad
Y_z=-R(\gamma_1\sin\varphi-\delta_1\cos\varphi)+f,$$
with $\partial_zf=0$. Here $a_0$ is the rotation about the $z$-axis, $\gamma_0,\delta_0$ the translations $e_y,-e_x$,
$\gamma_1,\delta_1$ the rotations about the $x$- and $y$-axes, and constant $f$ the translation along $z$. Conversely
$f\,e_z$ with $\partial_zf=0$ solves the four equations. Without periodicity, $\partial_\varphi^2(1+\partial_\varphi^2)v=0$ allows also
$b\varphi$ in $v$, and $a_1$ need not vanish; the same computation gives the three further solutions with $v=b_0\varphi$,
$v=a_1z$, $v=b_1z\varphi$ (and $Y_z=b_0z$, $-a_1R^2\varphi$, $\tfrac12b_1(z^2-R^2\varphi^2)$ respectively); the first is the field
displayed. $\square$

Consequences. (1) The Example of the brief is **not** data-rigid: the Euclidean metric is a flexible flat completion
of the data of $\nabla\varphi$ (shear $z\mapsto z+f(R)$; locally also the cone map). (2) $u=f(R)e_z$, $B=\nabla\varphi$,
$\psi=\int f/R\,dR$ is a vacuum pair with $\operatorname{div}u=0$, $[u,B]=0$, $h_uB=0$, $u\cdot\nabla|B|=0$,
$B\times u=\nabla\psi$, $u\cdot B=0$, and $u$ is not Killing unless $f$ is constant: a simpler local companion of
test 8, with $|B|$ constant on the cylinders $\psi=$ const (checked as field "T4" in `check_identities.py`).
(3) The exact count of §13 at a point reproduces this classification: 1-jets $8=6+2$, 2-jets $11$.

**O1.6 (exact computation of the certificate).** `code/deformation_module.py` computes $\rho_d(x_0)$ by exact rational
linear algebra (the truncated system has up to $4\cdot286$ equations in $3\cdot364$ unknowns). Finished runs:

| field (base point) | $\rho_5,\rho_7,\rho_9$ (and $\rho_{11}$) | same for (Q) with $[Y,B]=0$ added |
|---|---|---|
| generic polynomial divergence-free field, no equilibrium ($(\tfrac13,-\tfrac12,\tfrac15)$) | 8, 8, **6** | 0 |
| same field at $(\tfrac43,-\tfrac25,\tfrac37)$, $(\tfrac75,\tfrac13,-\tfrac27)$, $(-\tfrac54,\tfrac35,\tfrac12)$ | –, –, **6** at each | 0 |
| generic vacuum field, gradient of a harmonic quartic (the same four points) | 8, 8, **6** (other three points: 6 at $d=9$) | 0 |
| ABC Beltrami field $\operatorname{curl}B=B$ (origin) | 8, 8, **6** | 0 |
| Solov'ev equilibrium $\psi=(q-1)^2+qz^2$, $F=3$ ($(\tfrac65,\tfrac14,\tfrac17)$, $(\tfrac43,-\tfrac25,\tfrac37)$, $(\tfrac75,\tfrac13,-\tfrac27)$, $(-\tfrac54,\tfrac35,\tfrac12)$) | 8, 8, **6** (other three points: 6 at $d=9$) | 1 (the rotation) |
| Solov'ev equilibrium $\psi=(q-1)^2+qz^2+\tfrac12z^2$, $FF'=-1$ ($(\tfrac65,\tfrac14,\tfrac17)$) | 8, 8, **6** | 1 |
| field of test 8, $A=1,\alpha=\tfrac32,k=\tfrac23,\ell=\tfrac12$ (point $r=1,\varphi=0,z=0$) | 8, 8, **7**, **7** | 2 ($\partial_z$ and $u$) |
| $B=\nabla\varphi$, the brief's Example ($(\tfrac65,\tfrac14,\tfrac17)$) | **8**, **8**, **8** | 3 |
| S0: Solov'ev with $F=0$, purely poloidal (same point) | 8, **7**, **7** | 2 |
| P: vacuum field $(-x,-y,2z)$ (same point) | 8, **8**, **8** | 2 |
| planar field $(A_y,-A_x,0)$, $A=x^2y+\tfrac13y^3+x-y^2$ (same point) | 8, **7**, **7** | 2 |

So by Lemma D: at the tested points every solution of (Q) for the generic fields and for the two Solov'ev equilibria
has $h_Y=0$; for the field of test 8 the 1-jets of truncated solutions exceed the Killing ones by exactly one
dimension, which is accounted for by the true solution $u$ (not Killing, by test 8); for $\nabla\varphi$ the count agrees
with O1.5; the last three fields are flexible for the reason given in O1.12(i) (their 2-jet dimensions, 9, 11, 9,
and the growth of the truncated solution spaces by 4 per two orders show that $\mathcal Q$ contains more than
$\mathfrak k+\{fK\}$ there; I did not identify the rest).

**O1.7 (first-order rigidity around the Example, without force balance).** Let $(B_\epsilon,u_\epsilon)$ be a smooth
family on a fixed rotation-invariant domain $W$ as in O1.5, with $B_0=\nabla\varphi$, $u_0=\partial_\varphi=Re_\varphi$ (the
symmetry field of the Example), each pair satisfying $\operatorname{div}u_\epsilon=0$, $[u_\epsilon,B_\epsilon]=0$,
$h_{u_\epsilon}B_\epsilon=0$ and $\Phi^\epsilon_{2\pi}=\mathrm{id}$. Then $u_1=\partial_\epsilon u_\epsilon|_0$ is a Killing field
with vanishing rotation average, and $B_1=\partial_\epsilon B_\epsilon|_0$ is the sum of a field invariant under the rotations
about the $z$-axis and of $[\eta,B_0]$ for a Killing field $\eta$. That is: to first order, every deformation of the
Example through fields with a quasisymmetry field with closed orbits is a rotationally symmetric deformation composed
with a rigid motion.

*Proof.* Differentiating $h_{u_\epsilon}B_\epsilon=0$ at $0$: $h_{u_1}B_0+h_{u_0}B_1=0$, and $h_{u_0}=0$. With
$\operatorname{div}u_1=0$ this is $u_1\in\mathcal Q(B_0)$, so $u_1=K+f\,e_z$ with $K=a+\omega\times x$ and $\partial_zf=0$ by
O1.5. The derivative $\xi_\tau=\partial_\epsilon\Phi^\epsilon_\tau|_0$ solves $\partial_\tau\xi_\tau=Du_0\,\xi_\tau+u_1\circ\Phi^0_\tau$,
$\xi_0=0$, so $\xi_{2\pi}(x)=\int_0^{2\pi}Q_{-\tau}\,u_1(T_\tau x)\,d\tau$, where $T_\tau$ is the rotation by $\tau$ about the
$z$-axis and $Q_\tau$ its linear part. $\Phi^\epsilon_{2\pi}=\mathrm{id}$ gives $\xi_{2\pi}=0$: the rotation average of $u_1$
vanishes. The rotation average of $K$ is $a_ze_z+\omega_z\,e_z\times x$, and $f\,e_z$ is rotation invariant. Hence
$f=-a_z$ is constant and $\omega_z=0$: $u_1$ is a Killing field $a'+\omega'\times x$ with $a',\omega'\perp e_z$. The map
$\eta\mapsto[\eta,u_0]$ on $\mathfrak k$ has kernel spanned by $u_0$ and $e_z$, and its image is the 4-dimensional space
of such fields; choose $\eta$ with $[\eta,u_0]=u_1$. Differentiating $[u_\epsilon,B_\epsilon]=0$: $[u_0,B_1]+[u_1,B_0]=0$.
By the Jacobi identity and $[u_0,B_0]=0$, $[u_0,[\eta,B_0]]=[[u_0,\eta],B_0]=-[u_1,B_0]$. So
$[u_0,B_1-[\eta,B_0]]=0$. $\square$

*Remark (not proved in detail).* The same argument works order by order: if $u_0,\dots,u_{k-1}$ are Killing, the
order-$k$ part of $h_{u_\epsilon}B_\epsilon=0$ is $h_{u_k}B_0=0$. After a rigid motion depending on $\epsilon$ one can take
$u_\epsilon=u_0+\epsilon^ku_k+\dots$ and repeat. More generally, around a field $B_0$ with $\mathcal Q(B_0)=\mathfrak k$,
every formal family $(B_\epsilon,u_\epsilon)$ with $u_\epsilon\in\mathfrak q(B_\epsilon)$ has $u_\epsilon$ Killing to all orders
(induction on the order, no periodicity needed). Convergence is not addressed.

**O1.8 (Theorem: data-rigid points dense imply conclusions 1 and 2).** Assume (H). If the data-rigid points of $B$ are
dense in $V$, then $u$ is a Killing field, and conclusions 1 and 2 of the theorem hold.

*Proof.* By (H2), (H3), $u\in\mathcal Q(B)$ on the connected set $V$. By O1.4, $h_u=0$. By (H4) $u\not\equiv0$, and Lemma
S2 applies. $\square$

**O1.10 (characteristics: flux surfaces are characteristic for (Q)).** The principal symbol of (Q) at a covector
$\xi\ne0$ (real or complex) is injective iff $\xi\cdot B\ne0$; if $\xi\cdot B=0$ its kernel is spanned by $B\times\xi$. Hence
every surface tangent to $B$, in particular every flux surface, is characteristic for (Q), and for smooth solutions
"$h_Y=0$" does not continue across such a surface. Example: $B_0=\nabla\varphi$ and $Y=f(R)e_z$ with $f$ smooth, constant
for $R\le R_1$ and not constant for $R>R_1$, is a Killing field inside the cylinder $R=R_1$ and not outside (O1.5).

*Proof.* The symbol equations are $\xi\cdot Y=0$ and $\xi\,(Y\cdot B)+(\xi\cdot B)\,Y=0$. If $\xi\cdot B\ne0$ the second gives
$Y=c\,\xi$, and then $2c(\xi\cdot B)\xi=0$, so $c=0$. If $\xi\cdot B=0$ the second gives $Y\cdot B=0$, and with $Y\cdot\xi=0$,
$Y\parallel B\times\xi$. $\square$

This is how the module sees tests 4 and 5: in the smooth category a symmetry on an inner solid cannot be continued
outward across a flux surface by any argument based on (Q), while for analytic data it can. It also shows that
(Q) is neither elliptic nor of finite type at the level of its symbol; its rigidity for generic $B$ (O1.6) comes
from the compatibility conditions, which appear only after several prolongations.

**O1.11 (the module belongs to the congruence of field lines).** (i) $\mathcal Q(B)=\mathcal Q(fB)$ for every
nowhere-zero function $f$: the system (Q), the certificate and data-rigidity depend only on the direction field
$\hat b=B/|B|$, i.e. on the congruence of field lines. (ii) $u\in\mathfrak q(B)$ iff $u$ is a symmetry of the *unit
data* $(\hat b,\hat b^\flat,\Omega)$ and $u\cdot\nabla|B|=0$. So quasisymmetry in the symmetry-field form is a statement
about the congruence (a volume-preserving flow that maps field lines to field lines, preserves arclength along them
and preserves the plane field $\hat b^\perp$) plus the invariance of the strength. (iii) Of the classical kinematic
quantities of the congruence, the expansion $\operatorname{div}\hat b$, the twist $\hat b\cdot\operatorname{curl}\hat b$
and the curvature covector $(\nabla_{\hat b}\hat b)^\flat$ are invariants of the unit data, hence preserved by every
symmetry of the data; the shear is not: it is the velocity of the transverse complex structure $j$ along $\hat b$,
as $h$ is its velocity along $u$. (iv) In the language of almost contact geometry: $(\xi,\eta,\phi)=(\hat b,\hat
b^\flat,\hat b\times\cdot)$ with the Euclidean metric is an almost contact metric structure on $U$; completions of
the unit data are the almost contact metric structures with the same $\xi$, $\eta$ and volume; and an automorphism
of $(\xi,\eta,\Omega)$ is an isometry iff it preserves $\phi$.

*Proof.* (i) $h_Y(fB)=f\,h_YB$. (ii) For $u\in\mathfrak q(B)$, $u(|B|)=0$ (proof of Lemma S1(1)), so
$[u,\hat b]=|B|^{-1}[u,B]=0$ and $L_u(|B|^{-1}\beta)=0$; the converse is the same computation backwards. The
flow then preserves $\ker\hat b^\flat=\hat b^\perp$ and $\hat b^\flat(\hat b)=1$. (iii) $L_{\hat b}\Omega=(\operatorname{div}\hat
b)\Omega$; $\eta\wedge d\eta=(\hat b\cdot\operatorname{curl}\hat b)\,\Omega$; and
$i_{\hat b}d\eta=(\operatorname{curl}\hat b\times\hat b)^\flat=(\nabla_{\hat b}\hat b)^\flat$ for a unit field. The restriction
of $L_{\hat b}g$ to $\hat b^\perp$ is twice the symmetric part of $\nabla\hat b$ there, whose trace-free part is the
shear. (iv) $\phi^2=-1+\eta\otimes\xi$ and $g(\phi X,\phi Y)=g(X,Y)-\eta(X)\eta(Y)$ hold for $\phi=\hat b\times\cdot$; the rest
is O1.2. $\square$

**O1.12 (elementary sources of flexibility; the remark in test 8 needs $u\cdot B\ne0$).**

(i) *Fields orthogonal to a Killing field.* Let $K$ be a Euclidean Killing field with $K\cdot B=0$ and $f$ a function
with $B\cdot\nabla f=K\cdot\nabla f=0$. Then $fK\in\mathcal Q(B)$ and $h_{fK}=\nabla f\otimes K+K\otimes\nabla f$, which is
non-zero where $df\ne0$, $K\ne0$. If moreover $[K,B]=0$, then $fK\in\mathfrak q(B)$: it is a symmetry of the data,
with $fK\cdot B=0$ and $fK\cdot\nabla|B|=0$.

(ii) *Several commuting symmetries.* Let $(B,p)$ be an equilibrium, $K_1,\dots,K_r$ commuting Killing fields that
preserve $B$, and $f_1,\dots,f_r$ functions annihilated by $B$ and by all $K_j$. Then
$u=\sum_if_iK_i$ satisfies $\operatorname{div}u=0$, $[u,B]=0$, and $L_u\beta=\sum_i(K_i\cdot B)\,df_i$. So
$u\in\mathfrak q(B)$ iff $\sum_i(K_i\cdot B)\,df_i=0$.

(iii) *Consequence for one symmetry.* Let $K$ be a Killing field preserving $B$ and $u\in\mathfrak q(B)$, on a connected
open set where $u\ne0$ and $d|B|^2\wedge d(B\cdot\nabla|B|^2)\ne0$. Then $K=fu$ with $B\cdot\nabla f=u\cdot\nabla f=0$ and
$(u\cdot B)\,df=0$. If $u\cdot B\ne0$ on a dense subset, $f$ is constant. If $u\cdot B\equiv0$, $f$ need not be
constant.

*Proof.* (i) $h_{fK}=f\,h_K+\nabla f\otimes K+K\otimes\nabla f$ and $h_K=0$, so
$h_{fK}B=(B\cdot\nabla f)K+(K\cdot B)\nabla f=0$; $\operatorname{div}(fK)=K\cdot\nabla f=0$; $[fK,B]=f[K,B]-(B\cdot\nabla f)K$.
(ii) $[f_iK_i,B]=-(B\cdot\nabla f_i)K_i=0$; $\operatorname{div}(f_iK_i)=K_i\cdot\nabla f_i=0$;
$L_{f_iK_i}\beta=f_iL_{K_i}\beta+(i_{K_i}\beta)\,df_i$ and $L_{K_i}\beta=0$ because $K_i$ is Killing and preserves $B$.
(iii) $F=|B|^2$ and $G=B\cdot\nabla F$ are annihilated by $u$ (Lemma S1 and $[u,B]=0$) and by $K$. Where
$dF\wedge dG\ne0$ the common kernel of $dF,dG$ is a line, so $K=fu$. Then $0=\operatorname{div}K=u\cdot\nabla f$,
$0=[K,B]=-(B\cdot\nabla f)u$, and $0=L_K\beta=fL_u\beta+(u\cdot B)\,df$. $\square$

Examples (all machine-checked, `check_orthogonal_killing.py`):

- *P (vacuum).* $B=\nabla(z^2-\tfrac12R^2)=(-x,-y,2z)$, $K=\partial_\varphi=(-y,x,0)$, $u=f(R^2z)\,K$ with any $f$. Then
  $\operatorname{curl}B=0$, $\operatorname{div}u=0$, $[u,B]=0$, $(\nabla u+\nabla u^{\mathsf T})B=0$, $u\cdot\nabla|B|=0$, $K$
  preserves $B$, and $d|B|^2\wedge d(B\cdot\nabla|B|^2)\ne0$ ($|B|^2=R^2+4z^2$, $B\cdot\nabla|B|^2=16z^2-2R^2$), but $u$ is not
  a constant multiple of $K$ and not a Killing field. **So the last statement of test 8 in the brief ("then $u$ is a
  constant multiple of $K$") is false as written when $u\cdot B=0$; it holds with the extra hypothesis
  $u\cdot B\ne0$, by (iii).**
- *PL (planar equilibria).* $B=(A_y,-A_x,0)$ with $A=A(x,y)$, $u=f(A)e_z$; force balance holds iff $\Delta A$ is a
  function of $A$. The pair of O1.5(2) is the case $A=-\log R$.
- *S0 (compact tori).* $B=\nabla s\times\nabla\varphi$, $s=(q-1)^2+qz^2$, $p=-10s$ (Solov'ev without toroidal field), on a
  shell $0<s_1<s<s_2<1$: a smooth equilibrium with compact nested flux tori and $\nabla p\ne0$, with the non-Killing
  symmetry fields $u=f(s)\,\partial_\varphi$. All orbits of $u$ are closed, with period $2\pi/f(s)$. Only the
  normalisation of the period in (H4) singles out the rotation. (This field vanishes on the circle $s=0$, so it
  is not a filled equilibrium in the sense of the brief; the field itself is rotationally symmetric, so the
  theorem is not contradicted. What fails without the period normalisation is only "$u$ is Killing".)
- *Screw pinch.* $B=B_\varphi(r)e_\varphi+B_z(r)e_z$ with $K_1=\partial_\varphi$, $K_2=\partial_z$: by (ii),
  $u=f_1(r)\partial_\varphi+f_2(r)\partial_z$ is a symmetry of the data iff $rB_\varphi f_1'+B_zf_2'=0$. Checked for
  $B=re_\varphi+(1+r^2)e_z$, $f_1=r^2$: here $u\cdot B\ne0$, $u$ is not Killing, and $|B|$ is a flux function, so
  $B\cdot\nabla|B|^2=0$.

The exact counts (O1.6, last three rows) confirm (i): for S0, P and a planar field the 1-jets of solutions of (Q)
with $[Y,B]=0$ have $m$-jets of dimensions $[1,2,3]$ for $m=0,1,2$, exactly the jets of $f(\psi)K$; and
$\rho_9=7,8,7$.

### (c) How the rigidity would follow; the gaps

O1.8 reduces conclusions 1 and 2 to G0 and to the density of data-rigid points. But that density is **false in the
brief's Example** (O1.5), and the certificate cannot hold at points where a non-Killing symmetry exists (test 8). So
the statement to prove is narrower:

- **Gap G1 (non-flexibility along the symmetry).** For a quasisymmetric filling with symmetry field $u$ as in (H):
  $u\in\mathcal Q(B)$ implies $u\in\mathfrak k$. Equivalently: the flow of $u$, which preserves the data
  $(B,\beta,\Omega)$, cannot move the transverse complex structure $j$ of the flat completion. Here force balance, the
  compact tori and the closed orbits must be used. O1.5 and O1.7 carry this out in one case: there $\mathcal Q$ is
  larger than $\mathfrak k$, and the closed orbits of (H4) are exactly what removes the excess.
- **Gap G2 (from a point to an open set).** $\rho_d(x_0)=6$ at one point does not imply the same nearby: $\rho_d$ is a
  difference of two ranks and is not semicontinuous. (O1.5 shows the phenomenon: at the base point the 1-jet of the
  extra solution with $v=a_1z$ is the 1-jet of a rotation.) For polynomial or rational $B$ the truncated system has
  coefficients in $\mathbb Q(x,y,z)$ and the generic value of $\rho_d$ could be certified by a rank computation over
  that field; I did not do it. On the set where the two ranks are locally constant the value of $\rho_d$ can only
  jump up near a point, so the generic value is the largest one; four independent rational points giving 6 make
  it very likely that 6 is the generic value for the three fields tested at four points, but this is evidence,
  not proof. The table in O1.6 is proof at the listed points only.
- **Gap G0** (§1; largely closed by O9.7 in §9a, the remainder is G10).

A route to G1 that I did not complete: (Q) is overdetermined, and the counts suggest that its compatibility
conditions (Cartan–Kuranishi prolongation; the count stabilises at order 9 in the examples) force $h_Y=0$ wherever
some differential invariant $\mathcal I(B)$ of the 8-jet of the direction field of $B$ is non-zero. I have not
computed $\mathcal I$, and its existence in this form is not proved. The *flexibility locus*
$\{\mathcal I(B)=0\}$ contains test 8, $\nabla\varphi$ and all fields of O1.12. In the known examples of non-Killing
symmetries **with $u\cdot B\ne0$** (test 8; the screw pinch of O1.12) one has $d|B|^2\wedge d(B\cdot\nabla|B|^2)=0$.
**Conjecture O1.9:** *if $(B,p)$ is an equilibrium, $u\in\mathfrak q(B)$, $u\cdot B\ne0$ and $h_u\ne0$ on an open set,
then $d|B|^2\wedge d(B\cdot\nabla|B|^2)=0$ there.* Without the hypothesis $u\cdot B\ne0$ the statement is false (Example P
of O1.12). With O1.12(iii) the conjecture would settle the local question for $u\cdot B\ne0$, and it would reduce G1
to two cases: shells on which $u\cdot B\equiv0$ (as in S0, where the closed orbits of fixed period decide), and
fillings whose strength satisfies $dF\wedge dG=0$, $F=|B|^2$, $G=B\cdot\nabla F$, on an open set (on each surface
$B\cdot\nabla F$ is a function of $F$ and the label; the Example has $G=0$).

### (d) Where the hypotheses enter

- *Force balance:* not used in O1.1–O1.8. The certificate holds for the non-equilibrium generic field as well. It
  must enter in G1: by test 7 there are fields without force balance that carry a non-Killing $u\in\mathfrak q$, and
  such fields are flexible wherever $h_u\ne0$ by Lemma D.
- *Quasisymmetry on every surface down to the axis:* through (H) on all of $V$ (gap G0). With (H) only on a shell,
  O1.8 gives a Killing field on the shell and nothing outside it.
- *Closed axis and closed orbits:* in Lemma S2 (the Killing field is a rotation, the invariant curve a circle) and in
  O1.7 (the closed orbits remove the shear $f(R)e_z$).
- *Smoothness:* $C^d$ with $d=9$ in the computed cases. Analyticity is not used; no unique continuation is claimed.

### (e) Tests

- Tests 1–3 (one torus): (H) asks for a field $u$ on an open set; nothing follows from one torus. In test 1 the
  symmetry-field form fails on the torus, and O1 says nothing. Passed.
- Test 4 (smooth shell): O1.8 on the inner solid gives the rotation there. Data-rigidity is a pointwise condition on
  the jet of $B$ and $u\in\mathcal Q$ is only assumed where the tori are quasisymmetric, so nothing propagates outward
  across $S_{t_1}$. Passed. (Applied on a shell with (H) there, O1.4 would give a symmetric field on the shell; the
  brief knows no counterexample to that.)
- Tests 5, 6: consistent; O1 uses no analyticity and does not reprove them. For test 6 note that $c\nabla\phi$ is exactly
  the flexible field of O1.5, so the certificate route is unavailable in vacuum and the closed-orbit argument of O1.7
  is needed.
- Test 7: no contradiction, since O1.8 has a hypothesis on $B$ that those fields must violate; O1 does not use force
  balance and says so. (No explicit field of test 7 is given in the brief, so none was computed.)
- Test 8: computed. $\rho_9=\rho_{11}=7$: one flexible direction, as the non-Killing $u$ requires. The certificate does
  not "prove" $u$ Killing there. Passed. The closing remark of test 8 ("$u$ is a constant multiple of $K$") is
  contradicted by Example P of O1.12 when $u\cdot B=0$; O1.12(iii) is the corrected statement. Nothing in this file
  uses the remark.
- Test 9 (curved metrics): Lemma D uses the six Killing fields of the flat metric. In the language of O1.2 the
  curved examples are non-flat completions with a symmetry of the data that moves $j$; the conditions
  $\operatorname{Ric}(B,B)=0$ and scalar curvature $0$ do not make the system for $j$ overdetermined. Passed.
- Tests 10, 11: O1 makes no statement at finite order along the axis. Passed.
- Test 12: O1 does not end in a scalar identity; it ends in gap G1.

## 3. O2 — The transverse quadratic differential $h=L_ug$ and the defect field $E$

### (a) Definitions

Assume (H). $h=h_u=L_ug$, and $E=h\,u$ (the vector with $E_i=h_{ij}u_j$), $w=\operatorname{curl}u$. By O1.3, $h$ is at
each point a trace-free symmetric form on the plane $B^\perp$. In an oriented orthonormal frame $e_1,e_2$ of
$B^\perp$ with dual coframe $e^1,e^2$,
$$h=\lambda_1(e^1e^1-e^2e^2)+\lambda_2(e^1e^2+e^2e^1)=\operatorname{Re}\big(\bar\mu\,(e^1+ie^2)^2\big),\qquad\mu=\lambda_1+i\lambda_2 ,$$
a quadratic differential for the complex structure $j$ of O1.2. Meaning: the flow $\Phi_\tau$ of $u$ preserves the
data, so $\Phi_\tau^*g$ is a path of completions, $\frac{d}{d\tau}\Phi_\tau^*g=\Phi_\tau^*h$, and $h$ is the velocity of the
transverse complex structure along the flow. $u$ is Killing iff its flow is transversally holomorphic.

### (b) Properties (all proved here; checked symbolically, §13)

**O2.1 (the lemma behind all identities).** If $Z$ is a vector field with $[u,Z]=0$, then $hZ=(L_uZ^\flat)^\sharp$ and
$\operatorname{curl}(hZ)=[u,\operatorname{curl}Z]$. If $f$ is a function with $u(f)=0$, then $[u,\nabla f]=-h\nabla f$, and
for two such functions $h(\nabla f_1,\nabla f_2)=-u\langle\nabla f_1,\nabla f_2\rangle$. For every function,
$u(\Delta f)-\Delta(uf)=-\operatorname{div}(h\nabla f)$.

*Proof.* $L_u(g(Z,\cdot))=(L_ug)(Z,\cdot)+g([u,Z],\cdot)=h(Z,\cdot)$. Then
$d(L_uZ^\flat)=L_u(dZ^\flat)=L_u(i_{\operatorname{curl}Z}\Omega)=i_{[u,\operatorname{curl}Z]}\Omega$ since $L_u\Omega=0$. For
functions, $L_ug^{-1}=-g^{-1}hg^{-1}$, so $L_u(\nabla f)=L_u(g^{-1}df)=-h\nabla f+\nabla(uf)$ and
$u\,(g^{-1}(df_1,df_2))=-h(\nabla f_1,\nabla f_2)$ for invariant $f_i$. Finally $L_u$ commutes with $\operatorname{div}$
because $L_u\Omega=0$, so $u(\Delta f)=\operatorname{div}(L_u\nabla f)=-\operatorname{div}(h\nabla f)+\Delta(uf)$. $\square$

**O2.2 (identities).** Under (H):

1. $E=(u\cdot\nabla)u+\tfrac12\nabla|u|^2=w\times u+\nabla|u|^2$; $E\cdot B=0$; $E\cdot u=u(|u|^2)$.
2. $\operatorname{curl}E=[u,w]$, $\operatorname{div}E=\tfrac12|h|^2+u\cdot\Delta u$, and
   $\tfrac12|h|^2-|w|^2=2\operatorname{div}E-\Delta|u|^2$.
3. On $V^*$, with $n=\nabla\psi/|\nabla\psi|$, $t=\hat b\times n$: $u=\tfrac Cb\hat b-\tfrac{|\nabla\psi|}{b}t$,
   $\lambda_1=h(n,n)=-u(\log|\nabla\psi|^2)$, $E=-\tfrac{|\nabla\psi|}{b}(\lambda_2n-\lambda_1t)$, and
   $|E|^2=\tfrac{|\nabla\psi|^2}{2b^2}|h|^2$.
4. $hJ=-p'(\psi)E$ on $V^*$, and $\operatorname{curl}(hJ)=-[u,\Delta B]$ on $V$; so $\operatorname{curl}(p'E)=[u,\Delta B]$.
5. $\Delta\psi+B\cdot w+CC'+p'|u|^2=0$ on $V^*$ (the generalised Grad–Shafranov equation in this notation).
6. $L_BL_Bg=2\operatorname{Hess}P+2(\partial_iB\cdot\partial_jB)$ for every equilibrium, hence
   $L_B^2h=2L_u\big(\operatorname{Hess}P+(\partial_iB\cdot\partial_jB)\big)$.

For every $Y\in\mathcal Q(B)$ (no commutation with $B$, no force balance), with $h=h_Y$:

7. $(B\cdot\nabla)Y=\tfrac12(\operatorname{curl}Y)\times B$.
8. $B\cdot\Delta Y=-h_{ij}\partial_iB_j$ and $B\cdot(B\cdot\nabla)\Delta Y=h_{ij}\,\partial_kB_i\,\partial_kB_j$.
9. $|\nabla h|^2-2|\Delta Y|^2=\operatorname{div}\big(\tfrac12\nabla|h|^2-2h\,\Delta Y\big)$.

*Proofs.* (1) $E_i=(\partial_iu_j+\partial_ju_i)u_j=\tfrac12\partial_i|u|^2+(u\cdot\nabla)u_i$ and
$(u\cdot\nabla)u=w\times u+\tfrac12\nabla|u|^2$. $E\cdot B=h(u,B)=0$. $E\cdot u=2u_iu_j\partial_iu_j=u(|u|^2)$.
(2) O2.1 with $Z=u$ gives the curl. $\partial_i(h_{ij}u_j)=(\partial_ih_{ij})u_j+h_{ij}\partial_iu_j$, with
$\partial_ih_{ij}=\Delta u_j+\partial_j\operatorname{div}u=\Delta u_j$ and $h_{ij}\partial_iu_j=\tfrac12h_{ij}h_{ij}$. Splitting $\nabla u$
into symmetric and antisymmetric parts, $|\nabla u|^2=\tfrac14|h|^2+\tfrac12|w|^2$, and
$\Delta|u|^2=2|\nabla u|^2+2u\cdot\Delta u$; subtract from $2\operatorname{div}E$.
(3) $u$ is tangent to the flux surface, $u\cdot\hat b=C/b$, and $B\times u=b\,u_t\,\hat b\times t=-b\,u_t\,n$ must equal
$\nabla\psi$, so $u_t=-|\nabla\psi|/b$. By O2.1, $h(\nabla\psi,\nabla\psi)=-u(|\nabla\psi|^2)$. With
$h=\lambda_1(nn-tt)+\lambda_2(nt+tn)$: $hu=u_t(\lambda_2n-\lambda_1t)$, and $|h|^2=2(\lambda_1^2+\lambda_2^2)$.
(4) $J=-C'B-p'u$ (Lemma S1) and $hB=0$. $[u,J]=0$, so O2.1 with $Z=J$ gives
$\operatorname{curl}(hJ)=[u,\operatorname{curl}J]=-[u,\Delta B]$.
(5) $\Delta\psi=\operatorname{div}(B\times u)=u\cdot J-B\cdot w=-CC'-p'|u|^2-B\cdot w$.
(6) For a symmetric tensor $k$, $(L_Bk)_{ij}=B_l\partial_lk_{ij}+k_{lj}\partial_iB_l+k_{il}\partial_jB_l$. With
$k=L_Bg$, $k_{ij}=\partial_iB_j+\partial_jB_i$:
$(L_Bk)_{ij}=[B_l\partial_l\partial_iB_j+\partial_iB_l\partial_lB_j]+[B_l\partial_l\partial_jB_i+\partial_jB_l\partial_lB_i]+2\partial_iB_l\partial_jB_l
=\partial_i\big((B\cdot\nabla)B_j\big)+\partial_j\big((B\cdot\nabla)B_i\big)+2\partial_iB_l\partial_jB_l$, and $(B\cdot\nabla)B=\nabla P$.
Since $[u,B]=0$, $L_B^2h=L_B^2L_ug=L_uL_B^2g$.
(7) $hB=0$ reads $(B\cdot\nabla)Y_i=-B_l\partial_iY_l$, and
$((\operatorname{curl}Y)\times B)_i=(B\cdot\nabla)Y_i-B_l\partial_iY_l=2(B\cdot\nabla)Y_i$.
(8) $\Delta Y_j=\partial_ih_{ij}$ since $\operatorname{div}Y=0$. Differentiating $h_{ij}B_j=0$:
$B_j\partial_ih_{ij}=-h_{ij}\partial_iB_j$, the first identity; in the same way $\partial_k(h_{ij}B_i)=0$ gives
$B_i\partial_kh_{ij}=-h_{ij}\partial_kB_i$. Apply $\Delta$ to $h_{ij}B_j=0$ and contract with $B_i$:
$B_iB_j\Delta h_{ij}+2B_i\partial_kh_{ij}\partial_kB_j+B_ih_{ij}\Delta B_j=0$; the last term vanishes and the middle one is
$-2h_{ij}\partial_kB_i\partial_kB_j$, so $B_iB_j\Delta h_{ij}=2h_{ij}\partial_kB_i\partial_kB_j$. On the other hand $\Delta h_{ij}=\partial_i\Delta Y_j+\partial_j\Delta Y_i$, so
$B_iB_j\Delta h_{ij}=2B\cdot(B\cdot\nabla)\Delta Y$.
(9) $\tfrac12\Delta|h|^2=|\nabla h|^2+h_{ij}\Delta h_{ij}=|\nabla h|^2+2h_{ij}\partial_i\Delta Y_j$, and
$\operatorname{div}(h\,\Delta Y)=|\Delta Y|^2+h_{ij}\partial_i\Delta Y_j$. $\square$

**O2.3 (Gram criterion).** Assume (H). Let $A\subset V$ be open with $C=u\cdot B\ne0$ on $A$, and $f_1,f_2$ functions on
$A$ with $u(f_i)=0$ and $df_1\wedge df_2\ne0$. Then $u$ is Killing on $A$ iff the three functions
$\langle\nabla f_i,\nabla f_j\rangle$ are $u$-invariant.

*Proof.* If $u$ is Killing its flow preserves $g$ and $f_i$. Conversely $\nabla f_1,\nabla f_2$ are independent and
orthogonal to $u$, so they span $u^\perp$; by O2.1, $h$ vanishes on $u^\perp$. Also $hB=0$ and $B\notin u^\perp$. So
$h=0$. $\square$

Natural invariant functions are $\psi$, $F=|B|^2$, $G=B\cdot\nabla F$, and all $(B\cdot\nabla)^kF$ (they are invariant
because $[u,B]=0$). Since the orbit space is two-dimensional, any three of them are functionally dependent:
$d\psi\wedge dF\wedge dG=0$. For $(f_1,f_2)=(\psi,F)$ the criterion gives three scalar identities
$u|\nabla\psi|^2=0$, $u\langle\nabla\psi,\nabla F\rangle=0$, $u|\nabla F|^2=0$. The first is the identity of test 12:
$b^2u(|u|^2)=u(|\nabla\psi|^2)$ by Lemma S1(5), and $|\nabla p|^2=p'^2|\nabla\psi|^2$.

**O2.4 (Euler form).** By (1) and Lemma S3: on $V^*$, $u$ is Killing iff $(u\cdot\nabla)u=-\nabla(\tfrac12|u|^2)$, i.e. iff
$u$ is a steady solution of the incompressible Euler equations with pressure $\tfrac12|u|^2$. The pair
$(B\cdot\nabla)B=\nabla P$, $(u\cdot\nabla)u=-\nabla(\tfrac12|u|^2)$ of commuting "flows" is what the theorem asserts; the
first is the hypothesis.

### (c) How rigidity would follow; gaps

One has to prove $E=0$ (two scalar functions $\lambda_1,\lambda_2$). **Gap G3:** a mechanism that forces $\mu=0$. What the
identities give and do not give:

- (3) shows $\lambda_1=-u(\log|\nabla\psi|^2)$ is a $u$-derivative, so its orbit averages vanish; nothing similar is
  known for $\lambda_2$. Test 12 says that under its hypotheses $\lambda_1\equiv0$ implies $\lambda_2\equiv0$.
- (2), (9) are divergence identities with one definite term ($|h|^2$, $|\nabla h|^2$) and one indefinite term
  ($u\cdot\Delta u$, $|\Delta Y|^2$ with the wrong sign). I found no combination with a sign.
- (4) is not independent of the rest: with $\nabla\psi\times B=|B|^2u-CB$ and $\nabla\psi\times u=Cu-|u|^2B$ one finds
  $\Delta B=-\operatorname{curl}J=-(C''C+C'^2+p''|u|^2)B+(C''|B|^2-C'p'+p''C)u+p'w$, hence
  $[u,\Delta B]=-p''\,u(|u|^2)\,B+p'[u,w]$, while $\operatorname{curl}(p'E)=p''\nabla\psi\times E+p'[u,w]$ and
  $\nabla\psi\times E=-(E\cdot u)B$. So (4) reduces to (2) and carries no new information. (The four relations used here are
  checked on the field of test 8 by `code/check_o2_note.py`, §13.)
- (6), the second identity of (8), and (9) are the identities in which flatness enters (through commuting second
  derivatives; in a curved metric (6) acquires a term proportional to $R(B,\cdot,B,\cdot)$, the tidal tensor of
  the field lines). (6) is a second-order transport equation for $h$ along the field lines whose right side
  contains first derivatives of $h$ in all directions (through $L_u$ of the Levi-Civita connection); it is one
  of the compatibility conditions of (Q) (O1) and I could not close it.

So O2 is a reformulation with a toolbox; it does not prove the scalar identity it ends in, and by the rule attached
to test 12 it is not a proof.

### (d) Hypotheses

Force balance enters in (4), (5), (6) through $J=-C'B-p'u$ and $(B\cdot\nabla)B=\nabla P$; (1)–(3), (7)–(9), O2.1,
O2.3 do not use it. Flatness of the metric enters only in the formula for $\operatorname{div}E$ in (2), in (6),
in the second identity of (8) and in (9); every other statement of O2 holds verbatim on a Riemannian 3-manifold,
and therefore (test 9) cannot be the source of a proof. Tori and closed orbits enter only through (H) and Lemma S1. Nothing is used at the axis.
Smoothness $C^3$ suffices.

### (e) Tests

All identities of O2.2 (1)–(6) and Lemma S1 were verified symbolically on the field of test 8, where $h\ne0$, so none
of them forces $h=0$ (test 8 passed), and on the pair of O1.5(2) and a Solov'ev equilibrium. (7)–(9) and the first
part of (6) were verified on the first two. Tests 1–6, 9–11: O2 asserts nothing about them. Test 7: (1)–(3),
(7)–(9) hold without force balance and are consistent with non-Killing $u$. Test 12: O2.3 contains it and does not
prove it.

## 4. O3 — The label-space form of the equations and the pressure-weighted volume functional

### (a) Definitions

Assume (H). Let $A\subset V^*$ be an open union of $u$-orbits carrying a function $\chi$ with $u(\chi)=0$ and
$d\psi\wedge d\chi\ne0$, and a surface transverse to $u$ on which $(\psi,\chi)$ are coordinates. The *label map* is
$$X(\psi,\chi,\zeta)=\Phi_\zeta\big(\text{point of the transversal with labels }(\psi,\chi)\big),$$
$2\pi$-periodic in $\zeta$, with $X_\zeta=u\circ X$. Put $\rho=\det(X_\psi,X_\chi,X_\zeta)$ (orient $\chi$ so that $\rho>0$),
$\{f,g\}=f_\psi g_\chi-f_\chi g_\psi$, and for a function $P(\psi,\chi)$
$$\mathcal L_P[X]=\int\Big(\tfrac12\rho\,|DX|^2-P\,\det(X_\psi,X_\chi,X_\zeta)\Big)\,d\psi\,d\chi\,d\zeta,\qquad
D=\rho^{-1}\partial_\chi+B^\zeta\,\partial_\zeta .$$

### (b) Properties

**O3.1.** Under (H): $\rho$ and the components of $B=B^\chi\partial_\chi+B^\zeta\partial_\zeta$ do not depend on $\zeta$;
$\rho B^\chi=1$; $B\circ X=DX$; $P=p+\tfrac12|B|^2$ is a function of $(\psi,\chi)$; and
$$\rho\,D^2X=\{P,X\}\times X_\zeta\quad\text{(EL)},\qquad \det(X_\psi,X_\chi,X_\zeta)=\rho(\psi,\chi)\quad\text{(V)},\qquad
|DX|^2=2\big(P-p(\psi)\big)\quad\text{(S)} .$$
So a quasisymmetric equilibrium is a solution $X$, periodic in $\zeta$, of a system that is polynomial of degree at
most 3 in $X$ and autonomous in $\zeta$ (all coefficients are functions on the orbit space).

*Proof.* The flow of $u$ is the translation in $\zeta$; it preserves volume, hence $\partial_\zeta\rho=0$; $[u,B]=0$ gives
$\partial_\zeta B^\chi=\partial_\zeta B^\zeta=0$, and $B(\psi)=0$ gives $B^\psi=0$. From $X_\chi\times X_\zeta=\rho\nabla\psi$ and
$B\times u=\nabla\psi$: $B^\chi\rho\nabla\psi=\nabla\psi$. $u(P)=0$ by Lemma S1. Force balance is $(B\cdot\nabla)B=\nabla P$,
and $\rho\nabla P=P_\psi\,X_\chi\times X_\zeta+P_\chi\,X_\zeta\times X_\psi+P_\zeta\,X_\psi\times X_\chi$ with $P_\zeta=0$. $\square$

**O3.2 (variational form).** For given functions $\rho,B^\zeta,P$ of $(\psi,\chi)$, (EL) is the Euler–Lagrange equation
of $\mathcal L_P$ for unconstrained, compactly supported variations of $X$.

*Proof.* $\rho D=\partial_\chi+\rho B^\zeta\partial_\zeta$ has $\zeta$-independent coefficients, so
$\int\rho\,DX\cdot D\,\delta X=-\int\delta X\cdot\rho D^2X$. The variation of the determinant is
$\partial_\psi\delta X\cdot(X_\chi\times X_\zeta)+\partial_\chi\delta X\cdot(X_\zeta\times X_\psi)+\partial_\zeta\delta X\cdot(X_\psi\times X_\chi)$,
and the three cofactor vectors have zero label-divergence (Piola), so
$\delta\int P\det=-\int\delta X\cdot(P_\psi X_\chi\times X_\zeta+P_\chi X_\zeta\times X_\psi)=-\int\delta X\cdot\{P,X\}\times X_\zeta$.
$\square$

Its symmetries are the Euclidean motions of the target and the translations of $\zeta$. The Noether identity of the
latter is $D(DX\cdot X_\zeta)=\tfrac12\partial_\zeta|DX|^2$, i.e. $B\cdot\nabla(u\cdot B)=0$ given (S); those of the former are in O4.

**O3.3 (what rigidity says here).** Conclusions 1, 2 hold iff $X(\psi,\chi,\zeta)=T_\zeta X(\psi,\chi,0)$ for a rotation group
$T_\zeta$: the periodic solution of the autonomous system is a *relative equilibrium* (rotating wave) for the Euclidean
group. In particular $X$ is then a trigonometric polynomial of degree 1 in $\zeta$.

**O3.4 (negative: Fourier-multiplier variations).** Let $\mathcal M$ be a real symmetric Fourier multiplier in
$\zeta$ (it commutes with $D$ and with multiplication by functions of $(\psi,\chi)$). Pairing (EL) with $\mathcal MX$
and averaging over $\zeta$:
$$\partial_\chi\langle DX\cdot\mathcal MX\rangle-\rho\,\langle DX\cdot\mathcal M\,DX\rangle=\big\langle\det(\{P,X\},X_\zeta,\mathcal MX)\big\rangle .$$
On a torus with $\chi$ a global angle on the circle of orbits and $\mathcal M=\Pi_{\ge2}$ the projection onto the
harmonics $|k|\ge2$:
$$\oint\rho\,\big\langle|\Pi_{\ge2}B|^2\big\rangle\,d\chi=-\oint\big\langle\det(\{P,X\},X_\zeta,\Pi_{\ge2}X)\big\rangle\,d\chi .$$
The left side is what must vanish for a rotating wave; the right side is cubic in $X$ with no sign. I found no
multiplier for which the cubic term is controlled. This route is closed as far as I can see.

*Remark (vacuum).* If $\operatorname{curl}B=0$, $B=\nabla\Phi=\nabla\psi\times\nabla\alpha$ locally, then in the labels
$(\psi,\alpha,\Phi)$ the map satisfies $X_\Phi=X_\psi\times X_\alpha$ (because $X_\Phi=B/|B|^2$ and
$X_\psi\times X_\alpha=\det(X_\psi,X_\alpha,X_\Phi)\nabla\Phi=B/|B|^2$): the equipotential surface moves along its normal
with speed equal to its area density in the flux labels. Quasisymmetry is then a symmetry of this evolution. Not
pursued.

### (c) Rigidity; gaps

**Gap G4:** prove that a $\zeta$-periodic solution of (EL), (V), (S) on a family of nested tori closing on an axis is a
relative equilibrium. The standard tools for such statements (moving planes, uniqueness of minimisers, convexity of
the functional) are not available: $\mathcal L_P$ is indefinite and its critical points are not minimisers. O3 gives
a clean statement of the problem and no proof.

### (d) Hypotheses

Force balance is (EL); quasisymmetry is the $\zeta$-independence of the coefficients, including (S); closed orbits are
the periodicity in $\zeta$; the axis is not used; smoothness $C^2$.

### (e) Tests

O3 claims no rigidity, so nothing false follows. Test 8: the field of test 8 satisfies (EL), (V), (S) locally
(Lemma S1 and force balance were verified on it), with non-periodic $\zeta$: its $u$ has radial component
$-A\alpha\ne0$, so no orbit closes. So the autonomous system has solutions
that are not relative equilibria, and periodicity/compactness must be used in G4. Test 9: for a curved target the
cross product and the determinant change and (EL) keeps its form; nothing in O3.1–O3.2 uses flatness except through
the Euclidean group of the target, which is where O3.3 and O4 need it.

## 5. O4 — Noether momenta and the flux moment map on the space of orbits

### (a) Definitions

For a Killing field $\xi=c+\omega\times x$ put $\ell_\xi=B\cdot\xi$ (the six *momenta*) and
$a_\xi=\tfrac12c\times x-\tfrac12|x|^2\omega$, so that $\operatorname{curl}a_\xi=\xi$. For a closed oriented curve $O$,
$$\Sigma_\xi(O)=\oint_Oa_\xi\cdot dx=c\cdot\mathcal A(O)+\omega\cdot\mathcal M(O),\qquad
\mathcal A(O)=\tfrac12\oint_Ox\times dx,\quad \mathcal M(O)=-\tfrac12\oint_O|x|^2\,dx .$$
$\mathcal A$ is the vector area. $\Sigma_\xi(O)$ is the flux of $\xi$ through any surface spanning $O$. Under (H), in the
setting of O3, the *flux moment map* is $\Sigma:Q\to\mathfrak e(3)^*$, $(\psi,\chi)\mapsto\Sigma(\text{orbit }(\psi,\chi))$, on the
orbit space $Q$ with its area form $\rho\,d\psi\wedge d\chi$.

### (b) Properties

**O4.1 (no quasisymmetry needed).** For every equilibrium: $(B\cdot\nabla)B=\nabla P$, so a field line traversed with
velocity $B$ is the path of a unit mass in the potential $-P$, with energy $-p$. For every Killing $\xi$:
$B\cdot\nabla\ell_\xi=\xi\cdot\nabla P$ and $\operatorname{div}(\ell_\xi B-P\xi)=0$. If $p$ is constant on $S_t$, then
$$\oint_{S_t}|B|^2\,\xi\cdot n\,dA=0\qquad\text{for all six Killing fields:}$$
the magnetic pressure exerts no net force and no net torque on a flux surface. If $[u,B]=0$, then
$(B\cdot\nabla)^2u=(\operatorname{Hess}P)\,u$: along each field line $u$ is a Jacobi field of the Newtonian flow.

*Proof.* $(B\cdot\nabla)B=J\times B+\tfrac12\nabla|B|^2$. $B\cdot\nabla(B\cdot\xi)=\xi\cdot\nabla P+B\cdot(\omega\times B)$.
$\operatorname{div}(\ell_\xi B)=B\cdot\nabla\ell_\xi$ and $\operatorname{div}(P\xi)=\xi\cdot\nabla P$. Integrating over the compact
solid $D_t$ with boundary $S_t$, where $B\cdot n=0$: $\oint_{S_t}P\,\xi\cdot n\,dA=0$; and
$\oint_{S_t}\xi\cdot n\,dA=0$. For the Jacobi equation, $(B\cdot\nabla)u=(u\cdot\nabla)B$ and
$(B\cdot\nabla)^2u_i=(B\cdot\nabla u_j)\partial_jB_i+u_jB_k\partial_k\partial_jB_i=u_j\partial_j(B_k\partial_kB_i)=u_j\partial_j\partial_iP$.
$\square$

**O4.2 (the map $\Sigma$).** In the setting of O3:
$$\partial_\chi\Sigma_\xi=2\pi\rho\,\langle\xi\cdot\nabla\psi\rangle,\qquad\partial_\psi\Sigma_\xi=-2\pi\rho\,\langle\xi\cdot\nabla\chi\rangle ,$$
with $\langle\cdot\rangle$ the average over $\zeta$. That is: $\Sigma_\xi/2\pi$ is a Hamiltonian, for the area form
$\rho\,d\psi\wedge d\chi$ of $Q$, of the orbit-averaged projection of $\xi$ to $Q$. If conclusion 2 holds with axis
$o+\mathbb Re$ and the origin is put at $o$, then $\Sigma_\xi=\pi R^2\,(c\cdot e)$ on the orbit of radius $R$: the image of
$\Sigma$ lies on one line.

*Proof.* For a family of closed curves $X(\epsilon,\zeta)$ and a 1-form $a\cdot dx$, integration by parts gives
$\frac{d}{d\epsilon}\oint a\cdot X_\zeta\,d\zeta=\oint(\operatorname{curl}a)\cdot(X_\epsilon\times X_\zeta)\,d\zeta$. With
$X_\chi\times X_\zeta=\rho\nabla\psi$ and $X_\psi\times X_\zeta=-\rho\nabla\chi$ this gives the two formulas. For a circle of
radius $R$ about the axis, $\mathcal A=\pi R^2e$ and $|x|$ is constant on it, so $\mathcal M=0$. $\square$

**O4.3 (balance law on the orbit space).** Under (H), in the setting of O3, for every Killing $\xi$:
$$2\pi\,\partial_\chi\langle\ell_\xi\rangle=\{P,\Sigma_\xi\}.$$
For translations, with the orbit centroid $X_0=\langle X\rangle$: $\langle B\rangle=\rho^{-1}\partial_\chi X_0$ and
$$2\pi\,\partial_\chi\big(\rho^{-1}\partial_\chi X_0\big)=\{P,\mathcal A\},$$
a Newton law for the centroid of the symmetry orbits, driven by the Poisson bracket of the total pressure with the
vector area. For rotations: $2\pi\,\partial_\chi\langle X\times DX\rangle=\{P,\mathcal M\}$.

*Proof.* Average $D\ell_\xi=\xi\cdot\nabla P=P_\psi\,\xi\cdot\nabla\psi+P_\chi\,\xi\cdot\nabla\chi$ over $\zeta$. On the left,
$\langle D\ell_\xi\rangle=\rho^{-1}\partial_\chi\langle\ell_\xi\rangle$ because the $\zeta$-derivative averages to zero and the
coefficients do not depend on $\zeta$. On the right use O4.2. For translations
$\langle DX\rangle=\rho^{-1}\partial_\chi\langle X\rangle+B^\zeta\langle X_\zeta\rangle$, and $\langle X_\zeta\rangle=0$ **because the
orbit closes in space**. $\square$

Integrated over the circle of orbits of one torus, O4.3 returns the surface identity of O4.1 (so nothing new
globally): $\oint\{P,\Sigma_\xi\}\,d\chi=\frac{d}{d\psi}\oint P\,\partial_\chi\Sigma_\xi\,d\chi$ and
$\oint P\,\partial_\chi\Sigma_\xi\,d\chi=\oint_{S}P\,\xi\cdot n\,dA$.

### (c) Rigidity; gaps

Rigidity says that the orbits are coaxial round circles, equivalently (given O5.3 below) that $\Sigma$ has the form
$\pi R^2(c\cdot e)$. **Gap G5:** show from O4.3 and the equations of O3 that the image of $\Sigma$ lies on one line
(so that $\mathcal A$ keeps a fixed direction). I have the six balance laws but no argument: they are six scalar equations
linear in the averaged momenta, with $P$ an unknown function, and they are satisfied by any solution of O3.1,
including non-rigid local ones wherever orbits close. The converse "rank one implies rotation" is not proved either.

### (d) Hypotheses

Force balance: the Newtonian form. Quasisymmetry: $P$ is constant on orbits and the averaging commutes with $D$.
Closed orbits in space: $\Sigma$ is defined only for closed curves, and $\langle X_\zeta\rangle=0$. This is the one place
where closure in space, as opposed to periodicity of intrinsic data, enters in an elementary way (compare test 11).
Axis: not used. Smoothness: $C^2$.

### (e) Tests

Noether and Jacobi identities were verified on the field of test 8, on the pair of O1.5(2) and on a Solov'ev
equilibrium (`check_identities.py`). O4 claims no rigidity. Tests 1–3: the surface identity of O4.1 holds on every
flux surface of every equilibrium and constrains nothing about symmetry. Test 9: Killing fields of the flat metric
are used throughout; for a curved metric the momenta do not exist. Test 11: consistent, closure in space is used.

## 6. O5 — The surface of orbits in loop space; Wirtinger and Hurwitz deficits; the axis criterion

### (a) Definitions

Let $\mathcal K$ be the space of smooth immersed closed oriented curves in $\mathbb R^3$ up to reparametrisation; a
tangent vector at $O$ is a normal vector field along $O$. On $\mathcal K$ there are the Marsden–Weinstein 2-form, a
metric and an almost complex structure:
$$\omega_O(v,w)=\oint_O\Omega(\dot\gamma,v,w)\,d\tau,\qquad G_O(v,w)=\oint_O\langle v,w\rangle\,ds,\qquad\mathcal Jv=\hat t\times v,$$
with $\omega(v,w)=G(\mathcal Jv,w)$ and $G(\mathcal Jv,\mathcal Jw)=G(v,w)$. Under (H), in the setting of O3, the *orbit
surface* is the image of $Q\to\mathcal K$; its tangent plane at an orbit is spanned by the normal parts
$X_\psi^\perp,X_\chi^\perp$ of $X_\psi,X_\chi$. Define on $Q$
$$G_{ab}=\oint\langle X_a^\perp,X_b^\perp\rangle\,|u|\,d\zeta\ \ (a,b\in\{\psi,\chi\}),\qquad
W=\sqrt{\det G}-2\pi\rho\quad\text{(Wirtinger deficit)},$$
$$\delta=\oint|u|^2\,d\zeta-2\,|\mathcal A|\quad\text{(Hurwitz deficit of the orbit)} .$$

### (b) Properties

**O5.1.** The pull-back of $\omega$ to $Q$ is $2\pi\rho\,d\psi\wedge d\chi$, and its integral over a set of orbits is the
Euclidean volume they sweep. The Euclidean group acts on $\mathcal K$ preserving $\omega,G,\mathcal J$, and
$d\Sigma_\xi=\omega(\xi^\perp,\cdot)$: the map $\Sigma$ of O4 is the restriction to $Q$ of the moment map of $\mathcal K$.

*Proof.* $\omega(X_\psi^\perp,X_\chi^\perp)=\oint\det(X_\zeta,X_\psi,X_\chi)\,d\zeta=2\pi\rho$, and
$\int\rho\,d\psi\,d\chi\,d\zeta$ is the volume. By the variation formula in the proof of O4.2,
$d\Sigma_\xi(v)=\oint\xi\cdot(v\times X_\zeta)\,d\zeta=\oint\Omega(X_\zeta,\xi,v)\,d\zeta$. $\square$

**O5.2 (Wirtinger criterion).** $W\ge0$. At an orbit, $W=0$ iff the tangent plane of the orbit surface is
$\mathcal J$-invariant, iff $h$ restricted to $u^\perp$ is a multiple of $g$ restricted to $u^\perp$ along the orbit. If
moreover $C=u\cdot B\ne0$ along the orbit, this holds iff $h=0$ along the orbit. Consequently, on a union of orbits
with $C\ne0$:
$$u\ \text{is Killing}\iff W\equiv0\iff\text{the orbit surface is a }\mathcal J\text{-holomorphic curve}\iff
\operatorname{Area}_G(\text{orbit surface})=\text{Euclidean volume swept},$$
and in general $\operatorname{Area}_G\ge$ volume.

*Proof.* For $v,w$ in a real inner-product space with compatible complex structure,
$G(\mathcal Jv,w)^2\le|v|^2|w|^2-G(v,w)^2$, because $\mathcal Jv\perp v$ and $|\mathcal Jv|=|v|$; equality holds iff the
part of $w$ orthogonal to $v$ is a multiple of $\mathcal Jv$, i.e. iff $\operatorname{span}(v,w)$ is $\mathcal J$-invariant.
With $v=X_\psi^\perp$, $w=X_\chi^\perp$ this is $(2\pi\rho)^2\le\det G$. The fields $X_\psi,X_\chi$ commute with $X_\zeta=u$,
so modulo $u$ they form a frame of the normal bundle $TW/\langle u\rangle\cong u^\perp$ that is invariant under the
flow. $\mathcal J$-invariance of their span over $\mathbb R$ says that the matrix of the rotation by $90^\circ$ of
$u^\perp$ in this frame does not depend on $\zeta$, i.e. that the flow preserves the conformal structure of $u^\perp$.
For flow-invariant $v,w$, $u\big(g(v^\perp,w^\perp)\big)=h(v^\perp,w^\perp)$ (expand
$v^\perp=v-g(v,u)u/|u|^2$ and use $L_ug=h$, $L_uu=0$), so the conformal structure is preserved iff
$h|_{u^\perp}=\mu\,g|_{u^\perp}$. If $C\ne0$ then $\hat b\notin u^\perp$. Take a unit $v_0\perp u,B$ and
$v_1\in u^\perp$ orthogonal to $v_0$; $v_1=\cos\vartheta\,\hat b+\sin\vartheta\,\hat b\times v_0$ with $\sin\vartheta\ne0$ (if
$u\parallel B$, then $u^\perp=B^\perp$ and trace-freeness gives $\mu=0$, $h=0$ directly). Since $h\hat b=0$ and $h$ is
trace-free on $B^\perp$: $h(v_1,v_1)=-\sin^2\vartheta\,h(v_0,v_0)$. So $\mu=h(v_0,v_0)=h(v_1,v_1)$ forces $\mu=0$, and
$0=h(v_0,v_1)=\sin\vartheta\,h(v_0,\hat b\times v_0)$; hence $h=0$. The last equivalence is the integrated form of
$W\ge0$. $\square$

The condition $C\ne0$ is needed: for the pair of O1.5(2), $u=f(R)e_z$, $C=0$, $h=f'(e_Re_z+e_ze_R)$ vanishes on
$u^\perp$ and $u$ is not Killing.

**O5.3 (Hurwitz).** $\delta\ge0$, with equality iff the orbit is a round circle traversed once with constant speed.
If $\delta=0$ on all orbits of an open set, then $u(|u|^2)=0$ there, which is the identity of test 12.

*Proof.* With $X_0$ the mean of $X$ over $\zeta$ and $e$ a unit vector,
$e\cdot\mathcal A=\tfrac12\oint\det(e,X-X_0,X_\zeta)\,d\zeta\le\tfrac12\|X-X_0\|\,\|X_\zeta\|\le\tfrac12\|X_\zeta\|^2$ in $L^2(0,2\pi)$,
the last by Wirtinger's inequality for the mean-zero periodic function $X-X_0$. Equality forces $X-X_0$ to contain
only the harmonics $\pm1$ and $X_\zeta$ to be orthogonal to $X-X_0$ of the same length: a round circle with $\zeta$
proportional to arclength. Then $|u|=|X_\zeta|$ is constant on each orbit. $\square$

**O5.4 (the axis criterion).** Assume (H) with $u$ extending to a $C^1$ field on $U$ and $C_0:=u\cdot B|_\Gamma\ne0$,
and $p$ constant on the flux surfaces near $\Gamma$. Then $C_0$ and $|B|=B_0$ are constant on $\Gamma$, $u=(C_0/B_0^2)B$
there, the length of $\Gamma$ is $L=2\pi|C_0|/(mB_0)$ for an integer $m\ge1$ (the number of times a $u$-orbit runs
around $\Gamma$ in time $2\pi$), $\nabla p=0$ on $\Gamma$, and the curvature of $\Gamma$ is $\kappa=|\nabla P|/B_0^2=|\nabla|B||/B_0$.
Moreover
$$\Gamma\ \text{is a round circle}\iff\oint_\Gamma\kappa^2\,ds\le\frac{4\pi^2}{L}\ \Longleftarrow\ \kappa\le\frac{2\pi}{L}\ \text{on }\Gamma
\iff|C_0|\,|\nabla P|\le m\,B_0^3\ \text{on }\Gamma .$$

*Proof.* The flow maps each $S_t$ to itself and hence $\Gamma$ to itself (argument of Lemma S2), so $u=cB$ on
$\Gamma$. $B\cdot\nabla C=0$ on $V$ and by continuity on $\Gamma$, so $C$ is constant on $\Gamma$; $u\cdot\nabla|B|=0$ gives
$c\,B\cdot\nabla|B|=0$, and $c=C_0/|B|^2\ne0$, so $|B|$ is constant on $\Gamma$. The orbit through a point of $\Gamma$ is
$\Gamma$, with speed $|C_0|/B_0$ and a period $2\pi/m$. A smooth function on a disc transverse to $\Gamma$ that is
constant on closed curves surrounding the centre and shrinking to it has zero gradient at the centre; so
$\nabla p=0$ on $\Gamma$ and $\nabla P=B_0\nabla|B|$ there. With $|B|$ constant along $\Gamma$,
$(B\cdot\nabla)B=B_0^2\kappa\,\hat n=\nabla P$. By Cauchy–Schwarz and Fenchel's theorem,
$\oint\kappa^2ds\ge(\oint\kappa\,ds)^2/L\ge4\pi^2/L$, with equality iff $\kappa$ is constant and the total curvature is
$2\pi$, i.e. iff $\Gamma$ is a plane convex curve of constant curvature. $\square$

(The hypotheses "$u$ extends", "$C_0\ne0$" and the value $m=1$ are proved in O9.10 under assumption (A) on the
label.) Equivalently, with $\zeta$ as parameter on $\Gamma$ (case $m=1$): $\Gamma$ is a round circle iff
$\oint|(u\cdot\nabla)u|^2d\zeta\le\oint|u|^2d\zeta$ (Wirtinger for $X_\zeta$, which has mean zero because $\Gamma$ closes in space;
equality leaves only the harmonics $\pm1$, an ellipse, and the constant speed $|u|=|C_0|/B_0$ on $\Gamma$ makes it a circle).

### (c) Rigidity; gaps

Each criterion asks for an inequality opposite to the one that holds for free:
**Gap G6:** $\operatorname{Area}_G\le$ volume, or $\delta\le0$, or $\kappa\le2\pi/L$. I found no source for a reverse
inequality. A reverse inequality would have to come from force balance (the only place where $P$, hence $\kappa$,
is tied to $u$); the natural candidate, comparing $|\nabla P|$ on the axis with $B_0^3/|C_0|$ through a maximum
principle for $P$ on the solid torus, fails because $\Delta P=\partial_iB_j\partial_jB_i=\tfrac14|L_Bg|^2-\tfrac12|J|^2$ has no
sign (in vacuum it is $\ge0$).

### (d) Hypotheses

Force balance: only in O5.4 ($\kappa=|\nabla P|/B_0^2$, $\nabla p=0$ on $\Gamma$). Quasisymmetry down to the axis: O5.4 needs
$u$ up to $\Gamma$. Closed orbits and closed axis **in space**: essential in all three (the mean of $X_\zeta$ vanishes;
Fenchel's theorem); for curves that are only periodic in their intrinsic data none of the criteria is available,
in agreement with test 11. Smoothness: $C^2$.

### (e) Tests

No rigidity is claimed, only equivalences, so nothing false is proved. Test 10: O5.4 is an equivalence for the
actual closed axis, not a consequence of finite-order equations; a formal third-order solution on a non-planar
closed curve has $\oint\kappa^2ds>4\pi^2/L$ and violates nothing. Test 11: closure in space is used. Test 12: O5.3 ends
in the identity of test 12 and does not prove it. Tests 1–3: per-orbit and per-axis quantities; a single torus gives
no orbit surface. The algebra of O5.2 was checked by hand on the pair of O1.5(2) (the exceptional case $C=0$).

## 7. O6 — Axis jets and the shape loop

### (a) Definitions

Assume (H) with $u$ extending smoothly to $U$ and $C_0\ne0$ (notation of O5.4; proved under assumption (A) in O9.10). The *axis jets* are $h|_\Gamma$ and
$\nabla h|_\Gamma$. Let $\gamma(\tau)$ be the $u$-orbit in $\Gamma$, $N_\tau=T_{\gamma(\tau)}\mathbb R^3/\langle u\rangle\cong B^\perp$ the normal
plane with its Euclidean inner product $g_\tau$. $D\Phi_\tau$ maps $u$ to $u$ and induces $N_0\to N_\tau$. The *shape loop*
is
$$m(\tau)=(D\Phi_\tau)^*g_\tau ,$$
a closed curve in the space $\mathbb H(N_0)$ of inner products on the plane $N_0$ with a fixed area form (a copy of
the hyperbolic plane).

### (b) Properties

**O6.1 (two jets of $h$ on the axis give the circle).** If $h=0$ and $\nabla h=0$ at every point of $\Gamma$, then
$\Gamma$ is a round circle.

*Proof.* For every vector field, $\partial_k\partial_ju_i=\tfrac12(\partial_kh_{ij}+\partial_jh_{ik}-\partial_ih_{jk})$. So
$\nabla\nabla u=0$ on $\Gamma$ and $\frac{d}{d\tau}\big(\partial_ju_i(\gamma(\tau))\big)=u_k\partial_k\partial_ju_i=0$: the matrix
$\nabla u$ is constant along $\Gamma$, and antisymmetric because $h=0$ there. Hence $\ddot\gamma=\frac{d}{d\tau}u(\gamma)=\omega\times\dot\gamma$
with a constant vector $\omega$, so $\gamma$ is a straight line, a helix or a circle; it is closed and $\dot\gamma\ne0$,
so it is a circle. $\square$

**O6.2 (shape loop).** (i) All $m(\tau)$ have the same area form, so $m$ is a loop in $\mathbb H(N_0)$, and
$\dot m(\tau)=(D\Phi_\tau)^*(h|_{N_\tau})$; thus $h|_\Gamma=0$ iff $m$ is constant. (ii) With the fixed covector
$\nu=d|B|\,|_{N_0}$: $\ \kappa(\gamma(\tau))\,B_0=|\nu|_{m(\tau)}$. The curvature of the axis is the length of a fixed covector
measured in the moving shape.

*Proof.* (i) The flow preserves $\Omega$ and $u$, hence the area form $i_u\Omega$ of $N$; the Euclidean area form of
$N_\tau\cong u^\perp$ is $i_u\Omega/|u|$ and $|u|$ is constant on $\Gamma$. $\frac{d}{d\tau}\Phi_\tau^*g=\Phi_\tau^*h$, and on $\Gamma$
$u\parallel B$, so $h$ descends to $N$. (ii) $u(|B|)=0$ gives $d|B|_{\gamma(\tau)}\circ D\Phi_\tau=d|B|_{\gamma(0)}$, and $d|B|(u)=0$,
so the norm of $d|B|$ at $\gamma(\tau)$ is $|\nu|_{m(\tau)}$; by O5.4, $\kappa B_0=|\nabla|B||$. $\square$

**O6.3 (the shape loop in the Frenet frame: a curve in the upper half-plane).** Assume (H) with $u$ extending to a
$C^1$ field on $U$, $u\ne0$ on $\Gamma$ and $\Gamma$ an orbit of least period $2\pi$ (all proved in O9.10 under assumption (A) there);
replace $u$ by $-u$ if necessary so that $u=w\,\hat t$ on $\Gamma$ with $w=L/2\pi>0$, $\hat t=B/|B|$. Let $l$ be the arclength of $\Gamma$, $\kappa>0$ its
curvature (O9.10(3)), $\tau_F$ its torsion, $(\hat t,\hat n,\hat b)$ its Frenet frame, and $A=\nabla u|_\Gamma$ ($Av=\nabla_vu$). Then:

1. In the Frenet basis, with entries $e_i\cdot Ae_j$ and **one** undetermined function $a(l)=w^{-1}\,\hat b\cdot A\hat n$,
   $$A=w\begin{pmatrix}0&-\kappa&0\\ \kappa&-\kappa'/\kappa&-\tau_F\\ 0&a&\kappa'/\kappa\end{pmatrix},\qquad
   h|_\Gamma=w\begin{pmatrix}0&0&0\\0&-2\kappa'/\kappa&a-\tau_F\\0&a-\tau_F&2\kappa'/\kappa\end{pmatrix}.$$
   So $h|_\Gamma=0$ if and only if $\kappa$ is constant and $a=\tau_F$.
2. Write a vector transported by the linearised flow as $V=v_t\hat t+v_n\hat n+v_b\hat b$ along $\Gamma$ and put $\xi=\kappa\,v_n$, $\eta=v_b/\kappa$,
   $\theta=(a-\tau_F)/\kappa^2$, $\Theta(l)=\int_0^l\theta$. Then $v_t$ and $\xi$ are constant and $\eta(l)=\eta(0)+\Theta(l)\,\xi$: *in the rescaled Frenet frame the
   linearised symmetry flow is a shear along the binormal.* Periodicity of the flow gives $\oint_\Gamma(a-\tau_F)\,\kappa^{-2}\,dl=0$.
3. In the coordinates $(\xi,\eta)$ on $N_0$ the shape loop of O6.2 is $m(l)=\kappa(l)^{-2}\xi^2+\kappa(l)^2(\eta+\Theta(l)\xi)^2$, i.e. the point
   $$z(l)=\Theta(l)+\frac{i}{\kappa(l)^2}$$
   of the upper half-plane (the form $|\eta+z\xi|^2/\operatorname{Im}z$ corresponds to $z$). Its hyperbolic speed is
   $|z'|/\operatorname{Im}z=\sqrt{(a-\tau_F)^2+4\kappa'^2/\kappa^2}=|h|/(\sqrt2\,w)$.
4. *(Under assumption (A) of O9.10, with $u=(C(s)B+D(s)\nabla s\times B)/|B|^2$.)* Let $H$ be the Hessian of the label on the
   normal planes of $\Gamma$, $D_0=D(0)$, and $j=J\cdot\hat t$ on $\Gamma$. The linearised flow preserves $H$: in the coordinates $(\xi,\eta)$ of
   part 2, $H$ at $l$ is the fixed form $H_0=\alpha_0\xi^2+2\beta_0\xi\eta+\gamma_0\eta^2$ evaluated at $(\xi,\eta-\Theta(l)\xi)$. Moreover
   $$w\,(a+\tau_F)=\frac{w\,j}{B_0}-\frac{D_0}{B_0}\operatorname{tr}H,\qquad\text{i.e.}\qquad
   \Theta'=-\frac{D_0}{wB_0}\Big[\gamma_0\Theta^2-2\beta_0\Theta+\alpha_0+\frac{\gamma_0}{\kappa^4}\Big]+\frac1{\kappa^2}\Big(\frac{j}{B_0}-2\tau_F\Big),$$
   a Riccati equation for the accumulated shear, to be solved with $\Theta(0)=\Theta(L)=0$.

*Proof.* (1) $A\hat t=\nabla_{\hat t}u=\frac{d}{dl}(w\hat t)=w\kappa\hat n$. (H3) holds on $\Gamma$ by continuity: $(A+A^{\mathsf T})\hat t=0$, so $\hat t\cdot Av=-w\kappa\,\hat n\cdot v$. The
trace of $A$ is $\operatorname{div}u=0$ and $\hat t\cdot A\hat t=0$. Differentiating $u\cdot\nabla|B|=0$ gives $A^{\mathsf T}\nabla|B|+(u\cdot\nabla)\nabla|B|=0$; on $\Gamma$, $\nabla|B|=B_0\kappa\hat n$
(O9.10(3)) and $(u\cdot\nabla)=w\,d/dl$, so $\kappa A^{\mathsf T}\hat n=-w\,(\kappa'\hat n-\kappa^2\hat t+\kappa\tau_F\hat b)$ by the Frenet equations: the $\hat n$ and $\hat b$ components give
$\hat n\cdot A\hat n=-w\kappa'/\kappa$ and $\hat n\cdot A\hat b=-w\tau_F$ (the $\hat t$ component repeats $\hat n\cdot A\hat t=w\kappa$). The remaining entry $\hat b\cdot A\hat b$ follows from the
trace, and $\hat b\cdot A\hat t=0$. (2) $V(\tau)=d\Phi_\tau V_0$ solves $w\,dV/dl=AV$. With the Frenet equations the three components are
$v_t'=0$, $v_n'=-(\kappa'/\kappa)v_n$, $v_b'+\tau_Fv_n=a\,v_n+(\kappa'/\kappa)v_b$, i.e. $(\kappa v_n)'=0$ and $(v_b/\kappa)'=\theta\,\kappa v_n$. $\Phi_{2\pi}=\mathrm{id}$ gives $\Theta(L)=0$.
(3) $v_n^2+v_b^2=\xi^2/\kappa^2+\kappa^2\eta^2$, evaluated on the transported vector. The speed: $z'=\theta-2i\kappa'/\kappa^3$ and $\operatorname{Im}z=\kappa^{-2}$;
$|h|^2=2w^2\big(4\kappa'^2/\kappa^2+(a-\tau_F)^2\big)$.
(4) $s\circ\Phi_\tau=s$ and $ds=0$ on $\Gamma$ give $H_{\Phi_\tau(x_0)}(d\Phi_\tau v,d\Phi_\tau v)=H_{x_0}(v,v)$, which is the first statement by part 2.
Differentiating the formula for $u$ at a point of $\Gamma$ (where $\nabla s=0$) in a normal direction $v$:
$\nabla_vu=C_0\big(\nabla_vB/B_0^2-2B\,(v\cdot\nabla|B|)/B_0^3\big)+D_0\,(Hv)\times B/B_0^2$, and $C_0/B_0^2=w/B_0$. On the normal plane, in the basis $(\hat n,\hat b)$,
$x\times\hat t=x_b\hat n-x_n\hat b$. Take the antisymmetric part $M_{bn}-M_{nb}$ of the normal blocks: for $A$ it is $w(a+\tau_F)$ by part 1; for
$\nabla B$ it is $\partial_nB_b-\partial_bB_n=J\cdot\hat t$; for $v\mapsto(Hv)\times\hat t$ it is $-H_{nn}-H_{bb}$. This is the first formula. For the second insert
$a=\tau_F+\kappa^2\Theta'$ and $H_{nn}=\kappa^2(\alpha_0-2\beta_0\Theta+\gamma_0\Theta^2)$, $H_{bb}=\gamma_0/\kappa^2$ (from $\xi=\kappa v_n$, $\eta=v_b/\kappa$). $\square$

*Comments.* (a) This makes O6.2 explicit: the height of the shape loop in the half-plane is the squared radius
of curvature of the axis, and its horizontal coordinate is the accumulated shear. G7 at order zero ($h|_\Gamma=0$)
says that the loop is a point. Conclusion 1 in this picture (O5.4 restated): $\Gamma$ is a circle if and only if
$\kappa\equiv2\pi/L=1/w$, i.e. the loop lies on the horocycle $\{\operatorname{Im}z=w^2\}$; and by Fenchel's inequality
($\oint(\operatorname{Im}z)^{-1/2}dl=\oint\kappa\,dl\ge2\pi$) this holds as soon as the loop stays in the horoball $\{\operatorname{Im}z\ge w^2\}$. So a proof of
conclusion 1 needs a lower bound for the height of the shape loop; the only general information here is
the opposite average bound. (b) Parts 3 and 4 show again that first-order data force nothing: for a closed curve
with $\kappa>0$, part 4 is one Riccati equation with periodic coefficients for $\Theta$, with the constants $D_0/(wB_0)$, $j/B_0$ and
$H_0$, and nothing in parts 1–4 restricts the curve further. The equation has the structure of the equation for
$\sigma$ in the first-order near-axis theory (a constant times $1+\sigma^2+\bar\eta^4/\kappa^4$, plus a term (current density minus twice the
torsion)$/\kappa^2$), which I quote from memory and did not compare coefficient by coefficient; here it is the
antisymmetric part of the single relation "$\nabla u$ = $\nabla B$ plus a rotation of the flux-surface ellipse". On $\Gamma$,
$j=J\cdot B/B_0$ is constant, because $J\cdot B=-C'|B|^2-\tilde p'C$ (O9.7, comment (c)) and $|B|$ is constant there. This is a
first-order near-axis statement in invariant form, recorded as a check of O6 against the known theory, not as a
method. (c) The
algebra of parts 1–4 (from the premises $u=w\hat t$, $h\hat t=0$, $\operatorname{div}u=0$, $L_u\,d|B|=0$, $\nabla|B|=B_0\kappa\hat n$ on $\Gamma$, which are
proved by hand) and the second and the fourth of the following examples are machine-checked (`check_axis_frame.py`,
§13; the first is the case $v=0$ of the second). Consistency checks: for a rotation about the axis of a circle, $A=w\kappa\,\hat b\times$, so
$a=0=\tau_F$, $\kappa'=0$, $h=0$; for a screw motion $u=\omega e_z\times x+v\,e_z$ along a helix of radius $R$ ($w^2=\omega^2R^2+v^2$),
$\hat b\cdot A\hat n=v\omega/w$, so $a=v\omega/w^2$, which is the torsion of the helix, and again $h=0$. Part 4, first formula, for
an axisymmetric equilibrium ($u=Re_\varphi$, $a=\tau_F=0$, $w=R_0$): it reads $j=D_0\operatorname{tr}H/R_0$, which is the Grad–Shafranov
relation $J_\varphi=\Delta^*\psi/R$ on the axis, with $\psi=\int D\,ds$, $B\times u=\nabla\psi$ and $\Delta^*\psi=\Delta\psi=D_0\operatorname{tr}H$ where $\nabla\psi=0$ (sign checked). Part 1 with $h\ne0$: for
$B=e_\varphi/R$ and the non-Killing symmetry of the data $u=Re_\varphi+f(R)e_z$ with $f(R_0)=0$ (O1.5), on the circle $R=R_0$
($\hat t=e_\varphi$, $\hat n=-e_R$, $\hat b=e_z$, $w=R_0$, $\kappa=1/R_0$, $\tau_F=0$): $A\hat n=-e_\varphi-f'(R_0)e_z$, so $a=-f'(R_0)/R_0$ and
$w(a-\tau_F)=-f'(R_0)=h(\hat n,\hat b)$, as computed directly from $h=f'(dR\otimes dz+dz\otimes dR)$; the shear $\Theta=-f'(R_0)R_0\,l$ is not
periodic unless $f'(R_0)=0$, in agreement with the orbits being helices on the cylinders $R=$ const.
(d) *An integral form (under (A)).* Since $\Theta'\kappa^2=a-\tau_F$ is $x'/y$ for $z=x+iy$, and $\oint dx/y$ over a closed curve in the upper
half-plane is the hyperbolic area $\mathcal A$ that it encloses (counted with winding number; $d(dx/y)=dx\wedge dy/y^2$), the first
formula of part 4 integrates to
$$\oint_\Gamma\Big(2\tau_F+\frac{D_0}{wB_0}\operatorname{tr}H\Big)\,dl=\frac{j\,L}{B_0}-\mathcal A(z).$$
The total torsion of the axis, the current density on the axis, the mean trace of the label's Hessian (the
elongation of the flux tubes, weighted by $D_0$, which measures the departure of the field lines from the orbits
of $u$) and the hyperbolic area enclosed by the shape loop are tied by one identity; for a rigid field $\mathcal A=0$ and
$\tau_F=0$. It is a first-order identity and forces nothing by itself (hand derivation from part 4).

### (c) Rigidity; gaps

**Gap G7:** prove $h|_\Gamma=0$ and $\nabla h|_\Gamma=0$. O6.1 would then give conclusion 1 (not conclusion 2). By O6.3 the first
half, $h|_\Gamma=0$, says: the curvature of the axis is constant and the one free entry $a$ of $\nabla u|_\Gamma$ equals the torsion;
equivalently the explicit loop $z(l)=\Theta(l)+i\kappa(l)^{-2}$ in the upper half-plane is a point. These jets
involve $u$ to second order in the distance from the axis. Combined with test 10, O6.1 gives a constraint on any
proof: on the non-planar closed curves of test 10 the formal solutions through third order must have $h\ne0$ or
$\nabla h\ne0$ on the axis; so G7 cannot be closed with the equations through third order, and a geometric argument
for G7 must contain information equivalent to fourth order or be global.

### (d) Hypotheses

Quasisymmetry down to the axis is the essential input ($u$ and its jets on $\Gamma$). Closed axis: last step of O6.1.
Force balance: only O6.2(ii). Smoothness: $C^3$ at the axis; smoothness of $u$ at the axis is assumed, not proved
(part of G0).

### (e) Tests

Test 10: the shape loop is a first-order object and forces nothing; I do **not** claim that $m$ is constant.
Had I claimed that first-order data force constant shape, test 10 would refute it (constant $m$ gives constant
curvature by (ii)). O6.1 is a conditional statement. Test 11: the last step of O6.1 uses closure in space; a helix
satisfies everything else. Test 4: O6 concerns only the axis.

## 8. O7 — The Boozer net on one flux surface

### (a) Definitions

Let $S=S_t$ be a flux surface with Boozer angles $X$ as in the brief, $\beta=b_\theta d\theta+b_\phi d\phi$,
$\gamma=c_\theta d\theta+c_\phi d\phi$ on $S$, $b=|B|$, $\sigma=|\nabla s|$. The *Boozer net* is the pair of foliations
$\ker\beta$, $\ker\gamma$ of $S$; the *Boozer coframe* is $\theta^1=\beta/b$, $\theta^2=\sigma\gamma/b$. If the field is
quasisymmetric on $S$ with $(M,N,b)$, put $u_S=X_*(N\partial_\theta+M\partial_\phi)$.

### (b) Properties

**O7.1.** (i) $\theta^1,\theta^2$ is an orthonormal coframe of the induced metric: $g_S=\dfrac{\beta^2}{b^2}+\dfrac{\sigma^2\gamma^2}{b^2}$.
The Boozer net is an orthogonal net; its first family consists of the field lines' orthogonal trajectories, its
second of the field lines. (ii) $\Delta_0:=b_\theta c_\phi-b_\phi c_\theta\ne0$ and in the chart
$B=|B|^2\,(c_\phi\partial_\theta-c_\theta\partial_\phi)/\Delta_0$: the field is $|B|^2$ times a constant vector field. (iii) If the
field is quasisymmetric on $S$: $u_S$ has closed orbits of period $2\pi$, $u_S(b)=0$, $L_{u_S}\beta=L_{u_S}\gamma=0$ on $S$,
$[u_S,B]=0$ on $S$, and
$$L_{u_S}g_S=2\,u_S(\log\sigma)\ \theta^2\otimes\theta^2 .$$
So $u_S$ is a Killing field of the surface iff $u_S(|\nabla s|)=0$, and it is the restriction of a Euclidean
Killing field preserving $S$ iff in addition $L_{u_S}\mathrm{II}=0$ for the second fundamental form.
(iv) With $e_1=\hat b$, $e_2$ the dual frame, $a=e_2(\log b)$, $c=e_1\log(\sigma/b)$: the geodesic curvature of the
field lines is $a$, the surface divergence of $\hat b$ is $c$, and the Gauss curvature is
$$K=e_2(a)-e_1(c)-a^2-c^2 .$$

*Proof.* (i) On $S$, $\beta(v)=B\cdot v$ and $\gamma(v)=\sigma^{-2}(\nabla s\times B)\cdot v$. The vectors $B$ and
$\nabla s\times B$ are tangent to $S$, orthogonal, of lengths $b$ and $\sigma b$. So $\theta^1(v)=\hat b\cdot v$ and
$\theta^2(v)=e_2\cdot v$ with $e_2=(\nabla s\times B)/(\sigma b)$. (ii) $\beta\wedge\gamma\ne0$ by (i). $B$ satisfies
$\beta(B)=b^2$, $\gamma(B)=0$; solve the $2\times2$ system. (iii) $N\partial_\theta+M\partial_\phi$ annihilates $M\theta-N\phi$, has
constant coefficients (so it preserves $\beta,\gamma$ and commutes with $B=b^2k$ because $u_S(b)=0$), and its orbits close
at time $2\pi$ since $M,N$ are coprime. Then $L_{u_S}g_S=u_S(\sigma^2)\gamma^2/b^2$. The last statement is the
fundamental theorem of surfaces: a one-parameter group of isometries of $S$ preserving $\mathrm{II}$ is induced by
rigid motions. (iv) $d\beta=d\gamma=0$ on $S$, so $d\theta^1=-d\log b\wedge\theta^1=a\,\theta^1\wedge\theta^2$ and
$d\theta^2=d\log(\sigma/b)\wedge\theta^2=c\,\theta^1\wedge\theta^2$. The connection form with $d\theta^1=-\omega_{12}\wedge\theta^2$,
$d\theta^2=\omega_{12}\wedge\theta^1$ is $\omega_{12}=-a\theta^1-c\theta^2$, and $K\,\theta^1\wedge\theta^2=d\omega_{12}$ gives the formula;
$\nabla_{e_1}e_1=-\omega_{12}(e_1)e_2=a\,e_2$, and $\operatorname{div}_Se_1=c$ from $d\theta^2=c\,\theta^1\wedge\theta^2$. $\square$

**O7.2 (link with O2).** Under (H) with $u|_S=u_S$: $u_S(\log\sigma)=u(\log|\nabla\psi|)=-\tfrac12\lambda_1$ in the notation of
O2.2(3). So the only part of the surface metric that quasisymmetry does not control is the function whose
$u$-derivative is the component $\lambda_1$ of $h$, and "$u_S$ preserves the area of every torus" is $\lambda_1=0$: the
identity of test 12.

### (c) Rigidity; gaps

**Gap G8:** $u_S(|\nabla s|)=0$ and $L_{u_S}\mathrm{II}=0$ on every surface. $|\nabla s|$ is the inverse distance between
neighbouring flux surfaces: it is not an intrinsic quantity of one surface, and by tests 1–3 no argument on a
single surface can give it. What O7 contributes is the exact division: everything intrinsic to the pair
$(\beta,\gamma)$ is already symmetric; the two missing items are $\sigma$ and $\mathrm{II}$.

### (d) Hypotheses

Force balance is not used in O7.1 (only the definition of Boozer angles). Quasisymmetry is used on one surface.
Axis, closedness: not used. Smoothness: $C^2$.

### (e) Tests

Tests 1–3: on the single quasisymmetric torus of those examples O7.1 gives $u_S$ with all the listed properties and
no symmetry of the field; O7 claims none. In test 1 ($\iota=0$, helicity $(1,0)$), (ii) gives $B\parallel\partial_\phi=u_S$,
in agreement with the brief's remark that the symmetry-field form degenerates there. The metric formula, the
curvature formula and the two statements of (iv) were checked numerically to 40 digits on a Solov'ev surface and
on a pressure surface of the test-8 field (`check_surface.py`), using in place of Boozer angles the coframe
$\beta/b$, $\sigma\gamma/b$ directly.

## 9. O8 — The shape-loop field, the symmetrised completion and the dispersion

This extends the shape loop of O6 from the axis to every point and repairs the averaged metric of N1 below.

### (a) Definitions

Assume (H). For $x\in V$ let $\mathbb H_x$ be the set of inner products on the plane $\ker\beta_x=B(x)^\perp$ whose area
form is the Euclidean one, with the Riemannian metric $\langle k,k'\rangle_m=\tfrac12\operatorname{tr}(m^{-1}k\,m^{-1}k')$ on
its tangent vectors $k$ (symmetric forms with $\operatorname{tr}_mk=0$). $\mathbb H_x$ is a hyperbolic plane (complete,
simply connected, constant negative curvature); linear maps of planes that preserve the area forms act on it by
isometries. Define

- the *shape loop at $x$*: $m_x(\tau)=(\Phi_\tau^*g)\big|_{\ker\beta_x}$, $\tau\in\mathbb R/2\pi\mathbb Z$;
- the *mean shape* $\bar m_x$: the barycentre of the loop, i.e. the unique minimiser of
  $m\mapsto\int_0^{2\pi}d(m,m_x(\tau))^2d\tau$ on $\mathbb H_x$;
- the *symmetrised completion* $\bar g=\beta\otimes\beta/|B|^2+\bar m\circ\pi$ ($\pi$ the orthogonal projection onto
  $B^\perp$);
- the *dispersion* $\mathcal E(x)=\frac1{2\pi}\int_0^{2\pi}d(\bar m_x,m_x(\tau))^2\,d\tau$.

### (b) Properties

**O8.1.** (i) $m_x(\tau)\in\mathbb H_x$, the loop is closed, and its speed is
$|\dot m_x(\tau)|=\tfrac1{\sqrt2}|h|(\Phi_\tau x)=|\mu|(\Phi_\tau x)$. (ii) $\bar m_x$ exists, is unique and depends smoothly on
$x$. (iii) $\bar g$ is a completion of the Euclidean data of $B$: it has the Euclidean volume form,
$\bar g(B,\cdot)=B^\flat$, $|B|_{\bar g}=|B|$, the same current vector field $J$, and $(B,p)$ is an equilibrium for
$\bar g$. (iv) $u$ is a Killing field of $\bar g$. (v) $\mathcal E\ge0$ is $u$-invariant, and
$\mathcal E(x)=0\iff h=0$ along the orbit of $x$ $\iff\bar g=g$ along the orbit.

So every field with a quasisymmetry in the sense of (H) carries a canonical Riemannian metric $\bar g$ on $V$ for
which it is an honest symmetric equilibrium, with the same $B$, $B^\flat$, $J$, $p$, $|B|$, flux surfaces and volume;
and **$u$ is a Euclidean Killing field iff $\bar g$ is the Euclidean metric, iff $\mathcal E\equiv0$** (and then
conclusions 1 and 2 hold by Lemma S2).

*Proof.* (i) $\Phi_\tau$ preserves $B,\beta,\Omega$, so $\Phi_\tau^*g$ is a completion of the same data (O1.2), and its
restriction to $\ker\beta_x$ has the prescribed area form. $\Phi_{2\pi}=\mathrm{id}$ closes the loop.
$\dot m_x(\tau)=(D\Phi_\tau)^*(h|_{B^\perp})$ and $m_x(\tau)=(D\Phi_\tau)^*(g|_{B^\perp})$, so by naturality of the trace
$|\dot m|^2=\tfrac12\operatorname{tr}_g(h^2)(\Phi_\tau x)=\lambda_1^2+\lambda_2^2$. (ii) On a complete simply connected surface of
non-positive curvature, $d(\cdot,q)^2$ is smooth with Hessian $\ge2$ times the metric, so
$f_x(m)=\int d(m,m_x(\tau))^2d\tau$ is smooth, proper and strongly convex: it has a unique critical point, a
non-degenerate minimum, which depends smoothly on $x$ by the implicit function theorem (identify the planes
$\ker\beta_x$ locally by a smooth frame). (iii) is O1.2 with O1.1: $J$, force balance and the strength are defined by
the data. (iv) $D\Phi_\sigma$ maps $\ker\beta_x$ to $\ker\beta_{\Phi_\sigma x}$ preserving the area forms, hence induces an isometry
$\mathbb H_{\Phi_\sigma x}\to\mathbb H_x$, under which $m_{\Phi_\sigma x}(\tau)\mapsto(\Phi_{\tau+\sigma}^*g)|_{\ker\beta_x}=m_x(\tau+\sigma)$. The
barycentre is equivariant under isometries and unchanged by a shift of the parameter, so
$(D\Phi_\sigma)^*\bar m_{\Phi_\sigma x}=\bar m_x$; with $\Phi_\sigma^*\beta=\beta$ this is $\Phi_\sigma^*\bar g=\bar g$. (v) The same computation
shows $\mathcal E(\Phi_\sigma x)=\mathcal E(x)$. $\mathcal E(x)=0$ iff the loop is constant iff $\dot m_x\equiv0$ iff
$h=0$ along the orbit by (i); then $m_x(\tau)=m_x(0)=g|_{B^\perp}$ and $\bar g_x=g_x$, and the same at every point of the
orbit. Conversely, if $h=0$ along the orbit the loop is constant. $\square$

**O8.2 (concrete form).** If $f_1,f_2$ are $u$-invariant functions whose differentials are independent on
$\ker\beta_x$ (two invariant functions with $df_1\wedge df_2\ne0$ have this property exactly when $C(x)\ne0$, because both
differentials vanish on $u$; e.g. $(\psi,F)$ where $d\psi\wedge dF\ne0$ and $C\ne0$), then in the fixed coframe $df_1,df_2$ of $\ker\beta_x^*$ the inverse of $m_x(\tau)$ is the
transverse Gram matrix
$$\big(m_x(\tau)^{-1}\big)_{ij}=\Big(\langle\nabla f_i,\nabla f_j\rangle-\frac{(B\cdot\nabla f_i)(B\cdot\nabla f_j)}{|B|^2}\Big)(\Phi_\tau x),$$
whose second term is constant in $\tau$. So the shape loop is the Gram matrix of O2.3 read along the orbit, and its
determinant is constant along the orbit.

*Proof.* $df_i\circ D\Phi_\tau=df_i$, so the restriction of $df_i$ to $\ker\beta$ is a flow-invariant covector, and its
$m_x(\tau)$-inner products are the Euclidean inner products at $\Phi_\tau x$ of the projections of $\nabla f_i$ to
$B^\perp$. $\square$

**O8.3 (two inequalities, one in each direction).** (i) *Linear average (the wrong direction).* The metric
$\bar g_{\rm lin}=\frac1{2\pi}\int_0^{2\pi}\Phi_\tau^*g\,d\tau$ also has $u$ as Killing field and
$\bar g_{\rm lin}(B,\cdot)=B^\flat$, but its volume form is $\ge\Omega$ pointwise, with equality at $x$ iff $h=0$ along
the orbit of $x$. (ii) *Hyperbolic Wirtinger (the right direction, but along the orbit only).* With
$\mathring h=\nabla_{\dot m}\dot m$ the covariant acceleration of the shape loop,
$$\oint|\dot m_x|^2\,d\tau\le\oint|\mathring h|^2\,d\tau ,\qquad\text{and}\qquad\mathcal E(x)\le\frac1{2\pi}\oint|\dot m_x|^2d\tau=\frac1{4\pi}\oint|h|^2d\tau .$$

*Proof.* (i) On positive symmetric $2\times2$ matrices $\det^{1/2}$ is concave, strictly along non-proportional
pairs; all $m_x(\tau)$ have the same determinant. (ii) By Reshetnyak's majorisation theorem a closed curve $\gamma$ in a
space of non-positive curvature is the image, under a distance-non-increasing map, of a closed plane curve $c$
with $|\dot c|=|\dot\gamma|$; so $d(\gamma(\tau),\gamma(\sigma))\le|c(\tau)-c(\sigma)|$, and with the variance inequality of
non-positive curvature, $\int d(\bar\gamma,\gamma)^2d\tau\le\frac1{4\pi}\iint d(\gamma(\tau),\gamma(\sigma))^2\le\frac1{4\pi}\iint|c(\tau)-c(\sigma)|^2
=\oint|c-\bar c|^2\le\oint|\dot c|^2$. This is the second inequality. For the first, put
$f=\tfrac12d(\bar\gamma,\cdot)^2$, so $\operatorname{Hess}f\ge1$ and $|\nabla f|=d(\bar\gamma,\cdot)$:
$0=\oint\frac{d^2}{d\tau^2}f(\gamma)\,d\tau\ge\oint|\dot\gamma|^2-\oint d(\bar\gamma,\gamma)\,|\nabla_{\dot\gamma}\dot\gamma|$, and Cauchy–Schwarz
with the second inequality gives $\oint|\dot\gamma|^2\le\oint|\nabla_{\dot\gamma}\dot\gamma|^2$. $\square$

In the fixed frame the acceleration is $\ddot m-\dot m\,m^{-1}\dot m$, which corresponds to $L_uh-h^2$ restricted to
$B^\perp$: the co-rotational derivative of $h$ along $u$. Corollary: *if the co-rotational $u$-derivative of $h$
vanishes along an orbit, then $h=0$ on it* (a closed geodesic in a hyperbolic plane is constant).

### (c) Rigidity; gaps

**Gap G9:** show $\mathcal E\equiv0$, i.e. that the flat completion of the data coincides with its own
symmetrisation. Two formulations:

1. *Uniqueness.* The loop $\tau\mapsto\Phi_\tau^*g$ is a closed loop of **flat** completions of fixed data, all isometric.
   If the Euclidean metric is an isolated point of the set of flat completions of the data, the loop is constant. Its velocity is $h\in\mathcal T(B)$ (O1.3), so this is G1 again, now with the additional information
   that the deformation closes up and that the centre $\bar g$ of the loop is a symmetric completion.
2. *Comparison.* $\bar g$ and $g$ are completions of the same data, $g$ is flat and $\bar g$ is symmetric. By test 9
   symmetric curved models are abundant, so the curvature of $\bar g$ must be confronted with the flatness of
   every $g_\tau$. I did not find the convexity statement that would do it (a functional on completions that is
   convex along the geodesics of $\mathbb H_x$, minimal exactly on flat ones). The inequality O8.3(ii) is the
   only one I found that bounds $h$ from above; what is missing is a bound of the acceleration $L_uh-h^2$ by
   less than $|h|$ in $L^2$ of the orbit.

### (d) Hypotheses

Force balance: not used in the construction (it is inherited by $\bar g$). Quasisymmetry: (H2), (H3) make
$\Phi_\tau^*g$ completions of fixed data. Closed orbits: essential (closed loops; barycentre). Closed axis, axis:
not used; on the axis the loop is that of O6. Smoothness: $C^1$ for $u$.

### (e) Tests

- Test 8 (and the pair of O1.5(2)): orbits are not closed, the shape curve is an open curve in $\mathbb H_x$ and no
  mean shape is defined; for O1.5(2) the flow is the shear $z\mapsto z+\tau f(R)$ and $m(\tau)$ runs along a horocycle
  (the orbit of a unipotent group), which is unbounded. No contradiction: O8 needs (H4).
- Test 9: for a curved metric $g$ with a non-Killing quasisymmetry with closed orbits the same construction gives a
  symmetric $\bar g\ne g$ and $\mathcal E\ne0$. So O8.1 cannot by itself force $\mathcal E=0$, and I do not claim
  it. Flatness enters only in G9.
- Tests 1–3: one torus gives no flow on an open set. Test 4: $\bar g$ is defined where (H) holds, i.e. on the
  quasisymmetric solid, and nothing is said outside. Tests 10, 11: no finite-order statement on the axis; closure
  of orbits in the sense $\Phi_{2\pi}=\mathrm{id}$ is used. Test 12: with $(f_1,f_2)=(\psi,F)$, O8.2 shows that the
  identity $u|\nabla\psi|^2=0$ is the constancy of one matrix entry of the loop; O8 does not prove it.

## 9a. O9 — The Arnold algebra of an equilibrium, the circle fields of its pressure tori, and the parallel-current criterion

(Added last; numbered 9a so that the references to §10–§13 stay valid.) Unlike O1–O8 this object does not start
from (H). It produces the candidate symmetry field from $B$ alone, as a combination of $B$ and $J$ wherever $\nabla p\ne0$
(O9.2–O9.6) and in Boozer form without that condition (O9.7), and so it addresses gap G0. It uses no property of
the Euclidean metric beyond pointwise algebra, so it cannot give rigidity (see (c)).

**Attribution (literature check made after the derivation).** The substance of this section is in J. W. Burby,
N. Kallinikos, R. S. MacKay, *Some mathematics for quasi-symmetry*, J. Math. Phys. 61 (2020) 093503,
arXiv:1912.06468. I did not read the paper; I read an automatically generated summary of its web version, which
reports: Theorem 9.4 ($J=-p'(\psi)u-C'(\psi)B$ for a quasisymmetric magnetohydrostatic field with $p=p(\psi)$); Theorem
9.12 (if the irrational surfaces are dense, $p'\ne0$ a.e. and $|B|$ is constant along a family of straight lines in
Hamada coordinates, the field is quasisymmetric with $u=-(J+C'B)/p'$); Theorem 9.14 (the same from straight lines in
Boozer coordinates, with $u=(CB+\nabla\psi\times B)/|B|^2$). So O9.2, the implication (γ)⇒(α) of O9.4(4) and the core of O9.5
and O9.7 are **not new**, and O9 is not a new object in the sense of the brief. What this section adds, as far as I can
tell from that summary: complete proofs in the brief's surface-wise setting (angles chosen separately on each
surface, only $C^1$, no dependence on the label assumed, helicity allowed to vary: O9.5, O9.7), the exact form of the
defect of (H3) on bands of closed field lines (O9.7(2)), the statement
$L_{u_\ell}\beta=d\Theta_\ell$ with the period identity for *every* circle field of *every* toroidal equilibrium (O9.4(2), (3)), the
uniqueness statement and the characterisation of the flexible case $u\cdot B\equiv0$ (O9.3), and the comparison with
the tests. I cannot exclude that these are in the paper too.

### (a) Definitions

Throughout this section $(B,p)$ is a smooth equilibrium ($\operatorname{div}B=0$, $J\times B=\nabla p$) on an open set
$W\subset\mathbb R^3$ with **$\nabla p\ne0$ on $W$**. A *flux function* is a smooth function $f$ on $W$ with $df\wedge dp=0$.

- **D9.1 (Arnold algebra).** $\mathfrak a(W)=\{\,aB+cJ:\ a,c\text{ flux functions}\,\}$.
- **D9.2 (toroidal region, circle fields).** $W$ is a *toroidal region* if it is connected and every level set of $p$
  in $W$ is compact and connected. A *circle field* is an element of $\mathfrak a(W)$, not identically zero, whose flow
  $\Phi_\tau$ satisfies $\Phi_{2\pi}=\mathrm{id}$.
- **D9.3 (defect potential).** For a circle field $u_\ell$ put $C_\ell=u_\ell\cdot B$, $\bar C_\ell(x)=\frac1{2\pi}\int_0^{2\pi}C_\ell(\Phi_\tau x)\,d\tau$
  and $\Theta_\ell=C_\ell-\bar C_\ell$.
- **D9.4 (affine current condition).** (AC): $J\cdot B=-\lambda\,|B|^2-\mu$ on $W$ with flux functions $\lambda,\mu$. In words: on
  every pressure surface the parallel current density $J\cdot B$ is an affine function of $|B|^2$.

### (b) Properties

**O9.1 (identities valid for every equilibrium).** On $W$:

1. $[J,B]=0$;
2. $L_B\beta=d(p+|B|^2)$ and $L_J\beta=d(J\cdot B)$;
3. $J\cdot\nabla|B|^2=B\cdot\nabla(J\cdot B)$;
4. for arbitrary smooth functions $a,c$: $\;L_{aB+cJ}\,\beta=d\big(a|B|^2+c\,J\cdot B\big)+a\,dp$;
5. $B$ and $J$ are linearly independent at every point and tangent to the pressure surfaces; every element of
   $\mathfrak a(W)$ is divergence free and commutes with $B$, with $J$ and with every other element of $\mathfrak a(W)$.

*Proof.* (1) $\operatorname{curl}(J\times B)=[B,J]+(\operatorname{div}B)J-(\operatorname{div}J)B=[B,J]$, and $\operatorname{curl}\nabla p=0$.
(2) $L_B\beta=i_Bd\beta+d(i_B\beta)=i_Bi_J\Omega+d|B|^2=dp+d|B|^2$; $L_J\beta=i_Ji_J\Omega+d(i_J\beta)=d(J\cdot B)$ (this one holds for
every vector field $B$). (3) $J(|B|^2)=J(\beta(B))=(L_J\beta)(B)+\beta([J,B])=B(J\cdot B)$ by (1), (2). (4) For a function $f$ and
a field $Y$, $L_{fY}\beta=f\,L_Y\beta+\beta(Y)\,df$; apply this to $aB$ and $cJ$ and use (2). (5) $J\times B=\nabla p\ne0$ gives
independence and tangency. For flux functions, $B(a)=J(a)=B(c)=J(c)=0$, so $\operatorname{div}(aB+cJ)=B(a)+J(c)=0$,
$[aB+cJ,B]=-B(a)B-B(c)J+c[J,B]=0$, likewise with $J$, and for $Z,Z'=a'B+c'J\in\mathfrak a(W)$:
$[Z,Z']=Z(a')B+Z(c')J+a'[Z,B]+c'[Z,J]=0$. $\square$

**Proposition O9.2 (the symmetries of the data that are tangent to the pressure surfaces).** A vector field $u$ on
$W$ satisfies
$$\operatorname{div}u=0,\qquad[u,B]=0,\qquad L_u\beta=0,\qquad u\cdot\nabla p=0$$
if and only if $u=aB+cJ$ with flux functions $a,c$ and
$$d(u\cdot B)=-a\,dp .\tag{9.1}$$
In that case $B\times u=-c\,\nabla p$, and on the set where $c\ne0$ condition (AC) holds with $\lambda=a/c$ and $\mu=-(u\cdot B)/c$.

*Proof.* "If": by O9.1(5) $u$ is divergence free, commutes with $B$ and is tangent to the pressure surfaces; by
O9.1(4) $L_u\beta=d(u\cdot B)+a\,dp=0$. "Only if": $u$ is tangent to the pressure surfaces and $B,J$ span their tangent
planes, so $u=aB+cJ$ with unique smooth functions $a,c$. From $L_u\beta=0$ and $L_u\Omega=0$:
$0=L_ud\beta=L_u(i_J\Omega)=i_{[u,J]}\Omega$, so $[u,J]=0$. Now $0=[u,B]=-B(a)B-B(c)J$ and $0=[u,J]=-J(a)B-J(c)J$ give
$B(a)=B(c)=J(a)=J(c)=0$, so $a,c$ are flux functions, and (9.1) is $L_u\beta=0$ by O9.1(4). Finally
$B\times u=c\,B\times J=-c\nabla p$, and (9.1) shows that $C=u\cdot B=a|B|^2+c\,J\cdot B$ is a flux function; divide by $c$. $\square$

*Remarks.* (1) Under (H) the condition $u\cdot\nabla p=0$ holds by Lemma S1(3), and O9.2 is Lemma S1(4) read backwards:
$c=-1/p'(\psi)$, $a=-C'(\psi)/p'(\psi)$, and (9.1) is $dC=C'(\psi)\,d\psi$. Locally the condition is a restriction: for the field of
test 8, $e_z$ is a Killing field that preserves $B$, and $e_z\cdot\nabla p=A^2\alpha\ne0$ (checked, §13). (2) The
relation $J=-C'B-p'u$ behind "quasisymmetry $\Rightarrow$ (AC)" is Theorem 9.4 of the paper cited at the start of this section,
and the converse direction corresponds to its Theorem 9.12; (AC) is the classical statement that in a
quasisymmetric equilibrium the parallel (Pfirsch–Schlüter) current density divided by $|B|^2$ is a flux function plus
a flux function times $|B|^{-2}$. What is used below is the exact local form O9.2.

**Corollary O9.3 (criterion, uniqueness, and the flexible case).** Assume that $W$ is connected and the levels of
$p$ in $W$ are connected, so that flux functions are functions of $p$ on the interval $p(W)$.

1. *(Criterion.)* Let (AC) hold with $\mu$ nowhere zero. Then $u=c\,(J+\lambda B)$, with a nowhere-zero flux function $c$,
   has the four properties of O9.2 if and only if $\dfrac{d(c\mu)}{dp}=\dfrac{\lambda}{\mu}\,(c\mu)$, that is
   $$c=\frac{k}{\mu}\exp\!\Big(\int\frac{\lambda}{\mu}\,dp\Big),\qquad k\in\mathbb R\setminus\{0\}.$$
   Hence: *the data of the equilibrium have a symmetry $u$ tangent to the pressure surfaces with $u\times B\ne0$ and
   $u\cdot B\ne0$ everywhere on $W$ if and only if the parallel current is affine in $|B|^2$ with nowhere-zero constant
   term*; and then $u$ is given by the explicit formula above, with $u\cdot B=-c\mu$.
2. *(Uniqueness.)* Assume $d|B|^2\wedge dp\ne0$ on a dense subset of $W$. Let $u$ be a nowhere-vanishing field with the
   four properties of O9.2 and let $C=u\cdot B$ be non-zero on a dense subset of $W$. Then every field with the four
   properties is a constant multiple of $u$.
3. *(Flexible case.)* Let $u$ be a nowhere-vanishing field with the four properties and $u\cdot B\equiv0$. Then $u=cJ$,
   $J\cdot B\equiv0$, and $g\,u$ has the four properties for every flux function $g$. Conversely, if $J\cdot B\equiv0$ on
   $W$, then $cJ$ has the four properties for every flux function $c$.

*Proof.* (1) For $u=c(J+\lambda B)$: $a=c\lambda$ and $u\cdot B=c(J\cdot B+\lambda|B|^2)=-c\mu$, so (9.1) reads $d(c\mu)=c\lambda\,dp$; this is a linear
first-order equation for the function $c\mu$ of $p$. Conversely a field as in O9.2 with $c\ne0$ and $u\cdot B\ne0$ gives
(AC) with $\mu=-(u\cdot B)/c\ne0$. (2) Let $u=aB+cJ$, $u_2=a_2B+c_2J$ have the four properties, with $C,C_2$ their
products with $B$. The set of values $q\in p(W)$ such that $|B|^2$ is not constant on $\{p=q\}$ is open, and it is dense
because $d|B|^2\wedge dp\ne0$ on a dense set. On such a level $T$ the two vectors $(a,c,-C)$ and
$(a_2,c_2,-C_2)$ of $\mathbb R^3$ (constant on $T$) annihilate the vector $(|B|^2,J\cdot B,1)$ at every point of $T$. If they
were linearly independent, the plane they span would contain a vector $(\alpha,0,\gamma)\ne0$, and $\alpha|B|^2+\gamma=0$ on $T$;
this is impossible, because $|B|^2$ is not constant on $T$ (if $\alpha=0$ then $\gamma=0$).
So they are proportional for a dense set of values of $p$, hence (the $2\times2$ minors are continuous) for all values. Since
$u$ has no zero, $(a,c)\ne0$ and $(a_2,c_2,C_2)=g\,(a,c,C)$ with the smooth flux function $g=(aa_2+cc_2)/(a^2+c^2)$.
Equation (9.1) for both fields gives $g'C+gC'=-ga=gC'$, so $g'C=0$, so $g'=0$ on a dense set, and $g$ is constant.
(3) If $C\equiv0$, (9.1) gives $a\,dp=0$, so $a=0$, $u=cJ$ with $c$ nowhere zero, and $0=C=c\,J\cdot B$. Conversely for
$J\cdot B\equiv0$ and $u=cJ$: $a=0$ and $u\cdot B=0$, so (9.1) holds. $\square$

Part 3 is the source of the flexible families S0, PL of O1.12 (and of the fields $B=\mu(x,y)e_z$ with $u=-J$, checked
in §13): where $\nabla p\ne0$, a symmetry of the data that is tangent to the pressure surfaces and orthogonal to $B$
exists only if the parallel current vanishes, and then it may be multiplied by any flux function. Part 2 is the
sharp form of the closing remark of test 8 where $\nabla p\ne0$ (no Killing field is needed, and the hypothesis that
is needed is $u\cdot B\ne0$, compare O1.12(iii)).

**Corollary O9.8 (the open local question of test 8, in the class $u\cdot B=0$).** (O9.8 and O9.9 are numbered in the
order in which they were written; they belong here, after O9.3.) Let $(B,p)$ be an equilibrium on $W$
with $\nabla p\ne0$.

1. If $J\cdot B=0$ on $W$, then $u=J$ and $\psi=-p$ satisfy all the local conditions listed in tests 7 and 8:
   $\operatorname{div}u=0$, $[u,B]=0$, $(\nabla u+\nabla u^{\mathsf T})B=0$, $u\cdot\nabla|B|=0$, $B\times u=\nabla\psi$, $B\cdot\nabla\psi=u\cdot\nabla\psi=0$, $\nabla\psi\ne0$; and $u\cdot B=0$.
2. Conversely, if a nowhere-vanishing $u$ satisfies $\operatorname{div}u=0$, $[u,B]=0$, $(\nabla u+\nabla u^{\mathsf T})B=0$, $u\cdot\nabla p=0$ and
   $u\cdot B=0$ on $W$, then $J\cdot B=0$ on $W$ and $u=cJ$ with a flux function $c$.

So *the equilibria with pressure gradient that are locally quasisymmetric with a symmetry field orthogonal to $B$
are exactly the equilibria without parallel current*, and for them the question left open at the end of test 8
contains no quasisymmetry any more: **does every equilibrium with $J\cdot B=0$ and $\nabla p\ne0$ on an open set have a
Euclidean Killing field that preserves $B$?** ($J\cdot B=0$ means that $B$ is locally $\lambda\nabla\Phi$: the field lines are the
orthogonal trajectories of a family of surfaces.)

*Proof.* (1) $\operatorname{div}J=0$; $[J,B]=0$ and $L_J\beta=d(J\cdot B)=0$ by O9.1(1), (2); $(\nabla u+\nabla u^{\mathsf T})B$ is the vector form of
$L_u\beta-g([u,B],\cdot)$; $J\cdot\nabla|B|^2=B\cdot\nabla(J\cdot B)=0$ by O9.1(3); $B\times J=-\nabla p$. (2) is O9.3(3). $\square$

*The general case in the same form.* By O9.2 and O9.3(1) the same reduction holds without $u\cdot B=0$: where $\nabla p\ne0$,
an equilibrium has a symmetry field of its data that is tangent to the pressure surfaces and independent of $B$ if
and only if its parallel current satisfies (AC) with a solvable equation (9.1) (always solvable if $\mu\ne0$; for
$\mu\equiv0$ it requires $\lambda\equiv0$). The simplest instance: if $J\cdot B$ is a constant, then $u=J$ is a symmetry of the data
($L_J\beta=d(J\cdot B)=0$); the field of test 8 is of this kind. So, for symmetry fields tangent to the pressure
surfaces, the open local question of test 8 is the question whether **(AC) forces a Euclidean symmetry of $B$**,
a question about the single field $B$.

I do not know the answer. The equilibria with $J\cdot B=0$ and $\nabla p\ne0$ that I know all have a symmetry: the
unidirectional fields $B=\mu(x,y)e_z$ with $p=-\mu^2/2$ (translation), the planar equilibria PL (translation), the
purely poloidal axisymmetric equilibria such as S0 (rotation). Two quick hand computations, **not machine-checked
and not relied upon anywhere**: if the pressure surfaces are parallel planes, I find only unidirectional fields
$B=b(z)e_x$; if all field lines lie in the planes $z=\text{const}$, I find only the planar equilibria PL (independent
of $z$), unidirectional fields, and the pinch $B=\mu(r)e_\varphi$; all of these have a symmetry.

**O9.9 (a perturbative test around the unidirectional equilibria; a second-order rigidity statement, not an answer).** I looked for asymmetric
equilibria without parallel current near $B_0=\mu(x,y)e_z$, $p_0=-\mu^2/2$, which has the symmetry $e_z$ and, for generic
$\mu$, no other.

1. *First order (hand derivation; machine-checked for the family in 2).* For a perturbation
   $B_1=\operatorname{Re}\,b(x,y)e^{ikz}$, $p_1=\operatorname{Re}\,\hat\pi(x,y)e^{ikz}$ with real $k\ne0$, put $\Pi=\hat\pi+\mu b_z$. The linearised equations
   $\operatorname{div}B_1=0$, $J_1\times B_0+J_0\times B_1=\nabla p_1$ are equivalent to $b_\perp=\nabla_2\Pi/(ik\mu)$, $\hat\pi=-\nabla\mu\cdot\nabla\Pi/(k^2\mu)$,
   $b_z=k^{-2}\nabla\cdot(\mu^{-1}\nabla\Pi)$ and $\Delta\Pi-2\mu^{-1}\nabla\mu\cdot\nabla\Pi=k^2\Pi$; the linearised condition $J_1\cdot B_0+J_0\cdot B_1=0$ is
   $\mu_y\Pi_x-\mu_x\Pi_y=0$, i.e. $\Pi=\Pi(\mu)$. So such a perturbation exists if and only if
   $(\Pi''-2\Pi'/\mu)\,|\nabla\mu|^2+\Pi'\,\Delta\mu=k^2\Pi$ has a solution $\Pi(\mu)\not\equiv0$: a condition on $\mu$, satisfied for instance
   when $\mu=h(w)$ with $\Delta w=G(w)$ for suitable $h$, $G$; for generic $\mu$ there is none.
2. *A family where it exists.* Let $\Delta w=w$ and $\mu=w$. If $|\nabla w|^2$ is not a function of $w$, the only solution is
   $k^2=3$, $\Pi=c\,w^3$, that is ($k=\sqrt3$)
   $$B_1=\big(k\,w\,w_x\sin kz,\ k\,w\,w_y\sin kz,\ (w^2+|\nabla w|^2)\cos kz\big),\qquad p_1=-w\,|\nabla w|^2\cos kz .$$
   Checked by machine for arbitrary $w$ with $\Delta w=w$: $(B_0+\varepsilon B_1,\,p_0+\varepsilon p_1)$ satisfies $\operatorname{div}B=0$,
   $J\times B=\nabla p$, $J\cdot B=0$ to first order (`explore_no_parallel_current_general.py`, §13). It depends on $z$, and
   for $w$ without symmetry in the plane (e.g. $w=e^x+e^y$) no Killing field preserves $B_0+\varepsilon B_1$ to first order
   (a Killing field preserving $B_0$ is a multiple of $e_z$, and $\partial_zB_1$ is not of the form $L_KB_0$ with $K$ Killing,
   because those are polynomial in $z$). So to first order there are asymmetric deformations.
3. *Second order: obstructed.* For every second-order continuation $(B_2,p_2)$ that is periodic in $z$ with the period
   $2\pi/k$, the $z$-average of the perpendicular part of the second-order force balance reads
   $\langle(J_1\times B_1)_\perp\rangle=\nabla_2\big(\langle p_2\rangle+w\langle B_{2z}\rangle\big)$ (because $(J_2\times B_0+J_0\times B_2)_\perp=w\,\partial_zB_{2\perp}-\nabla_2(wB_{2z})$). Machine-checked
   for arbitrary $w$ with $\Delta w=w$:
   $$\operatorname{curl}_2\big\langle(J_1\times B_1)_\perp\big\rangle=-\tfrac32\,w\,\{w,|\nabla w|^2\},\qquad\{f,g\}=f_xg_y-f_yg_x .$$
   Hence a $z$-periodic continuation to second order exists only if $|\nabla w|^2$ is a function of $w$; with $\Delta w=w$
   this makes the level curves of $w$ parallel lines or concentric circles, the background then has a second
   symmetry, and $B_1$ is tangent to the planar or to the axisymmetric poloidal family.
4. *The same for every unidirectional background.* Let $B_0=\mu\,e_z$ admit a separated mode as in item 1, with
   $\Pi=\Pi(\mu)$, and suppose $|\nabla\mu|^2$ is not a function of $\mu$. Work where $\Pi'\ne0$ (if $\Pi'\equiv0$ on an open set, then $\Pi\equiv0$
   there). With $w=\int\Pi'(\mu)\mu^{-2}d\mu$, $m(w)=\mu$, $E(w)=\Pi$ the condition of item 1 is equivalent to $\Delta w=k^2E/m^2$, and
   $E'=m^2$ by construction; for given $\mu$ and $k$ the mode is unique up to a factor and a shift of $z$ (the relation
   $\Delta\mu=\alpha(\mu)|\nabla\mu|^2+\beta(\mu)$ determines $\alpha,\beta$, and then $\Pi'/\Pi=k^2/\beta$; hand derivation). In real form
   $B_1=\big(\tfrac mk w_x\sin kz,\ \tfrac mk w_y\sin kz,\ (\tfrac{m'}{k^2}|\nabla w|^2+\tfrac Em)\cos kz\big)$, $p_1=-\tfrac{mm'}{k^2}|\nabla w|^2\cos kz$.
   Machine-checked in jet variables for symbolic $m$, $E$, $k$ and $w$ (`explore_no_parallel_current_allE.py`,
   §13): the first-order equations hold, and
   $$\operatorname{curl}_2\big\langle(J_1\times B_1)_\perp\big\rangle=-\frac{m\,m'}{2k^2}\,\{w,|\nabla w|^2\}=-\frac{\Pi'(\mu)^2}{2k^2\mu^3}\,\{\mu,|\nabla\mu|^2\}$$
   (the second form by the substitution $w=w(\mu)$, by hand). The coefficient has a fixed sign, and
   $\{\mu,|\nabla\mu|^2\}\not\equiv0$ by assumption. So: *whenever a unidirectional equilibrium whose strength contours are not
   parallel lines or concentric circles has a separated first-order deformation without parallel current, that
   deformation has no second-order continuation that is periodic in $z$.* The same averaging argument applies
   to continuations $B_2$ that are bounded in $z$ together with their first derivatives (average over $[-L,L]$,
   $L\to\infty$), and for a superposition of modes with different $|k|$ the averaged forces add with the same sign
   (cross terms average to zero), so they cannot cancel.

What this does and does not show. Among deformations that stay bounded along the field, the asymmetric
first-order deformations of unidirectional equilibria do not continue: these equilibria are rigid to second
order in that class. It does **not** settle the local question: on an open set the continuation need not be
bounded or periodic in $z$ (terms growing linearly in $z$ could absorb the non-gradient part of the averaged
force; I did not pursue this), I treated only the separated first-order modes with real $k$ about unidirectional
backgrounds, and a second-order obstruction is not a theorem about exact solutions. This sub-question looks more
accessible than the general local question and is listed in §12.4.

**Proposition O9.4 (the circle fields of a toroidal region).** Let $W$ be a toroidal region.

1. Every level $T$ of $p$ in $W$ is a torus, and $W$ is diffeomorphic to $p(W)\times T^2$. For every class
   $\ell\ne0$ in $H_1(T^2;\mathbb Z)\cong\mathbb Z^2$ there is exactly one circle field $u_\ell=a_\ell B+c_\ell J$ whose orbits have class $\ell$.
   It has no zero, $u_{\ell+\ell'}=u_\ell+u_{\ell'}$, and every circle field is one of the $u_\ell$.
2. *(Period identity.)* $\bar C_\ell$ is a flux function, $2\pi\bar C_\ell=\oint_\ell\beta$, and $d\bar C_\ell=-a_\ell\,dp$.
3. $L_{u_\ell}\beta=d\Theta_\ell$ and $u_\ell\cdot\nabla|B|^2=B\cdot\nabla\Theta_\ell=B\cdot\nabla C_\ell$.
4. The following are equivalent: (α) $L_{u_\ell}\beta=0$, i.e. $u_\ell$ is a symmetry of the data, i.e. (H1)–(H4) hold on $W$ for
   $u=u_\ell$ (with $p$ as the label); (β) $\Theta_\ell=0$, i.e. $u_\ell\cdot B$ is constant on every pressure torus. They imply (γ) $u_\ell\cdot\nabla|B|=0$; and (γ)
   implies (β) if the pressure tori that carry a dense field line of $B$ are dense in $W$.

*Proof.* (1) This is Arnold's argument for commuting fields (the Liouville–Arnold theorem, used by Arnold for steady
Euler flows; I quote the standard facts). By O9.1(5), $B$ and $J$ are commuting, independent and tangent to the
compact connected surface $T$, so $(\tau_1,\tau_2)\mapsto\Phi^B_{\tau_1}\Phi^J_{\tau_2}$ is a transitive, locally free action of $\mathbb R^2$ on $T$; the
stabiliser $\Lambda_T$ is the same for all points of $T$ and is a lattice, $T\cong\mathbb R^2/\Lambda_T$, and $\Lambda_T$ depends smoothly on the
level (implicit function theorem). The map $p:W\to p(W)$ is a proper submersion with connected fibres over an
interval, hence a trivial bundle, and $\Lambda_T$ is identified with $H_1(T;\mathbb Z)$ by sending $v\in\Lambda_T$ to the class of the loop
$\tau\mapsto\Phi_{\tau v}x$, $0\le\tau\le1$. On $T$ the flow of $aB+cJ$ (constants $a,c$ on $T$) is $\tau\mapsto\Phi_{\tau(a,c)}$, so it has period $2\pi$ if and only if
$2\pi(a,c)\in\Lambda_T$. Take $2\pi(a_\ell,c_\ell)$ to be the lattice vector of class $\ell$. (2) $d\beta=i_J\Omega$ vanishes on $T$ because $J$ is
tangent to $T$, so $\oint\beta$ over a loop in $T$ depends only on its class; for the orbit of $u_\ell$ through $x$ it equals
$\int_0^{2\pi}\beta(u_\ell)\,d\tau=2\pi\bar C_\ell(x)$. So $\bar C_\ell$ is constant on $T$. Let $\nu$ be a vector field on $W$ with $\nu(p)=1$; its flow carries an orbit
$\gamma$ of $u_\ell$ on $\{p=q\}$ to loops of class $\ell$ on $\{p=q+\varepsilon\}$, so
$$2\pi\frac{d\bar C_\ell}{dp}=\oint_\gamma L_\nu\beta=\oint_\gamma i_\nu d\beta=\int_0^{2\pi}\Omega(J,\nu,u_\ell)\,d\tau=\int_0^{2\pi}a_\ell\,\Omega(J,\nu,B)\,d\tau=-\int_0^{2\pi}a_\ell\,dp(\nu)\,d\tau=-2\pi a_\ell .$$
(3) By O9.1(4) and (2), $L_{u_\ell}\beta=dC_\ell+a_\ell\,dp=d(C_\ell-\bar C_\ell)$. Then
$u_\ell(|B|^2)=(L_{u_\ell}\beta)(B)+\beta([u_\ell,B])=B(\Theta_\ell)$, and $B(\bar C_\ell)=0$. (4) (α) says that $\Theta_\ell$ is locally constant; since its
average over every orbit is zero, this means $\Theta_\ell=0$. The rest of (H): (H1), (H2) by O9.1(5), (H4) by (1). (γ)
follows from (3). If (γ) holds, $C_\ell$ is constant along the field lines of $B$, hence constant on every torus with a
dense field line; there $\Theta_\ell=0$, and by continuity $\Theta_\ell=0$ on $W$. $\square$

So every toroidal equilibrium with pressure gradient, symmetric or not, carries the lattice of fields $u_\ell$, and each
of them is a symmetry of the data up to the exact form $d\Theta_\ell$. In Hamada-type angles $(\vartheta_1,\vartheta_2)$ (the angles in which $B$
and $J$ are straight), $u_\ell=\ell_1\partial_{\vartheta_1}+\ell_2\partial_{\vartheta_2}$ and $C_\ell$ is the covariant component of $B$ along $\ell$. The period
normalisation (H4) is the lattice condition: in Example S0 of O1.12 the fields $f(s)\partial_\varphi$ all lie in $\mathfrak a$ and are
symmetries of the data, but only the integer multiples of $\partial_\varphi$ are circle fields.

**Proposition O9.5 (from quasisymmetry surface by surface to (H), where $\nabla p\ne0$).** Let $U,\Gamma,B,p,s$ satisfy the
brief's conditions on equilibrium, non-zero field, axis and regular flux label. Let $I_0\subset s(V)$ be an open
interval, $W=\{x\in V:s(x)\in I_0\}$, and assume that $\nabla p\ne0$ on $W$ and that the set $R$ of $t\in I_0$ for which $S_t$ contains a
dense field line is dense in $I_0$.

1. $W$ is a toroidal region and its pressure tori are the surfaces $S_t$, $t\in I_0$.
2. Let $t\in R$ and let the field be quasisymmetric on $S_t$ in the sense of the brief, with Boozer angles $X$ and
   integers $M,N$. Then the field $u_t=N\,\partial_\theta X+M\,\partial_\phi X$ on $S_t$ is the restriction of the circle field $u_\ell$, where $\ell$ is the
   class of the loop $\tau\mapsto X(N\tau,M\tau)$, and $\Theta_\ell=0$ on $S_t$.
3. If the field is quasisymmetric on $S_t$ for a set of $t\in R$ that is dense in $I_0$, with one and the same class $\ell$,
   then $u=u_\ell$ satisfies (H1)–(H4) on $W$.
4. If the field is quasisymmetric on $S_t$ for every $t\in I_0$ (classes allowed to vary), then there is an open dense
   subset $I_1\subset I_0$ such that every $t\in I_1$ has a neighbourhood $I'$ on which the conclusion of (3) holds for some class.

*Proof.* (1) For $t\in R$, $B\cdot\nabla p=0$ makes $p$ constant on $S_t$; so $dp\wedge ds=0$ on a dense subset of $W$, hence on $W$.
With $\nabla p\ne0\ne\nabla s$ and connected levels $S_t$, $p=\tilde p(s)$ on $W$ with $\tilde p'\ne0$ on the interval $I_0$, so the levels of $p$ in
$W$ are the $S_t$; they are compact and connected, and $W$ is connected ($s:W\to I_0$ is a proper submersion with
connected fibres: $\{t_1\le s\le t_2\}$ is $D_{t_2}$ minus the open set $\Gamma\cup\{s<t_1\}$). (2) In the brief's notation
$\beta(u_t)=Nb_\theta+Mb_\phi=:C_t$ and $\gamma(u_t)=Nc_\theta+Mc_\phi=:D_t$ are constants. At each point of $S_t$ write $u_t=xB+yJ$. Since
$\gamma(B)=0$ and $\gamma(J)=|\nabla s|^{-2}\,\nabla s\cdot(B\times J)=-\tilde p'(t)$, we get $y=-D_t/\tilde p'(t)$, a constant, and then
$x=(C_t-y\,J\cdot B)/|B|^2$, a smooth function on $S_t$ (so $u_t$ is a smooth field although $X$ is only assumed $C^1$). The
strength $|B|$ is constant along the $C^1$ curves $\tau\mapsto X(\theta_0+N\tau,\phi_0+M\tau)$, whose velocity is $u_t$, so
$x\,B(|B|^2)+y\,J(|B|^2)=0$ on $S_t$. Differentiating $x|B|^2=C_t-y\,J\cdot B$ along $B$,
$$|B|^2\,B(x)=-y\,B(J\cdot B)-x\,B(|B|^2)=y\,\big(J(|B|^2)-B(J\cdot B)\big)=0$$
by O9.1(3). So $x$ is constant along field lines, hence constant on $S_t$ because $t\in R$. Thus $u_t$ is the restriction
of $xB+yJ$ with constants $x,y$; its integral curves are the curves above, closed of period $2\pi$ and of class $\ell\ne0$,
so $2\pi(x,y)\in\Lambda_{S_t}$ is the lattice vector of class $\ell$ and $u_t=u_\ell|_{S_t}$. Finally $C_\ell=\beta(u_t)=C_t$ is constant on $S_t$, so
$\Theta_\ell=0$ there. (3) $\Theta_\ell$ is smooth on $W$ and vanishes on a dense subset; apply O9.4(4). (4) Let $F_\ell$ be the set of
$t\in I_0$ with $\Theta_\ell=0$ on $S_t$; it is closed in $I_0$. By (2), $R\subset\bigcup_\ell F_\ell$. In the angles of O9.4(1) the field $B$ is
$\omega_1(t)\partial_{\vartheta_1}+\omega_2(t)\partial_{\vartheta_2}$ on $S_t$, and $I_0\setminus R$ is the union of the closed sets $\{t:[\omega_1:\omega_2]=q\}$ over the rational points $q$
of the projective line; each has empty interior because $R$ is dense. So $I_0$ is a countable union of closed sets,
and by Baire's theorem the union of their interiors, which is $\bigcup_\ell\operatorname{int}F_\ell$, is dense. $\square$

**O9.6 (the theorem in this language).** On a region $W$ as in O9.5, with one helicity class, the hypothesis of the
theorem is "$\Theta_\ell=0$" and the conclusion (1, 2 restricted to $W$) is "$u_\ell$ is a rotation field". Neither contains an
unknown field or unknown angles: $u_\ell$ and $\Theta_\ell$ are defined for every equilibrium with tori and pressure gradient.

**Proposition O9.7 (from quasisymmetry surface by surface to (H): the Boozer form, with no condition on the
pressure).** Let $U,\Gamma,B,p,s$ satisfy the brief's conditions on equilibrium, non-zero field, axis and regular flux
label. Let $I_0\subset s(V)$ be an open interval, $W=\{x\in V:s(x)\in I_0\}$, $\nu=\nabla s/|\nabla s|^2$, $T=\nabla s\times B$, and identify the tori
$S_t$, $t\in I_0$, with each other by the flow of $\nu$ (so that homology classes can be compared). Assume there are a
class $\ell\ne0$ and a **dense** set $G\subset I_0$ such that for every $t\in G$ the field is quasisymmetric on $S_t$ in the sense of
the brief, with Boozer angles $X$ and integers $M,N$ for which the loop $\tau\mapsto X(N\tau,M\tau)$ has class $\ell$. Then:

1. For every $t\in I_0$: $J$ is tangent to $S_t$, the 1-forms $\beta|_{S_t}$ and $\gamma|_{S_t}$ are closed and $p$ is constant on $S_t$, so
   $p=\tilde p(s)$ on $W$. The functions $C(t)=\frac1{2\pi}\oint_\ell\beta|_{S_t}$ and $D(t)=\frac1{2\pi}\oint_\ell\gamma|_{S_t}$ are smooth on $I_0$.
2. The smooth vector field
   $$u=\frac{C(s)\,B+D(s)\,\nabla s\times B}{|B|^2}\qquad\text{on }W$$
   restricts to $N\,\partial_\theta X+M\,\partial_\phi X$ on $S_t$ for $t\in G$. It satisfies (H1), (H2), (H4) on $W$, $u\cdot\nabla|B|=0$, and
   $B\times u=\nabla\psi$ with $\psi=\int D\,ds$. Moreover
   $$L_u\beta=\big(\kappa+C'(s)\big)\,ds,\qquad\kappa=\frac{D\,J\cdot B+\tilde p'(s)\,C}{|B|^2},\qquad B\cdot\nabla\kappa=0,$$
   and the average of $\kappa+C'$ over every orbit of $u$ is zero.
3. If, in addition, the set of $t\in I_0$ for which $S_t$ contains a dense field line is dense in $I_0$, then $\kappa=-C'(s)$,
   (H3) holds, and $u$ satisfies (H1)–(H4) on $W$. For $I_0=s(V)$ this is (H).
4. If the field is quasisymmetric on $S_t$ for every $t\in I_0$ (classes allowed to vary with $t$), there is an open dense
   subset $I_1\subset I_0$ every point of which has a neighbourhood $I'$ such that the hypothesis above holds on $I'$ for some
   class.

*Proof.* (1) For $t\in G$ the forms $X^*\beta=b_\theta d\theta+b_\phi d\phi$ and $X^*\gamma=c_\theta d\theta+c_\phi d\phi$ have constant coefficients, so $\beta|_{S_t}$ and
$\gamma|_{S_t}$ are closed (the brief notes that the Boozer angles of a filling are smooth; for $C^1$ angles the same
conclusion holds, because the pull-back of a smooth form by a $C^1$ diffeomorphism commutes with $d$ in the weak
sense). Now $d(\beta|_{S_t})=(J\cdot n)\,dA$ and $d(\gamma|_{S_t})=f\,dA$ with $J\cdot n$ and $f$ continuous on $W$; they vanish on the dense
set $s^{-1}(G)$, hence on $W$. Since $J$ and $B$ are tangent to $S_t$, $\nabla p=J\times B$ is normal to $S_t$, and $p$ is constant on the
connected surface $S_t$. If $c$ is a loop of class $\ell$ on $S_{t_0}$ and $\phi^\varepsilon$ the flow of $\nu$, then $2\pi C(t_0+\varepsilon)=\oint_c(\phi^\varepsilon)^*\beta$ is
smooth in $\varepsilon$; likewise $D$.

(2) On $S_t$ the vectors $B,T$ are tangent and orthogonal, $|T|^2=|\nabla s|^2|B|^2$, and $\beta(B)=|B|^2$, $\beta(T)=0$, $\gamma(B)=0$,
$\gamma(T)=|B|^2$. For $t\in G$ put $u_t=N\partial_\theta X+M\partial_\phi X$; then $\beta(u_t)=Nb_\theta+Mb_\phi$ and $\gamma(u_t)=Nc_\theta+Mc_\phi$ are constants, equal to
$\frac1{2\pi}$ times the integrals of $\beta$, $\gamma$ over the closed curve $\tau\mapsto X(N\tau,M\tau)$, i.e. to $C(t)$, $D(t)$. Hence
$u_t=(C(t)B+D(t)T)/|B|^2=u|_{S_t}$. Consequences, first on the dense set $s^{-1}(G)$ and then on $W$ by continuity (the flow
$\Phi_\tau$ of $u$ is complete because $u$ is tangent to the compact tori):

- *Closed orbits.* For $t\in G$ the integral curves of $u$ on $S_t$ are the curves $\tau\mapsto X(\theta_0+N\tau,\phi_0+M\tau)$, so $\Phi_{2\pi}=\mathrm{id}$ on
  $s^{-1}(G)$, hence on $W$.
- *Strength.* $|B|\circ X=b(M\theta-N\phi)$ is constant along these curves, so $u\cdot\nabla|B|=0$.
- *Volume.* $\Omega=ds\wedge\alpha$ with $\alpha=i_\nu\Omega$, and $\alpha|_{S_t}=\beta\wedge\gamma/|B|^2$, because both sides take the value $|B|^2$ on $(B,T)$
  ($\Omega(\nu,B,T)=\nu\cdot(B\times T)=|B|^2\,\nu\cdot\nabla s$). For $t\in G$, $X^*(\alpha|_{S_t})=(b_\theta c_\phi-b_\phi c_\theta)\,|B|^{-2}\,d\theta\wedge d\phi$ is invariant under the
  translations along $(N,M)$, so $\Phi_\tau^*(\alpha|_{S_t})=\alpha|_{S_t}$; by continuity this holds for all $t\in I_0$. So $\Phi_\tau^*\alpha-\alpha$ vanishes on
  pairs of vectors tangent to the surfaces, i.e. it is $ds\wedge\eta$ for a 1-form $\eta$, and with $\Phi_\tau^*ds=ds$:
  $\Phi_\tau^*\Omega=ds\wedge\Phi_\tau^*\alpha=\Omega$. Hence $\operatorname{div}u=0$.
- *Flux function.* $B\times u=D\,B\times(\nabla s\times B)/|B|^2=D\,\nabla s=\nabla\psi$. Then
  $0=\operatorname{curl}(B\times u)=[u,B]+(\operatorname{div}u)B-(\operatorname{div}B)u=[u,B]$.
- *No zero.* $|u|^2=(C^2+D^2|\nabla s|^2)/|B|^2$ vanishes at a point of $S_t$ only if $u\equiv0$ on $S_t$. For $t_n\in G$, $t_n\to t$, the
  orbits on $S_{t_n}$ are loops of class $\ell\ne0$ of length $\int_0^{2\pi}|u|\,d\tau$, and the lengths of non-contractible loops on the
  tori near $S_t$ are bounded below; so $u\not\equiv0$ on $S_t$.
- *The form $\beta$.* $L_u\beta=i_ui_J\Omega+dC$. On vectors tangent to $S_t$ both terms vanish ($J$, $u$ are tangent and $C$ is a
  function of $s$). So $L_u\beta=\big((J\times u)\cdot\nu+C'\big)ds$. Decompose $J=|B|^{-2}\big((J\cdot B)B-\tilde p'\,T\big)$, using
  $J\cdot T=\nabla s\cdot(B\times J)=-\tilde p'|\nabla s|^2$; with $B\times T=|B|^2\nabla s$ this gives $J\times u=\kappa\,\nabla s$ with $\kappa$ as stated. Next,
  $|B|^2B(\kappa)+\kappa\,B(|B|^2)=D\,B(J\cdot B)=D\,J(|B|^2)$ by O9.1(3) (which needs only force balance), and
  $D\,J(|B|^2)=|B|^{-2}\big(D\,(J\cdot B)\,B(|B|^2)-\tilde p'\,D\,T(|B|^2)\big)=\kappa\,B(|B|^2)$, because $u(|B|^2)=0$ says $D\,T(|B|^2)=-C\,B(|B|^2)$. So
  $B(\kappa)=0$. Finally, for an orbit $O$ of $u$ on $S_t$ (a loop of class $\ell$), as in O9.4(2):
  $2\pi C'(t)=\oint_Oi_\nu d\beta=\int_0^{2\pi}\Omega(J,\nu,u)\,d\tau=-\int_0^{2\pi}(J\times u)\cdot\nu\,d\tau=-\int_0^{2\pi}\kappa\,d\tau$.

(3) $\kappa$ is continuous and constant along field lines, hence constant on every torus with a dense field line, hence
(density) on every torus $S_t$, $t\in I_0$. So $\kappa$ equals its orbit average $-C'$, and $L_u\beta=0$.

(4) Let $G_\ell$ be the set of $t\in I_0$ at which the field is quasisymmetric with a representation of class $\ell$. The
countably many closed sets $\overline{G_\ell}$ cover $I_0$, so by Baire's theorem $\bigcup_\ell\operatorname{int}\overline{G_\ell}$ is dense in $I_0$; and $G_\ell$ is dense in
every interval $I'\subset\operatorname{int}\overline{G_\ell}$. $\square$

*Comments.* (a) This is, in substance, Theorem 9.14 of the paper cited at the start of this section (as summarised
there), proved here for the brief's surface-wise hypothesis. Force balance enters only in the last bullet; the
properties (H1), (H2), (H4), $B\times u=\nabla\psi$, $u\cdot\nabla|B|=0$ use only the Boozer angles. (b) Part 2 isolates exactly what can
fail on a band of closed field lines: the normal component $(\kappa+C')\,ds$ of $L_u\beta$, where $\kappa$ is constant along the field
lines and $\kappa+C'$ has zero average along the orbits of $u$. Tests 2 and 3 live in this regime. (c) Where $\nabla p\ne0$ the
field of O9.7 is the circle field of O9.5(2): $u=aB+cJ$ with $c=-D/\tilde p'$ and $a=-C'/\tilde p'$, and $\kappa=-C'$ is the affine
current condition (AC) in the form $D\,J\cdot B=-C'|B|^2-\tilde p'C$. (d) *Where the helicity class can change.* The
functions $C,D$ and the field $u=u^{(\ell)}$ of part 2 are defined for every class $\ell$ on any band all of whose tori have
closed $\beta|_{S_t}$, $\gamma|_{S_t}$, and they are linear in $\ell$; since $\int_{S_t}\beta\wedge\gamma=\int_{S_t}|B|^2\alpha\ne0$ equals the determinant of the period
matrix of $(\beta,\gamma)$, the fields $u^{(\ell')},u^{(\ell'')}$ of two independent classes are linearly independent at every point.
If the hypothesis of the proposition holds with class $\ell'$ on $(t_1,t_*)$ and with an independent class $\ell''$ on $(t_*,t_2)$,
then by continuity both fields annihilate $|B|$ on $S_{t_*}$, so $|B|$ is constant on $S_{t_*}$: *between adjacent bands the
helicity class can change only across a torus of constant field strength.*

*Remark (analytic fields; not used elsewhere).* If $B$ is real analytic on a toroidal region, the lattice of O9.4(1)
depends analytically on the level (analytic implicit function theorem), so $u_\ell$ and $\Theta_\ell$ are analytic, and
$\Theta_\ell=0$ on an open subset implies $\Theta_\ell=0$ on all of $W$: the symmetry-field form of quasisymmetry propagates through
a toroidal region of an analytic equilibrium. For smooth fields it does not (test 4: there $\Theta_\ell$ vanishes on the
shell and is flat at its boundary). I did not write out the analytic dependence in detail.

**Proposition O9.10 (the symmetry field at the axis: winding and linking of its orbits).** Setting of O9.7
with $I_0=(0,c')$ for some $c'>0$ (quasisymmetry with one class $\ell$ on a dense set $G$ of labels near the axis; by
O9.11(1) and O9.12 below this holds for **every** quasisymmetric filling, with $G=I_0$), so that
$u=(C(s)B+D(s)\,\nabla s\times B)/|B|^2$ on $W=\{0<s<c'\}$ with the properties of O9.7(1), (2). Let $N_\Gamma\subset U$ be a tubular
neighbourhood of $\Gamma$; for small $t$ the torus $S_t$ lies in $N_\Gamma$ (the surfaces shrink to the axis), and
$H_1(N_\Gamma)=\mathbb Z\,[\Gamma]$ with $\Gamma$ oriented by $B$. Let $m\in\mathbb Z$ be defined by $\ell=m[\Gamma]$ in $H_1(N_\Gamma)$: the number of times an
orbit of $u$ near the axis runs around the long way. Consider the additional assumption

> **(A)** after a reparametrisation $s\mapsto f(s)$, $f'>0$ (which changes neither the surfaces, nor the Boozer angles,
> nor $u$: $D$ is replaced by $D/f'$), the label extends to a smooth function on a neighbourhood of $\Gamma$ in $U$ with
> $s=0$ and $ds=0$ on $\Gamma$ and with Hessian positive definite on the normal planes of $\Gamma$.

1. *(Extension.)* Under (A), $C$ and $D$ extend to smooth functions on $[0,c')$, and $u$ extends to a smooth vector
   field on $W\cup\Gamma$ with $u|_\Gamma=C(0)\,B/|B|^2$ and $C(0)=\frac{m}{2\pi}\oint_\Gamma|B|\,dl$. If $m=0$, then $D(0)\ne0$ and
   $\nabla_vu=D(0)\,(\operatorname{Hess}s\,v)\times B/|B|^2$ on $\Gamma$.
2. *(Winding.)* Assume that $u$ extends to a $C^1$ vector field on $W\cup\Gamma$, and that (A) holds or (H3) holds on $W$
   (for instance by O9.7(3)). Then
   $$m=\pm1 .$$
   Consequently $u\ne0$ on $\Gamma$, the axis is an orbit of $u$ of least period $2\pi$, $|B|$ is constant on $\Gamma$, and the
   circle action generated by $u$ is free on $\Gamma$ and on the tori $S_t$, $t\in G$. In particular there is no
   quasi-poloidal filling ($m=0$), and the hypotheses "$C_0\ne0$" and "$m=1$" of O5.4 and O6 hold.
3. *(Linking.)* Under the hypotheses of part 2: $\nabla p=0$ on $\Gamma$; the curvature vector of $\Gamma$ is $\nabla|B|/B_0$ ($B_0$ the
   constant value of $|B|$ on $\Gamma$) and **vanishes nowhere**; the linearised flow $d\Phi_\tau$ maps the rectifying plane of $\Gamma$
   (spanned by tangent and binormal) at $x_0$ to the rectifying plane at $\Phi_\tau(x_0)$; and every orbit of $u$ in $W$ close
   to $\Gamma$ has linking number with $\Gamma$
   $$\operatorname{lk}(\text{orbit},\Gamma)=m\cdot\operatorname{SL}(\Gamma),$$
   where $\operatorname{SL}(\Gamma)$ is the self-linking number of $\Gamma$ (the linking number of $\Gamma$ with its push-off along the binormal,
   or equivalently along the principal normal; defined because the curvature does not vanish). In Boozer angles
   on $S_t$ whose first coordinate loop is a meridian and whose second is a longitude that does not link $\Gamma$, this
   reads $(|M|,|N|)=(1,|\operatorname{SL}(\Gamma)|)$: **the helicity of the symmetry is the self-linking number of the axis.** In
   particular conclusion 1 implies $N=0$ in such angles, and the symmetry is of quasi-axisymmetric type exactly
   when the binormal framing of the axis is unlinked.

(A) holds, for example, if the pressure, or any smooth function on $U$ that is constant on the flux surfaces, has
a transversally non-degenerate extremum along $\Gamma$: if $f$ is such a function, it is constant on $\Gamma$ (every point
of $\Gamma$ is a limit of points of $S_t$, $t\to0$), $\sigma=\pm(f-f|_\Gamma)$ is positive near $\Gamma$ off $\Gamma$ with $d\sigma\ne0$ there (Morse–Bott
lemma), so $\sigma$ is a function of $s$ with non-vanishing derivative, i.e. a reparametrised label. (A) is **not** implied
by the hypotheses of the theorem: for $B=e_\varphi/R$ and the label $s=(q-1)^4+z^4$ (the brief's Example with another
family of tori of revolution; by inspection a quasisymmetric filling) the level curves are not asymptotically
ellipses, so no label has a non-degenerate Hessian. There $u=R\,e_\varphi$ is smooth all the same; so (A) is sufficient
for the extension, not necessary.

*Proof.* (1) By the Morse–Bott lemma (quoted) there are coordinates $(z,x,y)\in\mathbb R/2\pi\mathbb Z\times D_\rho$ on a neighbourhood of
$\Gamma=\{x=y=0\}$ with $s=x^2+y^2=r^2$ (the normal bundle of $\Gamma$ is trivial); orient $z$ so that $B^z>0$ on $\Gamma$, and let
$(r,\vartheta)$ be polar coordinates. For small $t$, $S_t=\{r=\sqrt t\}$. A basis of $H_1(S_t)$ is given by the meridian
$\mu$: $\vartheta\mapsto(z_0,\sqrt t\cos\vartheta,\sqrt t\sin\vartheta)$ and the longitude $\lambda$: $z\mapsto(z,\sqrt t\cos\vartheta_0,\sqrt t\sin\vartheta_0)$, and $\ell=n\mu+m\lambda$ with the
$m$ defined above ($\mu$ bounds in $N_\Gamma$, $\lambda$ is homotopic to $\Gamma$).

I use twice: *if $g$ is a smooth function of $(x,y)$, its angular mean $\bar g(r)=\int_0^{2\pi}g(r\cos\vartheta,r\sin\vartheta)\,d\vartheta$ is a
smooth even function of $r$, hence $\bar g(r)=\phi(r^2)$ with $\phi$ smooth* (Whitney's theorem on even functions, quoted).

*The function $C$.* $\beta$ is a smooth 1-form whose restriction to every $S_t$ is closed (O9.7(1)). By Stokes,
$\oint_\mu\beta=\int_{\{z=z_0,\,r\le\sqrt t\}}d\beta=\int_0^{\sqrt t}\bar g(r)\,r\,dr=\tfrac12\int_0^t\phi(\tau)\,d\tau$, where $d\beta|_{z=z_0}=g\,dx\wedge dy$: smooth in $t\in[0,\rho^2)$,
zero at $t=0$. Since $\beta|_{S_t}$ is closed, $\oint_\lambda\beta$ does not depend on $\vartheta_0$, so
$\oint_\lambda\beta=\frac1{2\pi}\int_0^{2\pi}\!\!\int_0^{2\pi}\beta_z(z,r\cos\vartheta,r\sin\vartheta)\,d\vartheta\,dz$ at $r=\sqrt t$, again a smooth function of $t=r^2$, with value
$\oint_\Gamma\beta=\oint_\Gamma|B|\,dl$ at $t=0$. Hence $2\pi C=n\oint_\mu\beta+m\oint_\lambda\beta$ is smooth on $[0,\rho^2)$ and $C(0)=\frac m{2\pi}\oint_\Gamma|B|\,dl$.

*The function $D$.* For $X$ tangent to $S_t$, $\gamma(X)=\Omega(\nu,B,X)=\Omega(\nu',B,X)$ for every vector $\nu'$ with $ds(\nu')=1$ (the
difference $\nu-\nu'$ is tangent to $S_t$). Write $\Omega=\rho_0\,dz\wedge dx\wedge dy=\rho_0\,r\,dz\wedge dr\wedge d\vartheta$ with a smooth function $\rho_0\ne0$ and
take $\nu'=\partial_r/(2r)$: since $B^r=0$,
$$\gamma|_{S_t}=\tfrac12\rho_0\,\big(B^\vartheta\,dz-B^z\,d\vartheta\big),\qquad B^\vartheta=\frac{xB^y-yB^x}{r^2}.$$
So $\oint_\mu\gamma=-\tfrac12\int_0^{2\pi}(\rho_0B^z)(z_0,r\cos\vartheta,r\sin\vartheta)\,d\vartheta$ is a smooth function of $t=r^2$ with value $-\pi\rho_0B^z\ne0$ at $t=0$.
And $\oint_\lambda\gamma=\tfrac12\int_0^{2\pi}\rho_0B^\vartheta\,dz$ is independent of $\vartheta_0$ ($\gamma|_{S_t}$ is closed, O9.7(1)), so it equals
$\bar q(r)/(4\pi r^2)$ with $q(x,y)=\int_0^{2\pi}\rho_0\,(xB^y-yB^x)\,dz$; $q$ is smooth and $q(0,0)=0$, so $\bar q(r)=\phi(r^2)$ with $\phi(0)=0$,
$\phi(\tau)=\tau\phi_1(\tau)$, and $\oint_\lambda\gamma=\phi_1(t)/(4\pi)$ is smooth on $[0,\rho^2)$. Hence $2\pi D=n\oint_\mu\gamma+m\oint_\lambda\gamma$ is smooth on $[0,\rho^2)$. If
$m=0$, then $n=\pm1$ ($\ell$ is primitive: the pair $(M,N)$ is coprime and the coordinate loops of $X$ are a basis of
$H_1(S_t)$), so $D(0)=\mp\tfrac12\rho_0B^z|_\Gamma\ne0$.

*The field.* $C\circ s$ and $D\circ s$ are smooth near $\Gamma$ (the functions $\phi$ above are smooth across $0$), so the formula
defines a smooth extension of $u$; on $\Gamma$, $\nabla s=0$ and $u=C(0)B/|B|^2$. If $m=0$, then $C(0)=0$, and differentiating
the formula at a point of $\Gamma$ in a direction $v$, with $\nabla s=0$ and $C=0$ there, leaves only
$\nabla_vu=D(0)\,(\nabla_v\nabla s)\times B/|B|^2$.

(2) *Preliminaries.* The identities $\operatorname{div}u=0$, $u\cdot\nabla|B|^2=0$, $u\cdot\nabla p=0$ (and $h_uB=0$ if (H3) holds on $W$) extend
from $W$ to $W\cup\Gamma$ by continuity of $u$ and $\nabla u$. The flow of $u$ maps every $S_t$ to itself, hence $\Gamma$ to itself, is
complete on the compact sets $D_t$, preserves $\Omega$, $|B|$ and $p$, and satisfies $\Phi_{2\pi}=\mathrm{id}$ on $W\cup\Gamma$ (O9.7(2) and continuity).
So $u$ is tangent to $\Gamma$. If $u$ vanished at some point of $\Gamma$ but not identically on $\Gamma$, the orbit of a point of
$\Gamma$ where $u\ne0$ would move monotonically along $\Gamma$ without reaching the zero and could not be periodic; so
either $u\equiv0$ on $\Gamma$, or $u\ne0$ on $\Gamma$ and $\Gamma$ is one orbit, of least period $2\pi/k$ for an integer $k\ge1$. For $x\in s^{-1}(G)$
close to $x_0\in\Gamma$ the loop $\tau\mapsto\Phi_\tau(x)$, $0\le\tau\le2\pi$, has class $\ell$ and is uniformly close to $\tau\mapsto\Phi_\tau(x_0)$, hence homotopic
to it in $N_\Gamma$. So $m=0$ in the first case and $|m|=k$ in the second. Recall also (O9.7(2)) that for $t\in G$ the
orbits on $S_t$ are the curves $X(\theta_0+N\tau,\phi_0+M\tau)$ with $(N,M)$ coprime, of least period exactly $2\pi$, and that
$s^{-1}(G)$ accumulates at every point of $\Gamma$.

*Linearisation at a fixed point (Bochner's averaging, proved here for the two cases needed).* Let $K$ be the
circle $\mathbb R/2\pi\mathbb Z$ or a finite cyclic group, acting by $C^1$ diffeomorphisms $\varphi_a$ on a neighbourhood of a common
fixed point $x_0$, with $P_a=d\varphi_a(x_0)$. Put $\Psi(x)=\int_KP_a^{-1}(\varphi_a(x)-x_0)\,da$ (normalised Haar measure). Then
$d\Psi(x_0)=\mathrm{id}$ and $\Psi\circ\varphi_a=P_a\Psi$. So if $P_a=\mathrm{id}$ for all $a$, then $\Psi\circ\varphi_a=\Psi$ and, $\Psi$ being injective near $x_0$
(inverse function theorem) and $\varphi_a(x)$ staying near $x_0$ for $x$ near $x_0$ ($K$ is compact), $\varphi_a=\mathrm{id}$ near $x_0$.

*Case $m=0$.* Then $u\equiv0$ on $\Gamma$. Fix $x_0\in\Gamma$ and let $A=\nabla u(x_0)$, so $d\Phi_\tau(x_0)=e^{\tau A}$ and $e^{2\pi A}=\mathrm{id}$. I claim that
the range of $A$ is the plane $B^\perp$. Under (A) this is part 1: $Av=D(0)(Hv)\times B/|B|^2$ with $H=\operatorname{Hess}s(x_0)$, $D(0)\ne0$,
$H$ maps onto the normal plane and $w\mapsto w\times B$ is a bijection of it. Under (H3): $A\ne0$, since otherwise the
linearisation statement gives $\Phi_\tau=\mathrm{id}$ and $u=0$ near $x_0$, against O9.7(2) ("no zero"); $A$ is diagonalisable over
$\mathbb C$ with eigenvalues in $i\mathbb Z$, has trace $0$ and kills the tangent of $\Gamma$, so its eigenvalues are $0,\pm ik$ with $k\ne0$ and
its range is a plane; and $h_uB=0$ with $AB=0$ gives $A^{\mathsf T}B=0$, i.e. the range of $A$ is orthogonal to $B$. Now
differentiate $u\cdot\nabla f=0$ for $f=|B|^2$ and $f=p$ at $x_0$ in a direction $v$: since $u(x_0)=0$, $(Av)\cdot\nabla f(x_0)=0$. So
$\nabla|B|^2$ and $\nabla p$ are parallel to $B$ at $x_0$, and the component of force balance
$(B\cdot\nabla)B=\nabla(p+\tfrac12|B|^2)$ normal to $\Gamma$ reads $|B|^2\kappa\,\hat n=0$: the curvature of $\Gamma$ vanishes at $x_0$.

*Case $|m|=k\ge2$.* Then $u\ne0$ on $\Gamma$, and $\psi=\Phi_{2\pi/k}$ fixes every point of $\Gamma$, with $\psi^k=\mathrm{id}$. Fix $x_0\in\Gamma$,
$P=d\psi(x_0)$. $P\ne\mathrm{id}$: otherwise $\psi=\mathrm{id}$ near $x_0$ by the linearisation statement, but $\psi(x)\ne x$ for $x\in s^{-1}(G)$
because the least period there is $2\pi$. $P$ has finite order, so it is diagonalisable over $\mathbb C$; it fixes the
tangent of $\Gamma$ and has determinant $1$; so its eigenvalues are $1,\lambda,\bar\lambda$ with $\lambda\ne1$ (if $\lambda=1$ then $P=\mathrm{id}$), and the
range $R$ of $P-\mathrm{id}$ is a plane complementary to the tangent of $\Gamma$. For $f=|B|^2$ and $f=p$: $f\circ\psi=f$ gives
$df(x_0)\circ(P-\mathrm{id})=0$, so $df(x_0)$ vanishes on $R$; and it vanishes on the tangent of $\Gamma$ because $u\cdot\nabla f=0$ and $u(x_0)\ne0$ is
tangent to $\Gamma$. So $\nabla|B|^2=0$ and $\nabla p=0$ at $x_0$, and force balance gives $(B\cdot\nabla)B=0$ there: again the curvature of
$\Gamma$ vanishes at $x_0$.

In both cases the curvature of $\Gamma$ vanishes identically, so $\Gamma$ lies on a straight line, which is impossible for
a closed curve with nowhere-zero velocity. Hence $|m|=1$. Then $u\ne0$ on $\Gamma$ with least period $2\pi$; $u=cB$ on $\Gamma$ with
$c\ne0$ and $u\cdot\nabla|B|=0$ give $B\cdot\nabla|B|=0$ on $\Gamma$; freeness on $\Gamma$ and on $s^{-1}(G)$ is the statement about least periods.

(3) *The pressure.* $p$ is smooth on $U$ and constant on every $S_t$, hence constant on $\Gamma$ (every point of $\Gamma$ is a limit
of points of $S_t$, $t\to0$). Suppose $\nabla p(x_0)\ne0$ for some $x_0\in\Gamma$, and let $y(\varepsilon)=x_0+\varepsilon\nabla p(x_0)$; then $p(y(\varepsilon))$ is strictly
increasing for small $|\varepsilon|$. The function $\varepsilon\mapsto s(y(\varepsilon))$ is continuous and positive for $\varepsilon\ne0$ ($y(\varepsilon)\notin\Gamma$ because $p(y(\varepsilon))\ne p(x_0)$) and tends to $0$ as $\varepsilon\to0$ (every $D_t$ contains a
neighbourhood of $\Gamma$), so it takes every small positive value on both sides of $\varepsilon=0$: there are $\varepsilon'<0<\varepsilon$ with $y(\varepsilon)$, $y(\varepsilon')$ on the same torus,
hence with the same pressure, a contradiction. So $\nabla p=0$ on $\Gamma$.

*The curvature.* On $\Gamma$, $|B|=B_0$ is constant (part 2), so $(B\cdot\nabla)B=B_0^2\,k$ with $k$ the curvature vector of $\Gamma$, and force
balance $(B\cdot\nabla)B=\nabla p+\tfrac12\nabla|B|^2$ gives $k=\nabla|B|/B_0$. From $|B|\circ\Phi_\tau=|B|$: $d|B|_{\Phi_\tau(x_0)}\circ d\Phi_\tau(x_0)=d|B|_{x_0}$, and $d\Phi_\tau(x_0)$ is
invertible; so $d|B|$ vanishes at one point of the orbit $\Gamma$ only if it vanishes on all of $\Gamma$, which would make $\Gamma$
straight. Hence $k\ne0$ everywhere, the Frenet frame $(\hat t,\hat n,\hat b)$ is defined on $\Gamma$, and $\ker d|B|=\operatorname{span}(\hat t,\hat b)$ at every
point of $\Gamma$; the same identity shows that $d\Phi_\tau(x_0)$ maps this kernel at $x_0$ to the kernel at $\Phi_\tau(x_0)$.

*The linking number.* Fix $x_0\in\Gamma$, $c(\tau)=\Phi_\tau(x_0)$ (this is $\Gamma$ traversed once, in the direction of $mB$), and
$V(\tau)=d\Phi_\tau(x_0)\,\hat b(x_0)$, so $V(2\pi)=V(0)$. By the last paragraph $V(\tau)=a(\tau)\,\hat t+\lambda(\tau)\,\hat b$ at $c(\tau)$, and $\lambda(\tau)\ne0$ because $d\Phi_\tau$
is injective and maps $u(x_0)$ to $u(c(\tau))$; $\lambda(0)=1$, so $\lambda>0$. Since the flow is $C^1$,
$\Phi_\tau(x_0+\varepsilon\hat b(x_0))=c(\tau)+\varepsilon V(\tau)+o(\varepsilon)$ uniformly in $\tau\in[0,2\pi]$; and $c(\tau)+\varepsilon a(\tau)\hat t=c(\tau')+O(\varepsilon^2)$ with $\tau'=\tau+O(\varepsilon)$. So the
orbit of $x_0+\varepsilon\hat b(x_0)$ is, up to $o(\varepsilon)$ and a reparametrisation of degree one, the curve $c(\tau')+\varepsilon\lambda\,\hat b(c(\tau'))$: a push-off of
$\Gamma$ along the binormal by the positive length $\varepsilon\lambda$. The straight-line homotopy between the two stays at distance
$\varepsilon\lambda+o(\varepsilon)>0$ from $\Gamma$, and scaling $\lambda$ to a constant does not cross $\Gamma$ either, so the orbit has the linking number of
the binormal push-off of $c$, which is $m\operatorname{SL}(\Gamma)$. The linking number with $\Gamma$ is locally constant on the connected set
of orbits in $\{0<s<\varepsilon_0\}$. Rotating the framing by a right angle in the normal planes gives the same number for
the principal normal. For the last statement: in such angles the orbit has class $N$ times the meridian plus $M$
times a longitude that does not link $\Gamma$, so its linking number with $\Gamma$ is $\pm N$. $\square$

*Comments.* (a) The statement is the exact form of facts of the first-order near-axis theory (the strength
on the axis is constant; its first-order variation has poloidal mode number one, so that quasi-poloidal
symmetry and the helicities with $|M|\ge2$ do not occur; the number $N$ counts the turns of the normal of the axis
about the axis, i.e. the helicity is the self-linking number of the axis: E. Rodríguez, W. Sengupta, A.
Bhattacharjee, *Phases and phase-transitions in quasisymmetric configuration space*, arXiv:2202.01194, as
summarised by a web search; I did not read the paper, and state the first two facts from memory of the
classical expansion). The proof here uses no expansion: a symmetry that fixes the axis pointwise (the whole
circle if $m=0$, the cyclic group of order $|m|$ if $|m|\ge2$) acts on the normal planes by non-trivial rotations in
suitable coordinates, so no invariant function has a transverse gradient on the axis; and by force balance the
transverse gradient of $p+\frac12|B|^2$ is the curvature of the axis. (b) In Boozer angles on $S_t$ whose first
coordinate loop is a meridian, $m=\pm M$: part 2 says $M=\pm1$. Part 3 determines $N$ (for the longitude that does not
link $\Gamma$) from the axis alone. So the topological type of the symmetry is decided by the axis curve, and the
topological content of conclusion 2 ($N=0$: for a rotation the orbits near $\Gamma$ do not link $\Gamma$) is reduced to
"$\operatorname{SL}(\Gamma)=0$", which O9.10 does **not** prove: closed curves with non-vanishing curvature and $\operatorname{SL}\ne0$ exist, and
excluding them is part of conclusion 1. (c) *Hypotheses.* Force balance: only its normal component on the axis, and "$p$ is constant
on flux surfaces" (O9.7(1)). Quasisymmetry on a dense set of tori accumulating at the axis: essential. Closed
axis: essential, and only through "a closed curve is not straight"; for a straight periodic cylinder the screw
pinch has symmetry fields $n\,\partial_\vartheta+m\,\partial_z$ of every class. Flatness: only through the same sentence; for a curved metric
the argument shows that $\Gamma$ is a geodesic unless $|m|=1$. Smoothness: (A), or a $C^1$ extension of $u$ together with
(H3). (d) *Tests.* Tests 1–3: one torus is not enough; the argument needs tori accumulating at the axis. Tests
10, 11: the proposition uses first-order information at the axis and concludes nothing about the shape of
the axis. Test 9: see (c). Test 12: no Killing identity is claimed.

**Proposition O9.11 (conclusion 3 of the theorem, and conclusion 6 on bands with dense irrational tori).**

1. *(Conclusion 3; no quasisymmetry needed.)* Let $U,\Gamma,B,p,s$ satisfy the brief's conditions on equilibrium,
   non-zero field, axis and regular flux label, and let every flux surface $S_t$ with small $t$ have Boozer angles
   (as in every quasisymmetric filling). Then $p$ is constant on these surfaces, $\nabla p=0$ on $\Gamma$, and at every point of
   $\Gamma$ the component of $\nabla|B|$ normal to $\Gamma$ is $|B|\,k$, with $k$ the curvature vector of $\Gamma$. Consequently there is $t_0>0$
   such that $|B|$ is not constant on $S_t$ for every label $t\le t_0$: this is conclusion 3 of the theorem.
2. *(Conclusion 6 on a band.)* Let $u$ satisfy (H1)–(H3) on a band $W=s^{-1}(I_0)$, and let the set of $t\in I_0$ for which $u$ and
   $B$ are linearly independent somewhere on $S_t$ be dense in $I_0$ (true in the setting of O9.7(3): on a torus with a
   dense field line the closed orbits of $u$ are not field lines). If $\operatorname{curl}B=\lambda B$ on $W$ for a function $\lambda$, then $\lambda=L(s)$
   with $L$ smooth on $I_0$.

*Proof.* (1) On a surface with Boozer angles $\beta|_{S_t}$ has constant coefficients, so it is closed, $J$ is tangent to
$S_t$, $\nabla p=J\times B$ is normal to $S_t$, and $p$ is constant on $S_t$ (first lines of the proof of O9.7(1)). Then $\nabla p=0$ on $\Gamma$ by
the argument "the pressure" in the proof of O9.10(3), which uses nothing else. On $\Gamma$ force balance reads
$(B\cdot\nabla)B=\tfrac12\nabla|B|^2$; with $B=|B|\hat t$ the left side is $|B|^2k+|B|(\hat t\cdot\nabla|B|)\,\hat t$, so the normal component of $\nabla|B|$ is $|B|\,k$. A
closed curve is not straight, so $k(x_1)\ne0$ for some $x_1\in\Gamma$; put $\hat n=k/|k|$ there. Then $g(\varepsilon)=|B|(x_1+\varepsilon\hat n)$ has
$g'(0)=|B|\,|k|>0$, so $g$ is strictly increasing on some $[-\varepsilon_0,\varepsilon_0]$, and $x_1+\varepsilon\hat n\notin\Gamma$ for $0<|\varepsilon|\le\varepsilon_0$ if $\varepsilon_0$ is small ($\Gamma$ is an
embedded curve, tangent to $\hat t\perp\hat n$ at $x_1$). The function $\sigma(\varepsilon)=s(x_1+\varepsilon\hat n)$ is continuous and positive for $\varepsilon\ne0$ and tends
to $0$ as $\varepsilon\to0$ (every $D_t$ contains a neighbourhood of $\Gamma$). Let $t_0=\min(\sigma(\varepsilon_0),\sigma(-\varepsilon_0))$. For every label $t\le t_0$ there are
$\varepsilon\in(0,\varepsilon_0]$ and $\varepsilon'\in[-\varepsilon_0,0)$ with $\sigma(\varepsilon)=\sigma(\varepsilon')=t$: two points of $S_t$ with $g(\varepsilon)>g(0)>g(\varepsilon')$.

(2) $u$ preserves $\Omega$ and $\beta$, hence $d\beta=i_J\Omega$ and $J$: $[u,J]=0$. With $J=\lambda B$ and $[u,B]=0$ this is $(u\cdot\nabla\lambda)\,B=0$. Also
$0=\operatorname{div}J=B\cdot\nabla\lambda$. So $d\lambda$ vanishes on $u$ and $B$; $\lambda=J\cdot B/|B|^2$ is smooth; on a torus $S_t$ on which $u$ and $B$ are
independent at one point they are independent everywhere ($B\times u=\nabla\psi=\psi'(s)\nabla s$ by Lemma S1, and $\nabla s\ne0$), so $\lambda$ is constant
on $S_t$. By density and continuity $\lambda$ is constant on every $S_t$, $t\in I_0$, and a smooth function that is constant on the
connected levels of the submersion $s$ is a smooth function of $s$. $\square$

*Comments.* (a) Part 1 is soft: it uses force balance on the axis, the closure of the axis, and the Boozer
angles only through "$p$ is a flux function near the axis"; it does not use that $|B|$ is quasisymmetric. So
conclusion 3 carries no information about the symmetry, and the brief's remark that surfaces of constant
strength stay away from the axis holds for every filling with pressure constant on the flux surfaces.
(b) Part 2 does not cover bands on which $u$ is parallel to $B$ ($\psi'\equiv0$, all field lines closed and equal to the
orbits of $u$); there conclusion 6 needs the rotation. (c) Tests: part 1 concerns a neighbourhood of the axis
and claims no symmetry (tests 1–3, 10, 11 are not touched; the fillings of tests 2, 3 with one quasisymmetric
torus also have non-constant strength near the axis, as they must if their pressure is a flux function there).
Part 2 uses (H) and claims no isometry (tests 7–9, 12 are not touched).

**Proposition O9.12 (the helicity class is constant wherever the strength varies; it is automatic near the
axis).** Let $U,\Gamma,B,p,s$ be a quasisymmetric filling and $I\subset s(V)$ an open interval such that $|B|$ is not constant on
$S_t$ for every $t\in I$. Identify the tori $S_t$, $t\in I$, by the flow of $\nu=\nabla s/|\nabla s|^2$. Then there is a primitive class $\ell$
such that for **every** $t\in I$ the field has a quasisymmetric representation $(X,M,N,b)$ on $S_t$ whose loop
$\tau\mapsto X(N\tau,M\tau)$ has class $\ell$. Consequently:

1. the hypothesis of O9.7 holds on $I$ with $G=I$, so the field $u=(C(s)B+D(s)\nabla s\times B)/|B|^2$ of O9.7(2) is defined on
   $s^{-1}(I)$, with (H1), (H2), (H4), $u\cdot\nabla|B|=0$, and with (H3) if the tori with a dense field line are dense in $I$;
2. by O9.11(1) this applies to $I=(0,t_0)$: **near the axis every quasisymmetric filling has one helicity class and
   the field $u$**, so the hypothesis "one class $\ell$ on a dense set of labels near the axis" of O9.10 is always
   satisfied;
3. the set $Z$ of labels $t$ for which $|B|$ is constant on $S_t$ is closed in $s(V)$, and the class is constant on every
   component of its complement: the helicity can change only across $Z$ (this sharpens comment (d) of O9.7).

*Proof.* Let $t\in I$ and let $(X,M,N,b)$ be a representation on $S_t$; $b$ is smooth, periodic and not constant. By Sard's
theorem $b$ has a regular value $c$ in the interior of its range. Then $c$ is a regular value of $|B|\,|_{S_t}$ (because
$d(|B|\circ X)=b'\cdot(M\,d\theta-N\,d\phi)$), and the level set $\{x\in S_t:|B|(x)=c\}$ is a non-empty finite union of curves
$\tau\mapsto X(\theta_0+N\tau,\phi_0+M\tau)$, each a closed curve of class $\pm\ell_t$, where $\ell_t$ is the class of $\tau\mapsto X(N\tau,M\tau)$. So $\pm\ell_t$ is determined by
the function $|B|$ on $S_t$: it is the class of the components of any regular level set of $|B|\,|_{S_t}$ in the interior of
the range (on a torus with a representation, every component of such a level set is one of the lines above,
for the representation at hand).

Let $\phi^\varepsilon$ be the flow of $\nu$ and $f_\varepsilon=|B|\circ\phi^\varepsilon$ on $S_t$, a smooth family of functions on a compact surface. Since $c$ is a
regular value of $f_0$, it is a regular value of $f_\varepsilon$ for small $|\varepsilon|$, and the level sets $f_\varepsilon^{-1}(c)$ are isotopic to
$f_0^{-1}(c)$ in $S_t$ (the set $\{(x,\varepsilon):f_\varepsilon(x)=c\}$ is a compact family of curves on which $\varepsilon$ is a submersion). So the components of
$\{|B|=c\}\cap S_{t+\varepsilon}$ have class $\pm\ell_t$. By the first paragraph applied to $S_{t+\varepsilon}$ (where $c$ is a regular value in the interior
of the range, the level set being a non-empty union of curves on which $d|B|\ne0$) they have class $\pm\ell_{t+\varepsilon}$. Hence
$\ell_{t+\varepsilon}=\pm\ell_t$ for small $|\varepsilon|$: the unordered pair $\pm\ell_t$ is locally constant, hence constant, on the interval $I$. Finally the
sign can be changed at will: $(X,-M,-N,b(-\,\cdot\,))$ is a representation whenever $(X,M,N,b)$ is. This proves the first
statement. (1) is O9.7 with $G=I$. (2) By O9.11(1), $|B|$ is not constant on $S_t$ for $t\le t_0$. (3) If $|B|$ is constant on
$S_{t_n}$ and $t_n\to t$ in $s(V)$, then $|B|$ is constant on $S_t$ by continuity (every point of $S_t$ is a limit of points of the
$S_{t_n}$, and the constants converge); so $Z$ is closed, and the first statement applies to each component of the
complement. $\square$

*Comments.* (a) This closes part (b) of gap G10 (a varying helicity class) near the axis and on every interval
of labels without a surface of constant strength; what remains of (b) is the behaviour across $Z$. With O9.11(1)
it makes O9.10 a statement about every quasisymmetric filling that satisfies (A). (b) The proof uses
quasisymmetry on **every** surface of $I$, not on a dense set: the class is read off from the level curves of $|B|$ on
each torus. It uses no force balance. (c) Tests 1–3 (one torus) and test 4 (a shell) are not touched: the
statement is about intervals of labels on all of which the hypothesis holds, and it produces the field $u$ but
no isometry.

**Proposition O9.13 (winding and linking from the level sets of the strength; no assumption on the label).** Let
$U,\Gamma,B,p,s$ be a quasisymmetric filling, $t_0$ as in O9.11(1), $\ell$ the helicity class on $(0,t_0)$ (O9.12), $N_\Gamma$ a tubular
neighbourhood of $\Gamma$ and $m$ the integer with $\ell=m[\Gamma]$ in $H_1(N_\Gamma)$, as in O9.10. No extension of the label or of $u$ to the
axis is assumed.

1. If $|B|$ is not constant on $\Gamma$, then $m=0$: the helicity class near the axis is the meridian class.
   Equivalently: if $m\ne0$, then $|B|$ is constant on $\Gamma$.
2. If $|B|$ is constant on $\Gamma$ and the curvature of $\Gamma$ has no zero, then $m=\pm1$, and for small $t$ every curve
   $\tau\mapsto X(\theta_0+N\tau,\phi_0+M\tau)$ on $S_t$ (every orbit of $u$) has linking number $\pm\operatorname{SL}(\Gamma)$ with $\Gamma$.
3. If $|B|$ is not constant on $\Gamma$, then the curvature of $\Gamma$ vanishes at some point at which $|B|\,|_\Gamma$ is maximal and at
   some point at which it is minimal.

**Corollary.** *If the curvature of the axis of a quasisymmetric filling has no zero, then $|B|$ is constant on the
axis, $M=\pm1$ and $|N|=|\operatorname{SL}(\Gamma)|$ (in Boozer angles on $S_t$, $t$ small, whose first loop is a meridian and whose second does
not link $\Gamma$).* No assumption on the label, no symmetry field.

So a quasisymmetric filling is in one of three cases: (i) $|B|$ varies along the axis, the class near the axis is
the meridian class, and the curvature of the axis vanishes at a maximum and at a minimum of $|B|$ along it;
(ii) $|B|$ is constant on the axis, whose curvature has a zero; (iii) $|B|$ is constant on the axis, the curvature
has no zero, $M=\pm1$ and $|N|=|\operatorname{SL}(\Gamma)|$. O9.14 below shows that (i) never occurs and that $m\ne0$ in case (ii); O9.10 and O9.14(5) show that under assumption (A), or the weaker (A′), only (iii) occurs. The theorem says that
only (iii) occurs, with $\operatorname{SL}(\Gamma)=0$. (The vanishing of the curvature at the extrema of the strength on the axis in
case (i) is, as far as I remember, the known first-order condition for near-axis fields with poloidally closed
contours of the strength; I did not check the literature.)

*Topological lemma.* For small $t$ the inclusion $S_t\subset N_\Gamma\setminus\Gamma$ induces an isomorphism $H_1(S_t)\to H_1(N_\Gamma\setminus\Gamma)\cong\mathbb Z^2$ (generated by
a longitude and by a small meridian circle of $\Gamma$; the coefficient of the latter is the linking number with $\Gamma$).
In particular a non-zero class of $H_1(S_t)$ is not null-homologous in $N_\Gamma\setminus\Gamma$, and the *meridian class* (the primitive
class with $m=0$) has linking number $\pm1$ with $\Gamma$. *Proof.* Take tubes $T_\rho$, $T_R$ around $\Gamma$ of radii $\rho<R$ with $T_\rho$ in the
interior of $D_t$ and $T_R\subset N_\Gamma$ outside $D_t$ (possible for small $t$). The region between them is $T^2\times[0,1]$, and
$D_t$ minus the open tube of radius $\rho$ is a compact region in it with boundary $T_\rho\sqcup S_t$; so $S_t$ is homologous to $\pm T_\rho$,
the projection $S_t\to T^2$ has degree $\pm1$, and a map of degree $\pm1$ between tori is surjective on $\pi_1$, hence an
isomorphism on $H_1\cong\mathbb Z^2$. $\square$

*Proof.* I use from the proof of O9.12: for $t<t_0$ and a regular value $c$ of $|B|\,|_{S_t}$, every component of the level set
$\{|B|=c\}\cap S_t$ is a closed curve of class $\pm\ell$ in $H_1(S_t)$, and all curves of class $\ell$ of the form in part 2 are isotopic on
$S_t$ (translations in the Boozer angles). By Sard's theorem almost every $c$ is a regular value. I also use: every
$D_t$ contains a neighbourhood of $\Gamma$; for every neighbourhood $W'$ of $\Gamma$, $D_t\subset W'$ for small $t$; and $s>t$ on $V\setminus D_t$.

(1) Let $x_1\in\Gamma$ with $\hat t\cdot\nabla|B|(x_1)\ne0$. Then the level sets of $|B|$ near $x_1$ are transverse to $\Gamma$: there are a neighbourhood
$Q$ of $x_1$, contractible and contained in $N_\Gamma$, and coordinates $(y_1,y_2,y_3)$ on $Q$ with $y_1=|B|-|B|(x_1)$ and
$\Gamma\cap Q=\{y_2=y_3=0\}$, $Q=\{|y_1|<\varepsilon,\ y_2^2+y_3^2<\rho^2\}$. For small $t$, $D_t\cap Q\subset\{y_2^2+y_3^2<\rho^2/4\}$. Fix such a $t<t_0$ and a regular value $c$ of
$|B|\,|_{S_t}$ with $|c-|B|(x_1)|<\varepsilon$, and let $\Delta_c=\{y_1=c-|B|(x_1)\}$, a disc meeting $\Gamma$ in its centre. On a radius of $\Delta_c$ the
function $s$ tends to $0$ at the centre and is larger than $t$ near the outer end, so $\Delta_c\cap S_t\ne\emptyset$; and $\Delta_c\cap S_t$ is closed in
$\{|B|=c\}\cap S_t$ and open in it (it is its intersection with the open set $Q$, and stays away from the boundary of $\Delta_c$).
So $\Delta_c\cap S_t$ contains a full component of the level set, a closed curve of class $\pm\ell$ which lies in the
contractible set $Q\subset N_\Gamma$. Hence $\ell$ maps to $0$ in $H_1(N_\Gamma)$: $m=0$.

(2) By O9.11(1), $\nabla|B|=|B|\,k\ne0$ on $\Gamma$, with $k$ the curvature vector. In Frenet tubular coordinates
$x=\gamma(l)+x_n\hat n(l)+x_b\hat b(l)$ one has $\partial|B|/\partial x_n=B_0\kappa>0$ on $\Gamma$, so $(l,y,x_b)$ with $y=|B|-B_0$ are coordinates on a neighbourhood
$N'=\{|y|<\varepsilon,|x_b|<\rho\}\subset N_\Gamma$ of $\Gamma=\{y=0,x_b=0\}$. The level sets $A_c=\{y=c-B_0\}$ are annuli with core curves $\Gamma_c=\{y=c-B_0,\ x_b=0\}$; for
$c\ne B_0$ the curve $\Gamma_c$ is a push-off of $\Gamma$ along $\pm\hat n$ by a nowhere-zero length, so $\operatorname{lk}(\Gamma_c,\Gamma)=\operatorname{SL}(\Gamma)$, and $A_c\cap\Gamma=\emptyset$.
Fix $t<t_0$ so small that $D_t\subset\{|y|<\varepsilon/2,|x_b|<\rho/2\}$, then $\delta>0$ with $\{|y|<\delta,|x_b|<\delta\}\subset D_{t/2}$, then a regular value $c$ of $|B|\,|_{S_t}$
with $0<|c-B_0|<\delta$. Then $S_t\subset N'$, so $\{|B|=c\}\cap S_t=A_c\cap S_t$: a finite union of disjoint closed curves in the annulus
$A_c$, each of class $\pm\ell$ in $H_1(S_t)$. On $A_c$, $s\le t/2$ on the core $\Gamma_c$ and $s>t$ on $\{|x_b|\ge\rho/2\}$. If every component of $A_c\cap S_t$ were
null-homotopic in $A_c$, each would bound a disc in $A_c$; the core and the circle $\{x_b=\rho/2\}$ are not contained in such
discs (they are not null-homotopic), and the complement of finitely many discs in an annulus is connected, so
there would be a path in $A_c$ from the core to $\{x_b=\rho/2\}$ that avoids $S_t$, although $s-t$ changes sign along it.
So some component $c_1$ is an essential simple closed curve of the annulus $A_c$, hence isotopic in $A_c$ to the core
$\Gamma_c$ with one of its orientations. Therefore $\pm\ell=[c_1]=\pm[\Gamma]$ in $H_1(N_\Gamma)$, i.e. $m=\pm1$, and $\operatorname{lk}(c_1,\Gamma)=\pm\operatorname{lk}(\Gamma_c,\Gamma)=\pm\operatorname{SL}(\Gamma)$ because
the isotopy stays in $A_c$, which does not meet $\Gamma$. The curves of part 2 are isotopic on $S_t$ to $c_1$ or to its
reverse.

(3) Let $|B|$ be not constant on $\Gamma$, $B_{\max}=\max_\Gamma|B|$, $\Gamma_{\max}\subset\Gamma$ the (closed, proper) subset where it is attained, and suppose
that the curvature vector $k$ is non-zero at every point of $\Gamma_{\max}$. At these points $\hat t\cdot\nabla|B|=0$, so $\nabla|B|=|B|k\ne0$ (O9.11(1)).
Cover $\Gamma_{\max}$ by finitely many disjoint open arcs $a_i$ of $\Gamma$ whose closures are disjoint and on which $k\ne0$, and take
disjoint Frenet boxes $Q_i=\{\gamma(l)+x_n\hat n+x_b\hat b:\ l\in a_i,\ |x_n|,|x_b|<\rho\}\subset N_\Gamma$ with $\rho$ so small that $\partial|B|/\partial x_n>0$ on $Q_i$. Since
$\max|B|<B_{\max}$ on the compact set $\Gamma\setminus\bigcup a_i$, and all points of $D_t$ are close to $\Gamma$ for small $t$, one has
$\{|B|>B_{\max}\}\cap D_t\subset\bigcup_iQ_i$ for small $t$. On $S_t$ the strength is $b(M\theta-N\phi)$; let $c_t$ be a line $\{M\theta-N\phi=\chi_0\}$ with $b(\chi_0)=\max b$: a
closed curve of class $\pm\ell$ on which $|B|=\max_{S_t}|B|$. As in the proof of O9.11(1), for $x_3\in\Gamma_{\max}$ the ray $x_3+\varepsilon\hat n$, $\varepsilon>0$,
meets $S_t$ at a point with $|B|>B_{\max}$ (for small $t$); so $\max_{S_t}|B|>B_{\max}$, and the connected curve $c_t$ lies in
$\{|B|>B_{\max}\}\cap Q_i$ for one $i$. In $Q_i$ move every point of $c_t$ along the $x_n$-direction up to the slice $\{x_n=\rho'\}$, $\rho'<\rho$
close to $\rho$: $|B|$ increases along the way, so the homotopy stays in $\{|B|>B_{\max}\}$, which does not meet $\Gamma$; and the
slice is a rectangle that does not meet $\Gamma$. So $c_t$ is null-homotopic in $N_\Gamma\setminus\Gamma$, which contradicts the lemma,
because its class $\pm\ell$ in $H_1(S_t)$ is not zero. Hence $k=0$ somewhere on $\Gamma_{\max}$. The same argument with $-\hat n$, the
minimum and $\{|B|<B_{\min}\}$ gives a zero of $k$ on $\Gamma_{\min}$. The corollary follows from parts 3 and 2. $\square$

*Comments.* (a) The proof uses the hypothesis of the theorem directly (level curves of $|B|$ on each torus are
closed curves of one class), force balance only through O9.11(1), and plane topology; no field $u$, no
regularity of the label. (b) What it does not give: the exclusion of cases (i) and
(ii). Case (i) is excluded by O9.14 below, case (ii) by O9.10 under (A) and by O9.14(5) under (A′). For (i) see the heuristic in §12.3, item 9: first-order information excludes the meridian class only
if the cross-sections of the flux tubes do not degenerate. (c) Tests: as for O9.10; in particular nothing is
claimed about the shape of the axis (tests 10, 11), and the argument needs all tori near the axis (tests
1–3).

**Proposition O9.14 (no meridian class; the strength is constant on the axis; a zero of the curvature needs
degenerate cross-sections).** *(Added after 18:30, later than the rest of this file; found while proofreading O9.13.
Proved by hand only.)* Let $U,\Gamma,B,p,s$ be a quasisymmetric filling, $t_0$, $\ell$, $m$, $N_\Gamma$ as in O9.13, and
$u=(C(s)B+D(s)\,\nabla s\times B)/|B|^2$ the field of O9.7(2) on $W=\{0<s<t_0\}$; it exists by O9.12(2). Recall: $\beta(u)=C(s)$,
$u\ne0$, $u\cdot\nabla|B|=0$, and for every $t<t_0$ the orbits of $u$ on $S_t$ are the curves $\tau\mapsto X(\theta_0+N\tau,\phi_0+M\tau)$: simple closed
curves of class $\ell$ and least period $2\pi$; every component of a regular level set of $|B|\,|_{S_t}$ is such an orbit.
No extension of the label or of $u$ to the axis is assumed. Write $B_0=|B|\,|_\Gamma$ (a function on $\Gamma$) and $k$ for the
curvature vector of $\Gamma$.

1. At every point of $\Gamma$ at which the derivative of $B_0$ along $\Gamma$ is not zero, $k=0$: *where the strength varies
   along the axis, the axis is straight.*
2. $\liminf_{t\to0}|C(t)|>0$.
3. $m\ne0$: the helicity class near the axis is not the meridian class (in Boozer angles whose first loop is a
   meridian: $M\ne0$; there is no quasi-poloidal filling).
4. $|B|$ is constant on $\Gamma$. So case (i) of O9.13 does not occur.
5. Consider the assumption

   > **(A′)** (bounded aspect ratio of the flux tubes) there are $K\ge1$ and radii $r(t)>0$ with
   > $\{x:\operatorname{dist}(x,\Gamma)<r(t)\}\subset D_t\subset\{x:\operatorname{dist}(x,\Gamma)\le K\,r(t)\}$ for all small $t$.

   Under (A′) the curvature of $\Gamma$ has no zero, hence (corollary of O9.13) $M=\pm1$ and $|N|=|\operatorname{SL}(\Gamma)|$: case (iii).
   (A) implies (A′) (then $c_1\operatorname{dist}^2\le s\le c_2\operatorname{dist}^2$ near $\Gamma$), and (A′) holds for the example $s=(q-1)^4+z^4$ of O9.10,
   where (A) fails. (A′) is a condition on the family of sets $D_t$ only; it involves no derivative of the label.

*Proof.* (1) Let $x_1\in\Gamma$ with $\hat t\cdot\nabla|B|(x_1)\ne0$ and suppose $k(x_1)\ne0$. By O9.11(1) the normal component of $\nabla|B|(x_1)$
is $|B|k\ne0$, so $\nabla|B|(x_1)$ is not parallel to $B(x_1)$. Take the neighbourhood $Q$ and the coordinates $(y_1,y_2,y_3)$ of
the proof of O9.13(1), with $Q$ so small that $\nabla|B|\times B\ne0$ on $Q$. Then for every level disc $\Delta_c\subset Q$ the 1-form
$\alpha=\beta|_{\Delta_c}$ has no zero (it vanishes at a point only if $B$ is normal to $\Delta_c$ there, i.e. parallel to $\nabla|B|$). By that
proof, for small $t$ and a regular value $c$ the disc $\Delta_c$ contains a full component $c_1$ of $\{|B|=c\}\cap S_t$: an orbit of
$u$, i.e. a smooth simple closed curve $c_1(\tau)$ in $\Delta_c$ with $\dot c_1=u\ne0$ and $\alpha(\dot c_1)=C(t)$, a constant. In the chart
$(y_2,y_3)$ of $\Delta_c$ write $\alpha=\alpha_2dy_2+\alpha_3dy_3$ and $Y=(\alpha_2,\alpha_3)$, a vector field without zero on the disc; then
$Y\cdot\dot c_1=C(t)$ (Euclidean product of the chart). The map $Y/|Y|$ restricted to the loop $c_1$ has degree $0$, because it
extends to the contractible disc; the map $\dot c_1/|\dot c_1|$ has degree $\pm1$ (Hopf's Umlaufsatz for a regular simple closed
plane curve, quoted). If $C(t)>0$, the two unit vectors are never antipodal, so the maps are homotopic and
have the same degree: contradiction. If $C(t)<0$, the same with $-Y$. If $C(t)=0$, then $\dot c_1/|\dot c_1|$ is $Y/|Y|$ rotated by
a right angle, with a sign that is continuous, hence constant, and again the degrees agree: contradiction. So
$k(x_1)=0$.

(2) A closed curve is not straight: there is a closed arc $a'=\gamma([l_-,l_+])$ of $\Gamma$ (arclength $l$, oriented by $B$) with
$k\ne0$ on $a'$; fix $l_2\in(l_-,l_+)$, $x_2=\gamma(l_2)$. By (1), $B_0$ is constant on $a'$, $B_0\equiv B_a$. Frenet coordinates
$x=\gamma(l)+x_n\hat n(l)+x_b\hat b(l)$ are defined near $a'$; by O9.11(1), $\partial|B|/\partial x_n=|B|\kappa>0$ on $a'$, so there is $\rho>0$ with
$\partial|B|/\partial x_n>0$ on the closed box $\bar Q$, $Q=\{l_-<l<l_+,\ |x_n|,|x_b|<\rho\}\subset N_\Gamma$. By the implicit function theorem there
are $\rho_1,\delta_1>0$ and a smooth function $\xi(l,x_b;c)$ on $[l_-,l_+]\times[-\rho_1,\rho_1]\times[B_a-\delta_1,B_a+\delta_1]$ with $|\xi|<\rho$, $\xi(l,0;B_a)=0$, such that
the points of $\bar Q$ with $|x_b|\le\rho_1$ and $|B|=c$ are exactly the points $\Xi_c(l,x_b)=\gamma(l)+\xi\,\hat n+x_b\hat b$. Write
$\Xi_c^*\beta=P\,dl+R\,dx_b$ and $d(\Xi_c^*\beta)=F\,dl\wedge dx_b$. Since $\Xi_{B_a}(l,0)=\gamma(l)$, $P(l,0;B_a)=\beta(\hat t)=B_a$; so, after shrinking $\rho_1,\delta_1$:
$P\ge B_a/2$, $|R|\le R_0$, $|F|\le K_0$ with constants $R_0,K_0$.

Let $\eta=\eta(t)$ be such that $D_t$ lies in the open tube of radius $\eta$ about $\Gamma$; $\eta(t)\to0$, and for small $t$ the points
of this tube whose nearest point on $\Gamma$ lies on $\gamma((l_-,l_+))$ are the points of $Q$ with $x_n^2+x_b^2<\eta^2$. As in the proof of
O9.11(1), for small $t$ there is $\varepsilon_t>0$ with $y_+=x_2+\varepsilon_t\hat n(l_2)\in S_t$, and $c_+=|B|(y_+)>B_a$, $c_+\to B_a$ as $t\to0$. Let $O$ be the
orbit of $u$ through $y_+$; $|B|=c_+$ on $O$.

*$O$ is not contained in $Q$.* Otherwise move every point of $O$ inside $Q$ along the $x_n$-direction up to the slice
$\{x_n=\rho'\}$, $\eta<\rho'<\rho$. Along the way $|B|$ increases, so $|B|\ge c_+>B_a$, while $|B|=B_a$ on $\Gamma\cap Q$; the homotopy avoids $\Gamma$,
and the slice is a rectangle that does not meet $\Gamma$. So $O$ would be null-homotopic in $N_\Gamma\setminus\Gamma$, against the
topological lemma of O9.13 (the class $\ell\ne0$ of $O$ in $H_1(S_t)$ is not null-homologous in $N_\Gamma\setminus\Gamma$).

*A strand across half the box.* The nearest-point projection maps the connected set $O$ onto a connected subset
of $\Gamma$ that contains $\gamma(l_2)$ and a point outside $\gamma((l_-,l_+))$; so $O$ meets one of the end faces $\{l=l_\pm\}$. Parametrise
$O$ by $\tau\mapsto\Phi_\tau(y_+)$, let $\tau_b\in(0,2\pi)$ be the first time at which $O$ is on an end face, say $l=l_+$ (the other case is
symmetric), and $\tau_a\in[0,\tau_b)$ the last time before $\tau_b$ at which $l=l_2$. For $\tau_a<\tau<\tau_b$ the point $\Phi_\tau(y_+)$ lies in $Q$ with
$l_2<l<l_+$. The strand $\sigma=\{\Phi_\tau(y_+):\tau_a\le\tau\le\tau_b\}$ is a simple arc (the orbit is simple and $\tau_b-\tau_a<2\pi$), it lies in
$\{|B|=c_+\}$ and in the $\eta$-tube, so $\sigma=\Xi_{c_+}(\tilde\sigma)$ for a simple arc $\tilde\sigma$ in the rectangle $[l_2,l_+]\times(-\eta,\eta)$ that joins the
side $l=l_2$ to the side $l=l_+$ and otherwise stays in the open rectangle (for $t$ small: $\eta<\rho_1$, $c_+-B_a<\delta_1$).

*Two evaluations of $\int_\sigma\beta$.* First, $\int_\sigma\beta=\int_{\tau_a}^{\tau_b}\beta(u)\,d\tau=C(t)\,(\tau_b-\tau_a)$, so $|\int_\sigma\beta|\le2\pi|C(t)|$. Second, close $\tilde\sigma$ by
the boundary path that runs from its end point up the side $l=l_+$ to the corner $(l_+,\eta)$, along the top side to
$(l_2,\eta)$ and down the side $l=l_2$ to its starting point. This is a piecewise smooth Jordan curve in the closed
rectangle $[l_2,l_+]\times[-\eta,\eta]$; it bounds a region $E$ of area at most $2\eta(l_+-l_2)$, and by Green's theorem the integral of
$\Xi_{c_+}^*\beta$ over it is $\pm\int_EF$. The top side contributes $-\int_{l_2}^{l_+}P(l,\eta)\,dl\le-\tfrac12B_a(l_+-l_2)$, the two vertical pieces at most $2\eta R_0$
each in absolute value. Hence
$$2\pi|C(t)|\ \ge\ \Big|\int_\sigma\beta\Big|\ \ge\ \tfrac12B_a\,(l_+-l_2)-4\eta R_0-2\eta K_0\,(l_+-l_2),$$
and with the symmetric case $\liminf_{t\to0}|C(t)|\ge B_a\min(l_+-l_2,\,l_2-l_-)/4\pi>0$.

(3) Suppose $m=0$. I show $C(t)\to0$, against (2). Fix tubular coordinates $(l,v_1,v_2)$ near a point of $\Gamma$ (a normal
frame along an arc; the sets $\{l=\text{const}\}$ are flat normal discs of a fixed radius). For small $t$ choose, by Sard's theorem, a value $l_*$ that is a regular value of the function
$l$ on $S_t$; then the normal disc $\Delta=\{l=l_*\}$ is transverse to $S_t$, and $F=\Delta\cap D_t$ is a compact surface with boundary
$\partial F=\Delta\cap S_t$, contained in the disc of radius $\eta(t)$ about the centre of $\Delta$ and containing a small disc $F_0$ about the
centre. By Stokes, $|\int_{\partial F}\beta|=|\int_Fd\beta|\le\max|J|\cdot\pi\eta(t)^2$. The oriented boundary $\partial F$ is a 1-cycle on $S_t$; let $z$ be its class
in $H_1(S_t)$. It bounds in $N_\Gamma$, so under the isomorphism of the topological lemma of O9.13 it is a multiple of the
meridian class; and it is homologous in $F\setminus F_0\subset N_\Gamma\setminus\Gamma$ to the small circle $\partial F_0$, a meridian circle of $\Gamma$. So $z$ is $\pm$ the
meridian class, which is $\pm\ell$ because $m=0$ and $\ell$ is primitive. Since $\beta|_{S_t}$ is closed, $2\pi|C(t)|=|\oint_\ell\beta|=|\int_{\partial F}\beta|\to0$.
Contradiction; so $m\ne0$.

(4) By (3) and O9.13(1).

(5) Under (A′), suppose $k(x_0)=0$ for some $x_0\in\Gamma$. By (4) the derivative of $|B|$ along $\Gamma$ vanishes, and by O9.11(1) its
normal component at $x_0$ is $|B|k(x_0)=0$; so $\nabla|B|(x_0)=0$ and $\big||B|(x)-B_0\big|\le K_2|x-x_0|^2$ near $x_0$ ($B_0$ now a constant). Let
$\Delta_0$ be the normal disc of the tube $N_\Gamma$ at $x_0$; for $x\in\Delta_0$, $|x-x_0|=\operatorname{dist}(x,\Gamma)$. Take $x_2$, $y_+=x_2+\varepsilon_t\hat n\in S_t$ and the orbit $O$
through $y_+$ as in (2). The open tube of radius $r(t)$ lies in the interior of $D_t$, and $y_+\in S_t=\partial D_t$ has distance $\varepsilon_t$ from
$\Gamma$; so $\varepsilon_t\ge r(t)$ and $|B|(y_+)\ge B_0+\tfrac12B_0\kappa(x_2)\,r(t)$ for small $t$ (the function $g$ of O9.11(1) has $g'(0)=B_0\kappa(x_2)>0$). The
class of $O$ in $H_1(N_\Gamma)$ is $m[\Gamma]\ne0$ by (3), and $N_\Gamma\setminus\Delta_0$ is contractible; so $O$ meets $\Delta_0$, at a point $x$ with
$|x-x_0|=\operatorname{dist}(x,\Gamma)\le K\,r(t)$. Since $|B|$ is constant on $O$: $\tfrac12B_0\kappa(x_2)\,r(t)\le K_2K^2r(t)^2$, which is false for small $t$
because $r(t)\to0$. So $k$ has no zero, and the corollary of O9.13 applies. $\square$

*Comments.* (a) *What is used.* Parts 1–4 use the field $u$ only through "its orbits are the level curves of $|B|$
on the tori, and the Boozer covariant component $\beta(u)=C(t)$ is constant on each torus", force balance only through
O9.11(1) (the normal gradient of $|B|$ on the axis is $|B|k$), the closed axis through "there is a curved arc", and
all tori near the axis. The constancy of $\beta(u)$ is essential in part 1: fields whose strength has poloidally closed
contours without being quasisymmetric are not excluded by this argument. No regularity of the label at the axis
is used in parts 1–4; part 5 uses the $C^0$ condition (A′). (b) *After O9.13 and O9.14 every quasisymmetric
filling is in case (ii) or (iii) of O9.13,* with $m\ne0$ in both. What is not excluded without (A′): an axis with a
point of zero curvature. By the proof of part 5 this needs cross-sections of the flux tubes whose aspect ratio is
unbounded as $t\to0$: if $k(x_0)=0\ne k(x_2)$, every level curve of $|B|$ on $S_t$ passes through the normal disc at $x_0$, where
$|B|-B_0$ is quadratically small, and through the normal disc at $x_2$, where it is linear in the distance along $\hat n$.
(c) *Relation to the near-axis theory.* Parts 3–5 are the exact form of the first-order facts quoted in comment
(a) of O9.10, here without expansion and (parts 1–4) without any assumption at the axis. I did not check
whether these exact statements are in the literature. (d) *Flat metric:* used only through O9.11(1) and "a closed
curve has a curved arc"; for a curved metric the argument concerns axes that are not geodesics. (e) *Tests.*
Tests 1–3: the argument needs all tori near the axis (the orbits and the limit $t\to0$). Tests 10, 11: nothing is
claimed about the shape of the axis beyond part 5. Tests 7–9, 12: no isometry is claimed. Hand check: for the
brief's Example $B=e_\varphi/R$ with tori of revolution, $|B|=1/R$ is constant on the circular axis, the orbits of $u=Re_\varphi$
wind once the long way ($C=\beta(u)=1$), and a strand of an orbit over an arc of the axis of length $\Delta l$ takes the time
$\Delta l/R_0$ ($R_0$ the radius of the axis), so $\int_\sigma\beta=\Delta l/R_0=B_a\Delta l$ up to $O(\eta)$, in agreement with the estimate of part 2.

### (c) How rigidity would follow; gaps

O9 contributes three things to a proof and no rigidity.

- *It closes G0 under the hypotheses of O9.7(3)* (dense irrational tori, one helicity class): the surface-wise
  hypothesis gives the field $u$ with (H1)–(H4) on the band, or on all of $V$, and O1–O4 and O8 apply there. (O5.4 and
  O6 need in addition that $u$ extends smoothly to the axis with $u\ne0$ there; O9.10 proves this under assumption (A)
  on the label, and not in general.)
- *It removes the unknowns:* the statement to be proved is "$\Theta_\ell=0\Rightarrow h_{u_\ell}=0$" (O9.6), for a field $u_\ell$ computed from
  $B$. One of the two independent components of $h_{u_\ell}$ (it is symmetric, trace free and annihilates $B$) is
  $h_{u_\ell}(u_\ell,u_\ell)=u_\ell(|u_\ell|^2)$, and by Lemma S1(5) with $\nabla\psi=-c_\ell\nabla p$ this is $c_\ell^2|B|^{-2}\,u_\ell\cdot\nabla|\nabla p|^2$. So "the spacing
  $|\nabla p|$ of the pressure surfaces is constant along $u_\ell$" is necessary for rigidity, and under the hypotheses of
  test 12 (which include $u\cdot B\ne0$) it is sufficient. **I do not prove it**; it is an identity of the kind that
  test 12 warns about.
- *It classifies the trivial flexibility* (O9.3(2), (3)): where $\nabla p\ne0$ and $|B|$ is not a flux function,
  reparametrisation by flux functions is possible exactly when $u\cdot B\equiv0$, and is excluded by $u\cdot B\ne0$ or by the
  period normalisation.

*Combination with O1.8.* On a band $W$ as in O9.7(3), if in addition the pointwise certificate of Lemma D holds on
a dense subset of $W$ (i.e. $B$ is data-rigid there), then $h_u=0$ on $W$ (Lemma D applies to $u\in\mathcal Q(B)$), so $u$
is a rotation field on $W$ (argument of Lemma S2) and the tori of $W$ are surfaces of revolution. This is a statement from the surface-wise
hypothesis, with no auxiliary field assumed; its hypothesis (the certificate on a dense set) is the unproved part,
G1/G2.

**Why O9 alone cannot give rigidity.** O9.1–O9.7 use only $d$, $i$, $L$, $\Omega$, $\beta=g(B,\cdot)$ and pointwise algebra of
the metric (never its curvature or the commutation of second derivatives); they hold verbatim for any Riemannian
metric on $W$ with $J$ defined by $i_J\Omega=d\beta$. By test 9 the conclusion fails for curved metrics.
The missing step is gap G1 of §2 in the form of O9.6; test 8 ($J\cdot B$ constant, $u=-J$, $J\cdot\nabla|\nabla p|^2\ne0$) shows that it is
not a local statement.

**Gap G10 (what O9.7 leaves of G0).** (a) Bands of the label on which all field lines are closed (tests 2, 3 are
of this kind): there O9.7(2) gives (H1), (H2), (H4) and $L_u\beta=(\kappa+C')\,ds$ with $\kappa$ constant along field lines and
$\kappa+C'$ of zero average along the orbits of $u$, but not $\kappa+C'=0$. *On a resonant band the gap closes:* if $D\equiv0$ on the band (the field lines are the orbits of $u$; $M\iota=N$ in the
usual notation), then $\kappa$, being constant along field lines, is constant along the orbits of $u$, and the zero
average gives $\kappa+C'=0$: (H3) holds. Moreover $\kappa=\tilde p'C/|B|^2$ there (formula of O9.7(2) with $D=0$; directly: $u=fB$,
$f=C/|B|^2$, $L_u\beta=d(f|B|^2)+f\,i_Bd\beta=(C'+\tilde p'C/|B|^2)\,ds$), and $C\ne0$ because $u\ne0$. So for every torus $S_t$ of a
resonant band, $\tilde p'(t)\,C(t)=-C'(t)\,|B|^2$ on $S_t$: either $\tilde p'(t)=0$ and $C'(t)=0$, or $|B|$ is constant on $S_t$. *A resonant band of a
quasisymmetric filling on whose tori the strength varies carries no pressure gradient, and $u\cdot B$ is constant on it.* (Consistent
with the theorem: a rotation-symmetric field $B_\varphi(R,z)e_\varphi$ in force balance on tori has $\nabla p=0$ and $RB_\varphi$ constant, which
is the brief's Example.) What remains open in (a) are the bands of closed field lines with $D\ne0$ (constant
rational transform different from the helicity), where $\kappa$ may a priori vary from field line to field line. At the level
of the data this cannot be excluded: if $(B,\beta,\Omega)$ are equilibrium data on such a band and $f$ is a function with
$B\cdot\nabla f=0$, then $\beta'=\beta+f\,ds$ has the same restriction to every torus (hence the same Boozer angles, with the same
$\gamma$), $\beta'(B)=\beta(B)$, and $i_Bd\beta'=i_Bd\beta=dp$; so $(B,\beta',\Omega)$ satisfies the surface-wise hypothesis and force balance
in the form of O1.1, while $L_u\beta'=L_u\beta+(u\cdot\nabla f)\,ds$, and $u\cdot\nabla f\ne0$ is possible exactly when the field lines are closed
and are not the orbits of $u$. Whether $\beta'$ is the dual of $B$ for a flat metric is the question; so part (a) of G10,
like G1, needs the flat metric. (b) A helicity class that varies with the surface:
by O9.12 the class is constant on every interval of labels without a surface of constant strength, in particular
near the axis (O9.11(1)); what remains is the behaviour across the closed set of labels of constant-strength
surfaces (O9.7(4) gives an open dense set of labels with locally constant class there). (c) The behaviour
of $u$ at the axis: O9.10 gives a smooth extension to $\Gamma$, $u\ne0$ on $\Gamma$ and winding $\pm1$ under assumption (A) (the label
has a smooth extension with non-degenerate transverse Hessian); (A) does not follow from the hypotheses of the
theorem (example in O9.10), and without it the extension of $u$ (assumed in O5.4 and O6) is open; O9.13 gives
the winding and linking statements without (A) for every axis without a zero of curvature; O9.14 gives, for
every filling, that $|B|$ is constant on the axis and $m\ne0$, and excludes zeros of the curvature when the flux tubes
have bounded aspect ratio (A′); without (A′) such zeros are not excluded. (d) In O9.4–O9.5 I quote the smooth dependence of the period lattice on the level; O9.7 does not use it.

### (d) Hypotheses

- *Force balance:* everything in O9.1–O9.6. It gives $[J,B]=0$, the exactness of $L_B\beta$, and the torus action;
  without it (test 7) there is no Arnold algebra. In O9.7 the field $u$ and (H1), (H2), (H4) come from the Boozer
  angles alone; force balance is used for "$p$ is constant on $S_t$" and for the normal component of (H3).
- *Pressure gradient:* essential for O9.1–O9.6 (the Arnold algebra is not defined where $\nabla p=0$); O9.7 does not
  need it.
- *Quasisymmetry on every surface:* O9.5 and O9.7 need it on a dense set of tori; it is used in the form
  "$|B|$ is constant along $u_t$" together with the two Boozer constants $\beta(u_t)$, $\gamma(u_t)$. "Down to the axis" is used
  only in O9.10 (tori accumulating at the axis).
- *Closed axis:* not used in O9.1–O9.9; in O9.10 it is the final step (a closed curve is not straight). Closure
  of the orbits in space is the lattice condition of O9.4(1); in O9.7 it comes from the periodicity of the
  Boozer angles.
- *Smoothness:* $C^\infty$ suffices; analyticity would give propagation (remark above).
- *Flatness of the metric:* not used in O9.1–O9.9; O9.10 uses that Euclidean space has no closed geodesic.

### (e) Tests

- *Tests 1–3 (one torus).* On one irrational quasisymmetric torus O9.5(2) gives $\Theta_\ell=0$ on that torus only: one
  closed condition on a one-parameter family, which forces nothing on neighbours. In tests 2, 3 all field lines
  are closed, and even O9.5(2) is not available. O9.7 needs quasisymmetry with one class on a dense set of tori
  of a band, so it says nothing about a single torus. Consistent.
- *Test 4.* On the shell $\Theta_\ell=0$ and $u_\ell\in\mathfrak q$; outside, $\Theta_\ell\ne0$ is possible for a smooth function that is flat at the
  boundary. Consistent with infinite-order contact; O9 does not propagate for smooth fields.
- *Test 5.* For analytic fields $\Theta_\ell=0$ propagates through the toroidal region (remark); the rotation still needs
  the theorem.
- *Test 6.* Vacuum: $J=0$, and O9.1–O9.6 are empty. O9.7 applies: on a vacuum band with dense irrational tori it
  gives $u=(CB+D\,\nabla s\times B)/|B|^2$ with $\kappa=0$, so $C$ is constant; no rotation is claimed, in agreement with the
  fact that test 6 needs a separate argument.
- *Test 7.* Without force balance O9.1(1), (2) fail, and in O9.7 only (H1), (H2), (H4) survive; no isometry is
  claimed in either case.
- *Test 8.* $J\cdot B=-A^2\alpha k$ is constant: (AC) with $\lambda=0$, and O9.3(1) gives $c$ constant, $u=-J$ up to a factor, in
  agreement with the brief. $u$ is not Killing and $J\cdot\nabla|\nabla p|^2\ne0$ (checked, §13). So O9 does not prove too much.
- *Test 9.* O9 is independent of the metric; it cannot contradict test 9 because it claims no rigidity.
- *Tests 10, 11.* O9.1–O9.6 need $\nabla p\ne0$ and O9.7 gives $u$ on $V$ only. O9.10 concerns the axis but uses only
  first-order information there (the 1-jet of $u$, $|B|$, $p$ on $\Gamma$) and concludes only $M=\pm1$, "$|B|$ is constant on
  $\Gamma$", "the curvature of $\Gamma$ does not vanish" and $|N|=|\operatorname{SL}(\Gamma)|$; it does not restrict the axis to circles (the
  non-planar curves of test 10 are not excluded by it); consistent with test 10. It uses closure only to exclude a straight
  axis; consistent with test 11.
- *Test 12.* O9 ends in "$u_\ell$ is Killing", or under the hypotheses of test 12 in "$u_\ell\cdot\nabla|\nabla p|^2=0$", and does not
  prove it.

## 10. Negative results and things that did not work

- **N1 (linear average of the metric).** O8.3(i): the average of $\Phi_\tau^*g$ is symmetric but has larger volume;
  "Killing iff volumes agree" is an equality case of a concavity inequality, pointing the wrong way. Replaced by
  the barycentre in O8.
- **N2 (variations of $\mathcal L_P$ by Fourier multipliers in the symmetry angle).** O3.4: the identities are
  "quadratic definite = cubic indefinite".
- **N3 (Bochner pairing of $h$ with the linearised curvature).** Identity O2.2(9) is this pairing. For a field $B$
  of constant direction $e_3$, with $\mu=\lambda_1+i\lambda_2$ and $w=x_1+ix_2$, one has
  $|\nabla h|^2-2|\operatorname{div}h|^2=4(|\partial_{\bar w}\mu|^2-|\partial_w\mu|^2)+2|\partial_3\mu|^2$, and the first bracket is a
  null Lagrangian; so the pairing controls $\int|\partial_3\mu|^2$, the derivative of $h$ **along $B$**, by boundary
  terms. For a curved field the same computation produces terms $\mu\,\nabla\mu\,\nabla\hat b$ and $|\mu|^2|\nabla\hat b|^2$
  without sign. I did not complete it and I see no reason for the remainder to have a sign.
- **N4 (reverse isoperimetric inequalities).** O5: Wirtinger, Hurwitz, Fenchel all give the inequality opposite to
  the one needed.
- **N5 (per-surface arguments).** O7: by tests 1–3 nothing on one surface can work, and the Boozer net shows
  exactly which two items ($|\nabla s|$, $\mathrm{II}$) are free.
- **N6 (first-order axis data).** O6.2: the shape loop on the axis and the formula $\kappa B_0=|\nu|_{m(\tau)}$ are
  first-order statements; by test 10 nothing below fourth order can force the circle.
- **N7 (genericity as a proof).** O1: "flat completions are rigid for generic data" is supported by exact
  computation at points, but the brief's own Example is non-generic (flexible), so genericity cannot be the proof.

## 11. Side question: operations

O1 suggests the natural class of operations: **data-preserving maps**. If $\phi:W\to W'$ is a diffeomorphism between
open sets of $\mathbb R^3$ with $\det D\phi=1$ and $D\phi^{\mathsf T}D\phi\,B=B$ on $W$, then $B'=\phi_*B$ is divergence
free, $B'^\flat=\phi_*(B^\flat)$, $\operatorname{curl}B'=\phi_*\operatorname{curl}B$, $(B',p\circ\phi^{-1})$ is an equilibrium if
$(B,p)$ is, $|B'|\circ\phi=|B|$, and $\phi_*u$ is a quasisymmetry field of $B'$ if $u$ is one of $B$ (all of (H2), (H3),
closed orbits, flux surfaces are transported). *Proof:* the two conditions say that $\phi^*g$ is a completion of
the Euclidean data of $B$, so $\phi$ is an isomorphism from the data of $B$ to the Euclidean data of $B'$, and all
the listed properties are properties of the data (O1.1). $\square$ The infinitesimal such maps are the elements of
$\mathcal Q(B)$. Examples from O1.5: the shear $(R,\varphi,z)\mapsto(R,\varphi,z+f(R))$ and, on a wedge, the cone map
$(R,\varphi,z)\mapsto(R/\lambda,\lambda\varphi,\lambda z)$, which sends $\nabla\varphi$ to $\lambda^{-1}\nabla\varphi$; for the field of test 8 the flow
of $u$ itself. For data-rigid fields (generic fields, the Solov'ev equilibria at the tested points) there are no
infinitesimal operations of this kind besides rigid motions. I did not study sums of fields.

## 12. What is proved, what is open, ideas not pursued, what I would try next

### 12.1 Proved (complete arguments above)

Lemmas S1–S3; O1.1–O1.5, O1.7, O1.8, O1.10–O1.12; O2.1–O2.4; O3.1, O3.2 and the identity in O3.4; O4.1–O4.3; O5.1–O5.4;
O6.1–O6.3; O7.1, O7.2; O8.1–O8.3 (O8.3(ii) relies on Reshetnyak's majorisation theorem and the variance inequality
in non-positive curvature, which I quote); O9.1–O9.5, O9.7 and O9.8 (O9.4(1) quotes the Liouville–Arnold theorem,
including the smooth dependence of the period lattice on the level; O9.7 does not depend on it); O9.9 (item 1 by
hand; items 2, 3, 4 by the symbolic computations of §13 together with the averaging argument stated there);
O9.10 (quotes the Morse–Bott lemma and Whitney's theorem on even functions); O9.11; O9.12 (quotes Sard's theorem
and the stability of regular level sets); O9.13 (quotes the classification of simple closed curves on an annulus); O9.14 (quotes Hopf's Umlaufsatz, Sard's theorem and Green's theorem for piecewise smooth Jordan curves; added last and read through once only); the proposition of §11. By exact computation at the listed
points: O1.6.

The statements that go beyond reformulation are: O1.4/O1.8 (a checkable sufficient condition for conclusions 1, 2
under (H)); O1.5 with O1.7 (first-order rigidity around the brief's Example, where the sufficient condition
fails); O1.6 (the condition holds at tested points of generic fields and Solov'ev equilibria and fails by exactly
one dimension for the field of test 8); O1.12 (explicit flexible families, among them a shell of compact tori with
non-Killing symmetry fields with closed orbits, and the counterexample to the remark in test 8 for $u\cdot B=0$);
O6.1 (conditional circle); O8.1 (the symmetrised completion). O9.3 (existence, uniqueness and explicit form of the
symmetry of the data where $\nabla p\ne0$, and the exact characterisation of the flexible case) and O9.5, O9.7 (the smooth
field $u$ of (H) from the surface-wise hypothesis when irrational tori are dense) also go beyond reformulation, but
their substance is known (attribution in §9a). O9.10 (under assumption (A): smooth extension of $u$ to the axis,
$u\ne0$ there, winding $M=\pm1$, curvature of the axis nowhere zero, $|N|=|\operatorname{SL}(\Gamma)|$) proves a small part of conclusion 4
of the theorem and reduces its statement $N=0$ to $\operatorname{SL}(\Gamma)=0$, without expansion; its content is known from the
first-order near-axis theory. O9.11(1) proves conclusion 3 of the theorem (a soft statement that does not use
the symmetry). O9.12 removes the assumption "one helicity class" wherever no surface has constant strength,
in particular near the axis, so that O9.10 applies to every quasisymmetric filling that satisfies (A). O9.13
gives the same topological statements for every quasisymmetric filling whose axis has no point of zero
curvature, without (A) and without the field $u$. O6.3 is an explicit description of the first-order structure at the axis in invariant form; it
is a reformulation of known first-order near-axis theory, not a step towards conclusions 1, 2.

### 12.2 Open

**Conclusions 1 and 2 of the theorem are not reproved, not even in part, by any object above.** (O9.7 proves a
step that every proof from (H) needs, not a part of the conclusion. O9.10 proves, under the extra assumption (A)
on the label (one helicity class near the axis is automatic by O9.12), the part "$M=\pm1$" of conclusion 4 in a marking-free form,
that $|B|$ is constant on the axis, that the axis has no point of zero curvature, and that $N$ is the self-linking
number of the axis; O9.13 proves "$|B|$ is constant on the axis", "$M=\pm1$" and "$N$ is the self-linking number" without (A)
for every filling whose axis has no point of zero curvature; O9.14 proves "$|B|$ is constant on the axis" and "$M\ne0$" for every filling, and "the axis has no point of zero curvature" under the $C^0$ assumption (A′). O9.11 proves conclusion 3 in general and conclusion 6 on bands with dense irrational tori;
both are soft and carry no information about the rotation.) The named gaps:

| gap | statement | status |
|---|---|---|
| G0 | derive (H) (a smooth field $u$ on $V$ with (H1)–(H4)) from quasisymmetry surface by surface | **proved on every band (in particular on $V$) with dense irrational tori and constant helicity class (O9.7; in substance Theorem 9.14 of Burby–Kallinikos–MacKay 2020); the class is constant on every interval of labels without a surface of constant strength, in particular near the axis (O9.12)**; the rest is G10 |
| G10 | (a) the normal component of (H3) on bands of closed field lines; (b) the helicity class across surfaces of constant strength; (c) smooth extension of $u$ to the axis | (a) open for bands of closed field lines with $D\ne0$: O9.7(2) gives everything but the normal component of (H3) without irrationality; closed on resonant bands ($D\equiv0$, field lines = orbits of $u$), where (H3) holds and varying strength forces $\tilde p'=0$, $C'=0$ (§9a (c)). (b) closed away from surfaces of constant strength, in particular near the axis (O9.12); open across them (O9.7(4) gives an open dense set of labels). (c) proved when the label has a non-degenerate smooth extension (assumption (A), O9.10), with $u\ne0$ on the axis and winding $\pm1$; without (A): the extension of $u$ is open; the topological statements hold whenever the curvature of the axis has no zero (O9.13); for every filling $|B|$ is constant on the axis and $M\ne0$, and the curvature has no zero if the flux tubes have bounded aspect ratio (O9.14); an axis with a zero of curvature is not excluded without (A) |
| G1 | the symmetry $u$ of the data cannot move the transverse complex structure of the flat completion | **main gap**; done only to first order around the Example (O1.7) |
| G2 | pointwise certificate $\Rightarrow$ certificate on an open dense set | open; function-field rank computation not done |
| G3 | a mechanism forcing $\mu=\lambda_1+i\lambda_2=0$ | open |
| G4 | periodic solutions of the autonomous label-space system are relative equilibria | open |
| G5 | the flux moment map has its image on a line | open |
| G6 | a reverse Wirtinger/Hurwitz/Fenchel inequality | open; all natural inequalities point the other way |
| G7 | $h=0$ and $\nabla h=0$ on the axis | open; needs at least fourth-order information (test 10). By O6.3 the first half says: $\kappa$ constant and $a=\tau_F$, i.e. the explicit shape loop $z(l)=\Theta(l)+i\kappa(l)^{-2}$ is a point |
| G8 | $u_S(\lvert\nabla s\rvert)=0$ and $L_{u_S}\mathrm{II}=0$ on every surface | open |
| G9 | the dispersion $\mathcal E$ vanishes | open |
| O9.8 | question: does every equilibrium with $J\cdot B=0$ and $\nabla p\ne0$ on an open set have a Euclidean Killing field preserving $B$? (the sub-case $u\cdot B=0$ of the open local question of test 8) | open; all known examples are symmetric; O9.9: asymmetric separated first-order deformations of unidirectional equilibria are obstructed at second order among continuations bounded along the field |
| O1.9 | conjecture: equilibrium, $u\in\mathfrak q$, $u\cdot B\ne0$, $h_u\ne0$ on an open set $\Rightarrow d\lvert B\rvert^2\wedge d(B\cdot\nabla\lvert B\rvert^2)=0$ there | open; holds in the known examples with $u\cdot B\ne0$; false without $u\cdot B\ne0$ (O1.12, Example P) |

Under (H) and mild non-degeneracy ($C\ne0$, $V^*$ dense) G1, G3, G4, G6 (first form), G8, G9 are equivalent to each
other and to "$u$ is Killing". They are different descriptions of one missing step, not independent reductions.

### 12.3 Ideas not pursued

1. *Prolongation of (Q).* Compute the compatibility conditions of (Q) symbolically (Cartan–Kuranishi) to obtain
   the invariant $\mathcal I(B)$ whose non-vanishing gives $\mathcal Q(B)=\mathfrak k$, and with it G2 and the
   flexibility locus. The counts stabilise only at order 9, so $\mathcal I$ involves the 8-jet of $B$; this is a
   large symbolic computation.
2. *The same for the smaller system with a symmetry.* For $u\in\mathfrak q$ the system is (Q) together with $[Y,B]=0$
   (7 equations, 3 unknowns); its counts are stable already at order 5 (§13). Its compatibility conditions,
   combined with force balance, are of low order and are the natural place to prove or refute Conjecture O1.9.
3. *Equivalence problem for the data.* Compute the differential invariants of the structure $(B,\beta,\Omega)$ with
   force balance (Cartan's method). If the flat completion $j$ is expressible through invariants of the data where
   some invariant is non-zero, every symmetry of the data is an isometry there; the exceptional set should be the
   flexibility locus.
4. *Infinitesimal rigidity of all axisymmetric equilibria.* Classify $\mathcal Q(B_0)$ for axisymmetric $B_0$ by
   Fourier modes in $\varphi$, as in O1.5. The exact mode counts at a point (`linear_rigidity.py`, §13) give: no
   solutions in the modes $k=2,3$, and only Killing fields in $k=0,1$, for two Solov'ev equilibria and one
   axisymmetric non-equilibrium; for $\nabla\varphi$ the extra family $f(R)e_z$ in $k=0$. A proof for all $k$ would show
   that around these symmetric solutions every formal family of fields with a quasisymmetry stays symmetric
   (remark after O1.7), without force balance.
5. *Curvature of the symmetrised completion.* Expand the curvature of $\bar g$ of O8 to second order in the
   amplitude of the shape loop. If the scalar curvature, or $\operatorname{Ric}_{\bar g}(B,B)$, has a sign
   proportional to the loop energy, it can be confronted with a Grad–Shafranov equation on the orbit space of the
   symmetric curved model.
6. *Complexified orbits.* For analytic fields continue the orbit parameter $\zeta$ to complex values. Rigidity says
   that $X$ is a trigonometric polynomial of degree 1 in $\zeta$ (O3.3); a growth bound for $X(\psi,\chi,\zeta)$ in
   $\operatorname{Im}\zeta$ from the polynomial structure of (EL), (V), (S) would give it by Liouville. Not started.
7. *The vacuum evolution* $X_\Phi=X_\psi\times X_\alpha$ (remark in O3) as a route to test 6.
8. *Converse of O4.2*: does a flux moment map with image on a line force coaxial circular orbits?
9. *The field $u$ of O9.7 at the axis without assumption (A).* O9.10 proves the smooth extension, $u\ne0$ on $\Gamma$ and
   winding $\pm1$ when the label has a non-degenerate smooth extension. Without (A) (flux surfaces that are not
   asymptotically ellipses, as in the example of O9.10): prove that $C(s)$ and $\psi=\int D\,ds$, which are a
   circulation and a flux, extend so that $u$ is $C^1$ at $\Gamma$; part 2 of O9.10 then applies as it stands when (H3)
   holds. Also: O6.3 gives the 1-jet of $u$ on $\Gamma$ (one free function, a shear, a Riccati equation); the next step in
   the same invariant language is the 2-jet of $u$ on $\Gamma$ ($\nabla h|_\Gamma$), where the equations first become overdetermined.
   A global mechanism would have to show that the closed loop $z(l)$ of O6.3 is a point; candidates are a
   quantity monotone along the loop, or a comparison of the integral identity of O6.3(d) (total torsion, hyperbolic
   area of the loop) with the Călugăreanu relation between total torsion, writhe and the self-linking number
   $N$ of O9.10(3). Not started. Without (A), O9.13 gives the winding and linking statements from the level sets of $|B|$ whenever
   the curvature of $\Gamma$ has no zero; case (i) of O9.13 is excluded by O9.14 (which turns the heuristic below into a proof); excluding an axis with a zero of curvature (case (ii)) without
   (A) or (A′) is open: by O9.14(5) it needs flux-tube cross-sections of unbounded aspect ratio, and the next thing to try is a
   bound on the aspect ratio from force balance (flux conservation makes the cross-sectional areas equal along the axis). Why (A) matters for the meridian class
   (heuristic, not proved): for the meridian class the orbits near a point of $\Gamma$ lie in the level discs of $|B|$,
   which are tilted against the normal planes where the curvature is not zero, while $u\cdot B=C(s)$ is of the order
   of the enclosed current, so the orbits are perpendicular to $B$ up to terms of the order of their size. A
   closed curve in a tilted disc with tangent almost perpendicular to $B$ is thin: its width across the binormal
   direction is at most of the order (size)$^2$. For elliptical cross-sections (assumption (A)) this is
   impossible, which is the content of O9.10(2) for $m=0$; for flux tubes whose cross-sections degenerate to
   ribbons along the binormal (labels like $x^2+y^4$ are borderline for this estimate) the first-order argument
   gives no contradiction. So without (A) the exclusion of the meridian class needs higher-order information.
10. *Bands of closed field lines with $D\ne0$.* There $L_u\beta=(\kappa+C')\,ds$ with $\kappa$ a function on the circle of field lines of each
   torus (O9.7(2)); on resonant bands ($D\equiv0$) this vanishes (§9a (c), G10). Decide whether force balance on the
   neighbouring tori forces $\kappa+C'=0$ also when $D\ne0$, or whether (H3) can really fail there (tests 2, 3 suggest
   looking at isolated tori first).
11. *The defect potentials as functionals.* $\Theta_\ell$ is defined for every toroidal equilibrium and is linear in $\ell$;
   quasisymmetry is an integer relation between $\Theta_{e_1}$ and $\Theta_{e_2}$. Compute the first variation of $h_{u_\ell}$ and of $\Theta_\ell$
   under a variation of the equilibrium about an axisymmetric one: this would give the linearised theorem
   ("$\delta\Theta_\ell=0\Rightarrow\delta h_{u_\ell}=0$ modulo rigid motions") in a form with no unknown field, complementary to idea 4.
12. *Equilibria without parallel current* (O9.8). Classify the equilibria with $J\cdot B=0$, $\nabla p\ne0$, i.e. $B=\lambda\nabla\Phi$ with
   $|\nabla\Phi|^2$ and $\nabla\lambda\cdot\nabla\Phi$ functions of $(\lambda,\Phi)$ and $\lambda\Delta\Phi+\nabla\lambda\cdot\nabla\Phi=0$ (hand derivation, not checked). An asymmetric
   solution would answer the local question of test 8 in the negative; a proof that all are symmetric would
   settle its sub-case $u\cdot B=0$. O9.9 is a first perturbative test (asymmetric to first order, obstructed at second
   order among continuations bounded along the field); the next steps are continuations with secular terms,
   backgrounds other than the unidirectional ones, and a Cartan–Kähler count for the system. A formal first-order computation at low pressure (not checked, not carried to
   second order) suggests the condition $d|B_0|^2\wedge d(B_0\cdot\nabla|B_0|^2)\wedge d\chi=0$ on the vacuum field $B_0=\nabla\chi$.

### 12.4 What I would try next, in order

0. (Added last.) Item 12 of 12.3: the sub-case $u\cdot B=0$ of the local question is a question about equilibria
   without parallel current, with no symmetry field in it. It is the most concrete open problem that came out of
   this work.

1. Item 2 of 12.3: the compatibility conditions of the system for a symmetry of equilibrium data, by computer
   algebra, aiming at Conjecture O1.9. This is the local question that the brief lists as open, and the
   deformation-module language turns it into a finite computation on jets.
2. With O1.9 in hand: treat the remaining case $dF\wedge dG=0$ on an open set of a filling ($G$ a function of $F$ and the
   label), where the closed orbits must be used as in O1.7. The model is the Example itself ($G=0$).
3. Item 5 of 12.3 for O8, because it is the only construction here that produces a canonical symmetric object to
   compare with, and the only one with an inequality in the useful direction.
4. The rest of G0, i.e. G10 (ideas 9, 10 of 12.3): O9.7 covers the bands with dense irrational tori and one
   helicity class; O9.12 gives one class wherever no surface has constant strength, in particular near the
   axis; O9.10 gives the regularity and the winding at the axis under assumption (A). Not covered: the normal
   component of (H3) on bands of closed field lines (the brief's own Example has only closed field lines), the
   class across surfaces of constant strength, and the axis without (A) (for the topological statements only an
   axis with a point of zero curvature and unbounded aspect ratio of the cross-sections remains to be excluded, O9.13, O9.14; the extension of $u$ and O6.3 need (A)).
5. The shape loop of O6.3 beyond first order: write the next jet of the invariance conditions in the same
   Frenet-shear coordinates and look for a quantity that is monotone along the loop $z(l)$, or for a lower
   bound of its height (the horoball form of conclusion 1 in O6.3, comment (a)). This is the place where the
   known proof does its fourth-order computation; the aim would be to replace it by a statement about a
   closed curve in the hyperbolic plane.

## 13. Computations: files, commands, results

All in `code/`; run from `code/`. Exact arithmetic (python-flint rationals) or symbolic simplification (sympy),
except `check_surface.py` and three lines of `check_current_criterion.py` (40-digit evaluation at rational points). Only finished runs are reported.

| file | command | what it checks | result |
|---|---|---|---|
| `vc.py` | (module) | Cartesian vector calculus helpers | – |
| `check_identities.py` | `../pyenv/bin/python -u -W ignore check_identities.py T8 T4 TS0` (T8 and T4 were run in the no-argument run, log `check_identities.log`; TS0 separately, log `check_identities_TS0.log`) | Lemma S1; O2.1; O2.2(1)–(5); Jacobi and Noether identities of O4.1; 37 identities per field, on T8 (field of test 8, symbolic $A,\alpha,k,\ell$), T4 (pair of O1.5(2), $f=R^3+2R$), TS0 (Solov'ev $s=(q-1)^2+qz^2$, $F=3$, $p=-10s$, $u$ = rotation) | T8: 37/37 True and "$h\ne0$" True. T4: 37/37 True and "$h\ne0$" True. TS0: 37/37 True and "$h=0$" True (`check_identities_TS0.log`, exit 0). The script was edited (TS0 added) after the T8/T4 run; a re-run of `check_identities.py T8 T4` with the final script gave again 37/37 True and "$h\ne0$" True for both, exit 0 (`rerun_check_identities_T8T4.log`). |
| same | `... check_identities.py TS` | the same on a Solov'ev equilibrium with symbolic $c,F_0$ and $F=\sqrt{F_0^2-2cs}$ | **not finished**: the first 29 lines are True (`check_identities.log`); the run was stopped by its time limit while simplifying the 30th identity, after about 70 minutes on this field. Nothing is claimed from it; TS0 is the finished substitute. |
| `check_identities2.py` | `../pyenv/bin/python -u -W ignore check_identities2.py` | O2.2(7), second identity of (8), (9), first identity of (6), on T8 and T4 | 10/10 True, exit 0 (`check_identities2.log`) |
| `check_surface.py` | `../pyenv/bin/python -u -W ignore check_surface.py` | O7.1(i) and (iv) on a Solov'ev flux surface and on a pressure surface of the test-8 field, at two points each | 6/6 True, exit 0 (`check_surface.log`) |
| `deformation_module.py` | `../pyenv/bin/python -u -W ignore deformation_module.py [--only i,j] [--base a,b,c] 5 7 9` | O1.6: dimension of the $m$-jets ($m=0,1,2$) of solutions of the truncated system (Q), and of (Q) with $[Y,B]=0$, at a point | table below |
| `check_example_module.py` | `../pyenv/bin/python -u -W ignore check_example_module.py` | O1.5: the listed fields ($f(R)e_z$ for two profiles, the three local solutions, the six Killing fields) solve (Q) for $\nabla\varphi$ and the non-Killing ones have $h\ne0$; the cone map preserves the data and is not an isometry; first identity of O2.2(8) on these fields and on test 8; the symbol statement O1.10 for $B=e_3$ | 33/33 True, exit 0 (`check_example_module.log`) |
| `check_orthogonal_killing.py` | `../pyenv/bin/python -u -W ignore check_orthogonal_killing.py` | O1.12: the identity $h_{fK}B=(B\cdot\nabla f)K+(K\cdot B)\nabla f$ with symbolic $f$, $B$, $K$; Examples P (symbolic $f$ and $f=t^2+3t$), PL (symbolic $A$, $f$), S0 (symbolic $f$), screw pinch | 50/50 True, exit 0 (`check_orthogonal_killing.log`) |
| `check_o2_note.py` | `../pyenv/bin/python -u -W ignore check_o2_note.py` | the relations used in the note of O2(c) on identity (4), on the field of test 8: $B\times u=\nabla\psi$, $\nabla\psi\times B=\lvert B\rvert^2u-CB$, $\nabla\psi\times u=Cu-\lvert u\rvert^2B$, $\Delta B=p'\operatorname{curl}u$ (here $C$, $p'$ are constant), $[u,\Delta B]=p'[u,\operatorname{curl}u]$, $\nabla\psi\times E=-(E\cdot u)B$ | 6/6 True, exit 0 (`check_o2_note.log`) |
| `check_current_criterion.py` | `../pyenv/bin/python -u -W ignore check_current_criterion.py` | O9: for symbolic $B$, $Y$, $a$, $c$, $f$, $\lambda$: $L_J\beta=d(J\cdot B)$, the Leibniz rules, $L_{aB+cJ}\beta=d(a\lvert B\rvert^2+cJ\cdot B)+a\,(J\times B)^\flat$, $\operatorname{curl}(J\times B)=[B,J]+(\operatorname{div}B)J$, $J\cdot\nabla\lvert B\rvert^2-B\cdot\nabla(J\cdot B)=B\cdot[J,B]$ (7 lines). On examples: test 8 ($J\cdot B$ constant, $u=-J\in\mathfrak q$, $e_z\in\mathfrak q$ with $e_z\cdot\nabla p\ne0$, $J\cdot\nabla\lvert\nabla p\rvert^2\ne0$); Solov'ev $F=3$ and Solov'ev $F=\sqrt{9-2s}$ (the latter at three rational points, 40 digits): $J\cdot B=-C'\lvert B\rvert^2-p'C$ and $-(J+C'B)/p'$ is the rotation field; Solov'ev $F=0$ and $B=\mu(x,y)e_z$ with symbolic $\mu$: $J\cdot B=0$ and $-J/p'$, resp. $-J$, is a symmetry of the data (non-Killing for generic $\mu$). O9.7 on the two Solov'ev equilibria with $F\ne0$: $D=\gamma(K)=-1$, the Boozer-form field $(CB+D\,\nabla s\times B)/\lvert B\rvert^2$ is the rotation field, and $\kappa=-C'(s)$ (a sign-sensitive check of the formula for $\kappa$) | 42/42 True, exit 0 (`check_current_criterion.log`). Two earlier runs of this file printed False lines; both were errors in the test file, not in the statements: a test equilibrium with the wrong profile ($F=\sqrt{9-s}$ is not an equilibrium for this $s$; corrected to $\sqrt{9-2s}$), and the identity for $\operatorname{curl}(J\times B)$ tested without the term $(\operatorname{div}B)J$ for a field that is not assumed solenoidal. |
| `check_axis_frame.py` | `../pyenv/bin/python -u -W ignore check_axis_frame.py` | O6.3, algebra only, with symbolic $\kappa(l)$, $\tau_F(l)$, $\Theta(l)$ in Frenet components: the matrix $A$ satisfies $A\hat t=w\,d\hat t/dl$, $(A+A^{\mathsf T})\hat t=0$, trace $0$, $\kappa A^{\mathsf T}\hat n+w\,d(\kappa\hat n)/dl=0$; the stated $h\lvert_\Gamma$; the shear solves $w\,dV/dl=AV$; the shape form and its hyperbolic speed; $H_{nn}$, $H_{bb}$, invariance of $H$ along the flow, the antisymmetric parts, and the Riccati equation for $\Theta$. Examples: screw motion along a helix ($a$ = torsion); $u=Re_\varphi+f(R)e_z$ on the circle $R=R_0$ ($a=-f'(R_0)/R_0$, $h(\hat n,\hat b)=-f'(R_0)$) | 22/22 True, "ALL CHECKS PASSED: True", exit 0 (`check_axis_frame.log`). In a first run two example lines printed False: the test file did not substitute the symbol for $f'(R_0)$ (a sympy `Subs` object was left in the matrix, visible in the printed gradient); fixed in the test file, no change to the statements. |
| `explore_no_parallel_current_general.py` | `../pyenv/bin/python -u -W ignore explore_no_parallel_current_general.py` | O9.9 for a symbolic function $w(x,y)$ with $\Delta w=w$ (the equation is used to eliminate $w_{yy}$ and its derivatives): the first-order equations for $(B_1,p_1)$; the identity $\operatorname{curl}_2\langle(J_1\times B_1)_\perp\rangle=-\tfrac32w\{w,\lvert\nabla w\rvert^2\}$ | 4/4 True, exit 0 (`explore_no_parallel_current_general.log`). A first run stopped with a Python error in a helper (differentiation with an empty variable list); fixed, no result was taken from that run. |
| `explore_no_parallel_current_allE.py` | `../pyenv/bin/python -u -W ignore explore_no_parallel_current_allE.py` | O9.9(4): jet-variable calculus with symbols for $w_x,w_y,w_{xx},w_{xy},\dots$, for $m,m',m'',\dots$ and for $g=E/m$ (with $g'=m-gm'/m$), $w_{yy}$ eliminated by $\Delta w=k^2g/m$, $k$ symbolic: background equations; first-order equations; $\operatorname{curl}_2\langle(J_1\times B_1)_\perp\rangle=\Lambda\{w,\lvert\nabla w\rvert^2\}$ with $\Lambda=-mm'/(2k^2)$; the special case $E=w^3$, $k^2=3$ gives $-w/2$, in agreement with the previous row after the change of normalisation ($B_1$ there is $\sqrt3$ times $B_1$ here) | 5/5 True, $\Lambda$ printed, exit 0 (`explore_no_parallel_current_allE.log`) |
| `explore_no_parallel_current.py` | `../pyenv/bin/python -u -W ignore explore_no_parallel_current.py` | O9.9 for the explicit background $w=e^x+e^y$: first-order equations (4 lines True); harmonics of the second-order sources; $\operatorname{curl}_2\langle(J_1\times B_1)_\perp\rangle=3XY(X^2-Y^2)\ne0$ with $X=e^x$, $Y=e^y$ (printed as "solvable: False"). The script also prints a transport equation and a residual for the harmonic $2k$; I did not analyse these and claim nothing from them. | exit 0 (`explore_no_parallel_current.log`) |
| `linear_rigidity.py` | `../pyenv/bin/python -u -W ignore linear_rigidity.py 5 8` | the same count for axisymmetric backgrounds, one Fourier mode $e^{ik\varphi}$ at a time, in $(R,z)$ | below (`linear_rigidity_small.log`) |

`deformation_module.py`, printed triples are the dimensions of 0-, 1-, 2-jets; "6" in the middle is the certificate
of Lemma D (logs `deformation_module_123.log`, `_4.log`, `_5.log`, `_6.log`, `_7.log`, `_8910.log`, `_altbase*.log`;
all exit 0):

| background | (Q): $d=5$ | $d=7$ | $d=9$ | $d=11$ | (Q)+$[Y,B]=0$ |
|---|---|---|---|---|---|
| 1 generic polynomial divergence-free | [3,8,12] | [3,8,8] | [3,6,6] | | [0,0,0] |
| 2 generic vacuum | [3,8,12] | [3,8,8] | [3,6,6] | | [0,0,0] |
| 3 ABC Beltrami | [3,8,12] | [3,8,8] | [3,6,6] | | [0,0,0] |
| 4 Solov'ev $F=3$ | [3,8,12] | [3,8,8] | [3,6,6] | | [1,1,1] |
| 5 Solov'ev $FF'=-1$ | [3,8,12] | [3,8,8] | [3,6,6] | | [1,1,1] |
| 6 field of test 8 | [3,8,12] | [3,8,8] | [3,7,7] | [3,7,7] | [2,2,2] |
| 7 $\nabla\varphi$ | [3,8,11] | [3,8,11] | [3,8,11] | | [2,3,4] |
| 8 Solov'ev $F=0$ (S0) | [3,8,12] | [3,7,9] | [3,7,9] | | [1,2,3] |
| 9 vacuum $(-x,-y,2z)$ (P) | [3,8,12] | [3,8,11] | [3,8,11] | | [1,2,3] |
| 10 planar field | [3,8,12] | [3,7,9] | [3,7,9] | | [1,2,3] |
| 1, 2, 4 at each of the base points $(\tfrac43,-\tfrac25,\tfrac37)$, $(\tfrac75,\tfrac13,-\tfrac27)$, $(-\tfrac54,\tfrac35,\tfrac12)$ | | | [3,6,6] each | | [0,0,0], [0,0,0], [1,1,1] |

(Commands for the last row: `--only 1,2,4 --base 4/3,-2/5,3/7 9`, and the same with `--base 7/5,1/3,-2/7` and
`--base -5/4,3/5,1/2`, logs `_altbase.log`, `_altbase2.log`, `_altbase3.log`; for row 6: `--only 6 5 7 9 11`.) The $d=9$ runs
take a few minutes each and stay below 1 GB. The script was extended (backgrounds 8–10) after the original runs of
backgrounds 1–7; a re-run of backgrounds 1–7 with the final script (commands `--only 1,2,3 5 7 9`, `--only 4,5 5 7 9`,
`--only 6 5 7 9 11`, `--only 7 5 7 9`; log `rerun_deformation_module.log`, every command exit 0) reproduced rows 1–7 of
the table exactly. The three alternative base points were re-run as well (log `rerun_deformation_module_altbase.log`,
each exit 0): $[3,6,6]$ for backgrounds 1, 2, 4 and $[0,0,0]$, $[0,0,0]$, $[1,1,1]$ for the smaller system, as in the last
row. (A first attempt of this re-run used a wrong argument syntax, `--base=...`, and stopped at once with a Python
error; no result was taken from it.)

`linear_rigidity.py` (complex dimensions of the jets of mode-$k$ solutions at a point, $d=5$ and $d=8$): for
$\nabla\varphi$: $k=0$: $m$-jets $[2,3,4,5]$ (the family $f(R)e_z$ and the rotation), $k=1$: 2, $k=2,3$: 0. For Solov'ev
$F=3$, a Solov'ev equilibrium with $FF'\ne0$, and an axisymmetric non-equilibrium field: $k=0$: 2, $k=1$: 2 (the
Killing fields), $k=2,3$: 2 at $d=5$ and **0 at $d=8$**.

Not machine-checked (proved by hand only): the uniqueness part of O1.5 (that there are no further solutions; it is
consistent with the exact jet counts of background 7), O1.7, O2.3, O3, O4.2–O4.3, O5, O6.1, O6.2 and the premises of
O6.3 (its algebra is checked), O7.1(ii),(iii), O8,
and in O9 everything beyond the pointwise identities and examples listed above: O9.3(2), O9.4 (in particular the
period identity, which is not tested numerically on a non-symmetric class), O9.5, O9.7, O9.10–O9.14, and in O9.9 the general
first-order reduction of item 1, the uniqueness claims of items 2 and 4, the rewriting of the obstruction in terms
of $\mu$, and the remarks on bounded continuations and superpositions in item 4.
