# The smooth case: what survives, and the two open problems

Setting and notation as in [proof.md §0](proof.md#0-statement), with $B$ only smooth. Evidence levels are given per
item. "Shell" always means the angular shell $s_1<s<s_2$ of the brief.

## 1. What survives without analyticity (CLAIM, proofs in proof.md §2)

Magnetic-time analyticity [6102a54e] is enough for everything in [proof.md §2](proof.md#2-waveforms-on-a-smooth-equilibrium):

- the codistribution $\mathcal D=\operatorname{span}\{dF_k\}$, $F_k=B^k(|B|^2)$, its rank and its kernel are invariant
  under the field-line flow (Lemma 2.1);
- on an irrational torus the rank is constant and the kernel line $N$ is tangent everywhere or nowhere (Lemma 2.2);
- tangent implies the Boozer form (Lemma 2.3), with no pressure gradient needed;
- if the rank is at most two on a core solid $V_{s_0}$, **an irrational torus of rank two in it is never transverse
  to $N$** (Lemma 2.4). The proof only uses that the given tori shrink to a closed line;
- **Proposition 2.5.** If on a core tube $V_{s_0}$ all triple products $\det(\nabla F_i,\nabla F_j,\nabla F_k)$
  vanish, irrational tori are dense, and no torus lies in $Z_1\cup Z_\parallel$, then $B$ is rotationally symmetric on
  $V_{s_0}$. This is a pressure-free form of "triple product implies axisymmetry" for a filled smooth tube.

So for smooth fields the weak, pointwise condition $r\le2$ near the axis already gives the rotation when irrational
tori are dense. What a smooth field lacks is any link between the shell and the core.

## 2. Where the analytic proof uses analyticity in space

| Step of [proof.md](proof.md) | Use | Smooth status |
|---|---|---|
| Lemma 3.1 | The identity theorem carries $r\le2$, $dp(X_{ij})=0$ and (E) from the shell across the flux surfaces to the core. | **Fails.** Each identity is a closed differential condition on $B$ that can hold on $s>s_1$ and fail on $s<s_1$ with a flat transition. This is the seed step. |
| Lemma 3.2 | A rational plateau spreads to all of $U$. | Fails; a smooth $\iota$ can have plateaus and irrational bands. Not needed if irrational tori are dense near the axis. |
| Lemma 3.3, §5.3 descent | Finitely many exceptional tori; finitely many critical components; even number of half-branches. | Fails; isodynamic or rank-one tori may accumulate. Could be replaced by hypotheses as in Proposition 2.5. |
| Lemma 4.1, §4.2 | The phase $\theta$ and the form $\gamma$ extend from a rank-one shell to the whole enclosed disk, where the index argument runs. | Fails. On the shell alone the section is an annulus and the index argument gives nothing. |
| §6 | The identity theorem carries $[R,B]=0$ from a core tube to $U$. | **Fails.** This is the extension step. |

## 3. The open seed problem

**Problem S (standalone smooth shell).** Let $(B,p)$ be a smooth equilibrium, $B\neq0$, on a neighbourhood of a
compact shell of nested regular tori $S_s$, $s_1\le s\le s_2$, with $p$ constant on each, and let every $S_s$ be
angular quasisymmetric with one primitive helicity and nonconstant strength. Is the generator $K$ the restriction of
a rotation field on some open sub-shell?

By [22ddbfcd] a rotation on an open sub-shell gives it on the whole shell. Known positive cases:

- an open resonant sub-band [b018fce0];
- the shell bounds a vacuum solid [ff4c5d30];
- one torus of the shell is a torus of revolution with rotational strength [adc439ff];
- $K(|K|^2)=0$ on a full-profile shell [6628b8e7];
- **new: the shell lies in a real-analytic filled equilibrium** (Theorem A), with any pressure or current;
- **new: the smooth equilibrium is filled and the three identities of Lemma 3.1 hold on a core tube** with dense
  irrational tori and no torus in $Z_1\cup Z_\parallel$ (Proposition 2.5 uses only $r\le2$).

What stays open is exactly the case where nothing connects the shell to an elliptic closed line: a shell with no
filling, or a filling that is non-analytic between the shell and every elliptic closed line. A local theorem
(analytic $B$ on the shell only) would close it for analytic fields; this is the standalone question
[5c4e1065], [2f603818]. The new objects of the analytic proof exist on any smooth shell and may help there:

- the normalized generator $u=K/A$ and the closed form $\eta=d\Psi/A$ are determined by $B$ alone where $r=2$ and
  $A\ne0$: $u=X_{ij}/a_{ij}$, $\eta=\beta_{ij}/a_{ij}$. So the shell hypothesis is equivalent to three closed
  pointwise identities on $B$ (Lemma 3.1) plus periodicity. A standalone analytic shell is therefore the same as a
  solution of the overdetermined system "MHS, $r\le2$, (E)" on an open set with compact leaves.

### Transverse rational bands

Let the shell have $\iota\equiv p_0/q_0$ with $Mp_0\neq Nq_0$ on a band. I treat constant pressure on the band; with a
pressure gradient the period below varies with $s$ and $\tilde B$ no longer preserves $B^\flat$, and I did not work
out the analogue. The band then has this exact description (CLAIM; derivation in
[proof.md §5.3](proof.md#5-rank-two) and the lines below):

- $\tilde B=B/|B|^2$ generates a free circle action of constant period $T=\oint B\cdot dl$. The band is a principal
  circle bundle over an annulus $\mathcal A$ with area form $\bar\omega$ ($\pi^*\bar\omega=\iota_B\Omega$), and
  $\alpha=B^\flat$ is a connection form with curvature $\lambda\bar\omega$; $\lambda=J\cdot B/|B|^2$ is a function on
  $\mathcal A$.
- The shell tori are the preimages of the closed level curves of a function $\Psi$ on $\mathcal A$, and
  $K=\operatorname{hor}_\alpha(X_\Psi)+A(\Psi)\tilde B$ with $X_\Psi$ the Hamiltonian field of $\Psi$ for $\bar\omega$.
  Any such $K$ commutes with $\tilde B$ and preserves $|B|^2\Omega=\alpha\wedge\pi^*\bar\omega$.
- $\mathcal L_K\alpha=(\lambda+A'(\Psi))\,d\Psi$, so the defect is $h=-(\lambda+A')$. The orbits of $K$ close after
  time $2\pi$; differentiating this condition in $\Psi$ (the holonomy of $\alpha$ around a level curve changes by
  the curvature between neighbouring curves) gives $A'(\Psi)=-\langle\lambda\rangle_\Psi$, the mean of $\lambda$ over the
  level curve in the Hamiltonian time of $X_\Psi$. Hence $h=\langle\lambda\rangle_\Psi-\lambda$: it has zero mean on
  each torus and is nonzero exactly when $\lambda$ varies along the level curves of $\Psi$. Transport ($Bh=0$) is
  automatic and gives nothing more.
- The only remaining conditions are $K(|B|^2)=0$ and flatness of the metric.

Hence on a transverse rational band **nothing in the bundle structure forces $h=0$**, and a rotation needs $h=0$
first (a rotation preserves $B^\flat$). What does force a rotational subinterval, without quasisymmetry at the core:

1. real-analyticity of $B$ on the solid enclosed by the band (Theorem A, case 5.3). The mechanism is: all lines
   close on the solid; the shift-invariant functionals of the waveform are analytic first integrals constant on the
   band tori; one of them has an elliptic closed line $\Gamma'$ in the solid (not necessarily the given axis);
   identity (E) makes the tori around $\Gamma'$ Boozer; the filling theorem applies around $\Gamma'$;
2. one torus of revolution with rotational strength [adc439ff].

For a smooth non-analytic constant-pressure band I found no further mechanism. This is the sharpest form of the open
seed problem: **a smooth force-free band of closed lines, quasisymmetric with $\lambda$ varying along the tori.**

## 4. The open extension problem

**Problem X (flat symmetry breaking across a flux surface).** Does there exist a smooth equilibrium $(B,p)$ on a
solid torus $U$, with $B\ne0$ and nested tori filling $U\setminus\Gamma$, and a rotation field $R$ with $[R,B]=0$ on
$\{s>s_1\}$ but not on $\{s<s_1\}$?

- A positive example answers 2.a and both versions of 2.b positively (take any non-resonant axisymmetric shell).
- By Theorem A no such $B$ is real-analytic on $U$. More precisely $[R,B]$ vanishes to infinite order on $S_{s_1}$.
- By [88a3983a] an example cannot be assembled from pure-type shells without $B=0$ between them. In particular
  there is no "dead layer" in $\mathbb R^3$ joining two regions with different axes: a field invariant under two
  rotation groups is a monopole field (meeting axes), uniform (parallel axes) or zero (skew axes), and the first two
  have no compact invariant tori. In the flat periodic cylinder the uniform axial field is such a layer, and there
  the extension step fails for a trivial reason: a round tube about one axis inside a round shell about a parallel
  axis, with $B=e_z$ between them ($B=\nabla\psi\times e_z+e_z$, $\Delta\psi=-G'(\psi)$, $\psi$ radial about the
  respective axis and constant in between; CLAIM). Translation along $z$ still preserves that field.
- The waveform machinery gives no obstruction here: every identity of Lemma 3.1 holds trivially on the symmetric
  side and is not required on the other.
- **Exact reformulation.** The defect $b=[R,B]$ of any solution of Problem X is a smooth solution of the
  equilibrium equations linearized at $B$ itself (because $R$ is Killing): $\operatorname{div}b=0$,
  $\operatorname{curl}b\times B+J\times b=\nabla(Rp)$, with $b=0$ on $\{s>s_1\}$. So Problem X asks for a failure
  of one-sided unique continuation, across a flux surface, for the linearized equilibrium operator.

### 4.1 First order in the periodic cylinder: where a flat one-sided variation can start

Model: periodic cylinder, base $B_0=(0,B_\theta,B_z)(r)$ smooth with $B_z\neq0$, $\mu=B_\theta/(rB_z)$, $p_0'$ from radial
balance. A first variation is a smooth solution $(\delta B,\delta p)$ of the linearized equations; its Fourier modes
$e^{i(m\theta+kz)}$ decouple. $F=k\!\cdot\!B_0=B_z(m\mu+k)$; a zero of $F$ is a resonance of the mode, simple iff
$\mu'\neq0$ there.

**Reduction (exact, [checks/newcomb.txt](checks/newcomb.txt)).** With $\delta B_r=iF\xi$: $\delta p=-p_0'\xi$,
$\delta B_\theta$ and $\delta B_z$ are algebraic in $\xi,\xi'$ (the coefficient is $i|B_0|^2k_0^2/k$, never zero), and
the radial row is Newcomb's equation
$$
(f\xi')'=g\xi,\qquad f=\frac{rF^2}{k_0^2},\quad
g=\frac{2k^2}{k_0^2}p_0'+\frac{k_0^2r^2-1}{k_0^2r^2}rF^2+\frac{2k^2}{rk_0^4}\Big(kB_z-\frac{mB_\theta}{r}\Big)F,\quad
k_0^2=k^2+\frac{m^2}{r^2}.
$$
At a zero of $F$: $g=2k^2p_0'/k_0^2$. For $k=0$: $g/f=(m^2-1)/r^2$.

**Proposition X1 (CLAIM).** Let $(\delta B,\delta p)$ be a $C^\infty$ first variation with $\delta B=0$ for $r>r_1$, and
$(m,k)\neq(0,0)$.

1. If every zero of $F_{mk}$ in $(r_0,r_1]$ is simple, the $(m,k)$ mode vanishes on $(r_0,r_1]$. The same holds at a
   zero $\rho$ of any finite order when $k=0$, and at a double zero when $p_0'$ vanishes to second order at $\rho$.
2. Hence if $\mu'\ne0$ on $(r_0,r_1]$, the whole non-symmetric part of the variation vanishes for $r>r_0$. **With
   shear, no flat one-sided first variation exists**, whether $r_1$ is rational or irrational, with or without a
   pressure gradient. This answers the brief's question about simple resonances.
3. At a zero $\rho$ of $F_{mk}$ of order $n\ge2$ with $k\ne0$ and $p_0'(\rho)\neq0$: a nonzero solution on
   $(\rho-\epsilon,\rho)$ that is flat at $\rho$ exists iff $p_0'(\rho)>0$ (the Suydam-stable sign at zero shear). It
   is unique up to a factor, $\xi\sim(fg)^{-1/4}\exp(-\int\sqrt{g/f})\approx\exp(-c/(\rho-r)^{\,n-1})$. For
   $p_0'(\rho)<0$ all solutions oscillate with unbounded derivatives.
4. Force-free base, or $p_0'=0$ near $\rho$, $k\neq0$: near the resonance $g/f\approx4k^3/(K(m\mu+k))$,
   $K=m^2+k^2\rho^2$. For $n=2$ the point is regular singular and item 1 applies: nothing starts at a double zero.
   For $n\ge3$ ($\mu'=\mu''=0$ at $\rho$) a flat solution exists exactly on the side where $k(m\mu+k)>0$, unique up
   to a factor, $\xi\approx\exp(-c/|r-\rho|^{\,n/2-1})$.

*Proof.* On an interval without zeros of $F$ the equation is a regular linear ODE and determines the mode, so a
mode that vanishes to first order at one point vanishes on the interval. Let $\rho$ be a zero of $F$ and the mode
vanish on $(\rho,\rho+\epsilon)$. Then $\delta B_r$ is smooth and flat at $\rho$, and so are $\xi=\delta B_r/(iF)$ and
$(r-\rho)\xi'$ from the left, since $F=(r-\rho)^n\tilde F$ with $\tilde F(\rho)\ne0$. The vector
$\eta=(\xi,(r-\rho)\xi')$ satisfies $(r-\rho)\eta'=A(r)\eta$, and $A$ is bounded iff $(r-\rho)f'/f$ and
$(r-\rho)^2g/f$ are bounded: that is the case for $n=1$, for $k=0$, and for $n=2$ when $p_0'=O((r-\rho)^2)$. Then
Gronwall gives $|\eta(r)|\ge|\eta(r_2)|\,(|r-\rho|/|r_2-\rho|)^C$, so a flat $\eta$ is zero. This proves 1 and 2. For 3
put $\zeta=\int dr/f$; then $\xi_{\zeta\zeta}=fg\,\xi$ with $fg\sim C\zeta^{-2n/(2n-1)}$, $C$ of the sign of
$p_0'(\rho)$, and the Liouville–Green theorem applies (the error-control integral converges because
$2n/(2n-1)<2$). For 4 the same with $fg\sim C\zeta^{-3n/(2n-1)}$ and $3n/(2n-1)<2$ iff $n\ge3$. $\square$

**Examples (numerical).** In both, $m=1$, $r_s=1$, the base is real-analytic, $G$ is a Gaussian, and $P$ is the
amplitude of a bump of the profile at $r=0.5$.

| | pressure | force-free, variable $\lambda$ |
|---|---|---|
| mode, twist | $k=-1$, $\mu=1+(1-r)^2$ (double zero of $F$) | $k=-\tfrac12$, $\mu=\tfrac12-(1-r)^3+P\,r^2G(r;0.5,0.12)$ (triple zero) |
| pressure | $p_0'=r[0.02\,G(r;1,0.25)+P\,G(r;0.5,0.12)]$, so $p_0'(r_s)>0$ | $p_0'=0$ |
| marginal amplitude | $P^*=-1.863748697$ (one zero of $\xi$) | $P^*=-14.828180753$ (no zero; $\mu$ ranges over $[-3.52,0.5]$) |
| base | $B_z^2\ge0.32$ | $B_z^2\ge0.15$ |

At $P^*$ the growing part of the solution regular at the axis changes sign. **Matching test**
([checks/flat_match.txt](checks/flat_match.txt)): the flat branch is computed independently by integrating away from
$r_s$, where it is the dominant solution (two different starts agree to $10^{-10}$ or better at $r_s-r\ge0.05$).
The log-derivative $\xi'/\xi$ of the axis-regular solution agrees with it to $1\times10^{-13}$ (pressure) and
$7\times10^{-11}$ (force-free) at $r_s-r=0.10$, and to $4\times10^{-11}$ and $5\times10^{-9}$ at $0.05$. The flat
branch falls by $3.6\times10^{-11}$ (pressure, to $r_s-r=0.012$) and $3.1\times10^{-4}$ (force-free, to $0.004$)
from its value at $r_s-r=0.30$. The rule of this test was fixed before its first run and was met.

Earlier comparisons with the first-order Liouville–Green form, kept as records:
[flat_mode.txt](checks/flat_mode.txt) (pressure; deviation of $\xi'/\xi$ about $8.1\,(r_s-r)^2$, $0.5\%$ at $0.025$;
my first fixed $3\%$ threshold failed at the outermost point and I replaced it by a convergence test after seeing
the output); [flat_mode_ff_first.txt](checks/flat_mode_ff_first.txt) (force-free, $k=-1$, $P\ge-60$: no marginal value
in that family); [explore_ff.txt](checks/explore_ff.txt) (zero counts over other families); and
[flat_mode_ff.txt](checks/flat_mode_ff.txt) (force-free, $k=-\tfrac12$: the pre-set rule "below $2\%$ at
$r_s-r=0.01$" was **not** met, the deviation is $9.9\%$ there and decreases monotonically; the first-order form
converges only like $\sqrt{r_s-r}$ in this case, which is why I moved to the matching test).

So in this model there are base equilibria, cylindrically symmetric and even analytic, one with pressure and one
force-free with variable current, each with a nonzero smooth first variation of one helicity that is regular at
the axis, vanishes identically outside $r_s$ and is flat there. **At first order the extension step fails at an
isolated shearless resonance with $p_0'>0$, and for force-free bases at a resonance where the twist is stationary
to second order, on the side where $k(m\mu+k)>0$.** At simple resonances, on bands of closed lines (brief), and at
double zeros of force-free bases it holds. Mixed cases (a zero of $p_0'$ of finite order at a degenerate resonance)
were not worked out.

**Proposition X2 (exact equilibria with a second symmetry; CLAIM).** Let $B\ne0$ be a smooth equilibrium in the
periodic cylinder that is invariant under one helical (or translation) field $V=k\partial_\theta-m\partial_z$,
$(m,k)\ne(0,0)$, $m\neq0$, and cylindrically symmetric on $r>r_1$. Then it is cylindrically symmetric on $r>\rho$,
where $\rho\le r_1$ is the first radius, going inward from $r_1$, at which $F_{mk}=k\!\cdot\!B$ of the symmetric part vanishes
($\rho=0$ if there is none). So **within one helicity, symmetry breaking can only start at a resonance of that
helicity.**

*Proof.* Write $B=\nabla\psi\times W+gW$, $W=V/K$, $K=m^2+k^2r^2$, with $\psi,g,p$ functions of $(r,u)$,
$u=m\theta+kz$. Force balance gives $\nabla p\parallel\nabla g\parallel\nabla\psi$ and
$$
\frac1r\partial_r\Big(\frac{r\,\partial_r\psi}{K}\Big)+\frac{\partial_u^2\psi}{r^2}
=-p'(\psi)-\frac{gg'(\psi)}{K}-\frac{2mk\,g(\psi)}{K^2}
$$
wherever $d\psi\ne0$ and the profiles are functions of $\psi$ (exact: [checks/helical_gs.txt](checks/helical_gs.txt)).
On $r>r_1$, $\psi=\psi_0(r)$ with
$\psi_0'=rF_{mk}$. Let $r_0\le r_1$ with $B$ cylindrical on $r>r_0$ and $\psi_0'(r_0)\ne0$. Near the circle $r=r_0$
the levels of $\psi$ are connected curves and $d\psi\ne0$, so $p=P(\psi)$, $g=G(\psi)$ with $P,G$ smooth across
$\psi_0(r_0)$. The radial solution $\tilde\psi$ of the equation with the Cauchy data of $\psi_0$ at $r_0$ exists
near $r_0$, and $w=\psi-\tilde\psi$ satisfies a linear elliptic equation $Lw=c(r,u)w$ with bounded $c$ and vanishes
on $r>r_0$. By unique continuation (Aronszajn) $w=0$ near the circle. So the set of such $r_0$ is open and closed in
the interval where $\psi_0'\neq0$. $\square$

At the resonance the profiles are no longer Lipschitz functions of $\psi$ and the argument stops. Proposition X1
says that at first order nothing starts at a simple resonance, and the example says that something can start at a
shearless one.

What this does and does not show:

- It is first order only, and the variation keeps one helical symmetry, so it is not an example for 2.a, even in
  the cylinder. A single helicity has no further resonances at higher orders (all harmonics $j(m,k)$ resonate on the
  same surface), so an exact helically symmetric continuation is plausible: at each order the forced equation has two
  constants for two conditions (flat at $r_s$, regular at the axis), and the harmonic $j=1$ fixes the amplitude
  expansion of $P$. This is heuristic; no order beyond the first was computed. The genericity condition it needs
  at second order holds in both examples: the second harmonic $(2m,2k)$ is not marginal at $P^*$
  (numerical, [checks/harmonic2.txt](checks/harmonic2.txt)). In helical Grad–Shafranov terms the
  profile $p(\psi)$ is not Lipschitz at $\psi(r_s)$ (the helical flux has an inflection there), which is why
  Aronszajn-type unique continuation does not apply.
- **In a torus the same count is overdetermined (heuristic).** Take an axisymmetric base and toroidal number
  $n\ne0$ at a shearless surface $q=m_0/n$ with the Mercier-stable sign. The poloidal harmonics are coupled. Near the
  surface only the resonant harmonic $m_0$ has a flat branch; every other harmonic is non-resonant there, obeys a
  regular equation with a flat source, and must have zero Cauchy data on the surface because the variation
  vanishes outside. So the variations that are flat at the surface form one line, with all sidebands slaved to the
  resonant amplitude. Regularity in the interior is then one condition for each coupled harmonic: $M$ conditions
  for $M$ harmonics, against one in the cylinder, where the harmonics decouple and $M=1$. Equivalently: a solution
  of the fixed-$n$ linearized equation, elliptic inside, that is flat on the boundary surface is an overdetermined
  problem of Schiffer type, solvable in the cylinder by symmetry. With $M=\infty$ a flat one-sided first
  variation does not exist for a generic axisymmetric base, even at a shearless surface. It may exist for
  specially shaped bases: in an expansion in the inverse aspect ratio the sidebands $m_0\pm j$ appear at order
  $j$, as do the shape harmonics $j$ of the surface. Not computed. The slaving of sidebands is the familiar
  structure of the toroidal internal kink, where the $m=2$ sideband of the $m=1$ displacement extends beyond the
  $q=1$ surface (Bussac, Pellat, Edery, Soulé 1975; quoted from memory, not re-derived here).
- The same count shows why the helical continuation in the cylinder is not overdetermined: all harmonics
  $j(m,k)$ are resonant on the same surface and each has its own flat branch.
- Higher orders in a torus bring, in addition, resonances of the harmonics $jn$ at sheared rational surfaces inside,
  each a solvability condition. Not tested.
- It does not contradict Theorem A: the variation is flat, hence not analytic, although the base is.
- For a proof of the extension step this means: a local argument at the gluing surface needs a hypothesis there
  (shear, or the sign of the pressure gradient), because flat local solutions exist at degenerate resonances. Without
  such a hypothesis the obstruction in $\mathbb R^3$, if there is one, is global: it sits in the interior
  regularity of the slaved sidebands.

I did not find a proof or a construction for Problem X itself.

## 5. Ideas not pursued

- **Quasi-analytic classes.** Lemmas 3.1, 3.2 and §6 only need the identity theorem, and Lemma 3.3 and the descent
  need tame geometry. Both hold in o-minimal structures generated by quasi-analytic Denjoy–Carleman classes
  (Rolin–Speissegger–Wilkie). Theorem A plausibly extends to equilibria definable in such a structure. Not checked.
- **Analytic shell with a smooth core.** If $B$ is analytic on a neighbourhood of the closed outer solid
  $\{s\ge s_1'\}$ only, the proof gives nothing, because no elliptic closed line is reached.
