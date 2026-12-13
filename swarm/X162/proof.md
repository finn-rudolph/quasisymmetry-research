# From a Boozer helicity to one spatial rotation

## Statement and status

Use [Question 1](../../OPEN_QUESTIONS.md#L25). Let smooth $B,p$ on a Euclidean solid torus satisfy $B\ne0$, $\operatorname{div}B=0$, $J=\operatorname{curl}B$ and $J\times B=\nabla p$. Let the axis be an embedded closed magnetic field line. The punctured solid is regularly foliated by the given nested magnetic tori. The flux label may be arbitrarily degenerate at the axis. A singular choice of parameter on a regular band is harmless by [regular relabeling](geometry.md#1-the-regular-interval). Pressure is constant on each torus and nonconstant somewhere in the solid. On **every** regular torus take $|B|=b_s(M\vartheta_B-N\varphi_B)$ with one primitive $(M,N)$ and nonconstant $b_s$. Use the joint covariant and contravariant convention of [X145 §1](../X145/surface.md#L17).

**Theorem.** There is one line about which every rotation preserves the magnetic field and each given torus. The axis is a circle. In the preferred meridian and zero-linking longitude the primitive helicity is $(1,0)$ up to sign.

**Audit verdict.** The cited independently accepted results compose. [X161's referee](../X161/REVIEW.md#L64) closes the last first-degree case. No parallel-current flux profile, sign of the pressure slope or finite type of the original label is assumed. The [verdicts by link](result.md#verdicts-by-link) give the evidence. The [force-free supplement](force_free.md) treats removal of pressure nonconstancy separately.

## Proof

**1. Form the action.** Put $F=|B|^2$, $\alpha=B^\flat$ and write Euclidean volume as $\Omega=ds\wedge\nu_s$ in a regular label. The leaf forms $\alpha|_{S_s},\iota_B\nu_s$ are a closed coframe by force balance and divergence. Normalize their periods on transported cycles. This gives smoothly varying Boozer angles, unique up to translations at fixed marking. A nonzero Fourier coefficient of $F$ persists locally, fixing its primitive frequency line even if the waveform has smaller period. Hence one globally defined generator
$$
 K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}
$$
has least period $2\pi$, preserves $F$, volume and $B$, and is tangent to the given leaves. Write $A=B\cdot K$ and $d\Psi=\iota_K\iota_B\Omega=w_s\,ds$. Both $A,w_s$ are flux functions. For $\lambda=J\cdot B/F$ and $\bar\lambda=\langle\lambda\rangle_K$, averaging Cartan's identity gives
$$
 dA+(A/F)\,dp+\bar\lambda\,d\Psi=0,\qquad
 \mathcal L_K\alpha=-h\,d\Psi,\quad h=\bar\lambda-\lambda,\quad Bh=0.
$$
At $w_s=0$ two strengths on the same leaf give $dA=dp=0$ there. Divergence gives $B\lambda=-\nabla p\cdot\operatorname{curl}(B/F)=0$ there, so $h=0$ since $B$ is parallel to $K$. Elsewhere $J=-p_\Psi K-(A_\Psi+h)B$ gives the transport by divergence. Transport alone allows $h$ to vary between closed lines. See [S6, 47–83](../../rounds/R22/strategy/strategy.tex#L47), [Q5 §1a](../../rounds/R22/strategy/REVIEW.md#L26) and [the coframe check](geometry.md#1-the-regular-interval).

**2. Reach the axis.** [X72 v5](../X72/REVIEW.md#L137) and [S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732), [Q5 §2](../../rounds/R22/strategy/REVIEW.md#L30) give constant axial strength, $A_0\ne0$, $M=1$ after sign, smooth free extension of $K$ and smooth $\Psi$ with $d\Psi=0$ on the axis. The curvature $k$ is everywhere positive. The [direct check](geometry.md#2-crossing-the-core) uses enclosed volume and the finite return, allowing flat labels.

The transverse Hessian of $\Psi$ has constant rank by the action. A saddle would have opposite signs on rays meeting a common torus. At rank zero use [X156](../X156/REVIEW.md#L24) including both quartic means and [the corrected trace](../../rounds/R22/strategy/review/moments.md#third-jets). At rank one use [X157](../X157/REVIEW.md#L13) including both orientations and the [smooth slice argument](../X157/constant.md#L176) at zero mixed cubic. Each gives a circle. The [rank check](geometry.md#3-all-ranks-and-their-exact-inputs) verifies the input estimates, including on pressure plateaus.

**3. Test a definite primitive.** The signed primitive labels the same nearby tori. [Q5 §4a](../../rounds/R22/strategy/REVIEW.md#L64) or the [direct disk construction](geometry.md#4-a-direct-definite-boozer-disk) gives a smooth Cartesian Boozer disk in toroidal flux $\psi$, with angle $\theta=\vartheta_B-N\varphi_B$, nonzero $w(0)=(\iota-N)(0)$ and nonzero linear strength variation. Normalize core strength and its linear disk coefficient to one. Use $l=g\varphi_B$ with $2\pi g$ the full axial length, $n=w(0)/g$, $D=\partial_l$. Make the $d\psi$ coefficient $\beta$ of $\alpha$ mean zero, and set the pure second-coordinate cubic coefficient $c_{03}$ of strength to zero by flux translations. Subtract the zero-mean particular solution from $\beta$. The difference satisfies $(D+(w/g)\partial_\theta)H=0$. A nonzero finite jet forces a fixed Fourier coefficient to persist down to every sufficiently small radius, hence an initial rational plateau $w=p_*/q$. In each degree $j$ the possible positive indices have $m\le j$, $j-m$ even and $q\mid m$, with $D(a+ib)=imn(a+ib)$ for the cosine and sine coefficients $a,b$. The squared amplitude of any present real pair is positive at every arclength.

Use Riccati and the ten forced identities at level six from the embedding. The [disk check](disk.md#3-checking-the-level-six-dictionary) matches gauges, orders and all pair increments. As an additional check, $H$ equals $w$ times the [smooth potential](geometry.md#a-smooth-potential-for-the-fluctuating-covector). Consider the **first** nonzero degree of $H$.

| First degree | Possible $q$ | Consequence |
|---|---|---|
| One | 1 | Step 4 below |
| Two | 1 or 2 | [X159](../X159/REVIEW.md#L9) excludes this even with simultaneous cubics |
| Three | 1 or 3 | [X152 V and its smooth corollary](../X152/REVIEW.md#L19) exclude both cubic modes, even together |
| Four, later or none | Unrestricted for this test | [X151](../X151/REVIEW.md#L13) with [X153](../X153/REVIEW.md#L430) gives constant curvature, torsion and tilt |

The last test allows arbitrary degree four, a flat difference or no plateau, retaining transform derivatives when needed. The fixed vector $\tau\mathbf t+k\mathbf b_{\rm Frenet}$ has zero pairing with total displacement, so $\tau=0$ and the closed axis is a circle.

**4. Exclude the first pair.** Here $w$ is a signed nonzero integer. Take formal Taylor series at any real arclength and then take fractions. All ten equations are differential identities with common real profiles, arbitrary pressure slope, zero transform derivatives and both phases of every permitted pair. Set $u=e^{il/g}$, $\xi=u^{|w|}$, $I=i\operatorname{sgn}w$. Then $D\xi=In\xi$ and each real pair has exactly [X161's Laurent form](../X161/theorem.md#L16). Write $\sigma$ for the disk tilt and $\tau$ for torsion. By [X152 R–S](../X152/REVIEW.md#L58) and [X160](../X160/REVIEW.md#L7), $k,\xi$ are algebraically independent and $\mathbb C\langle k,\sigma,\tau,u\rangle_D$ has transcendence degree two. It is finite over $\mathbb C(k,\xi)$ by [separability](fields.md#1-a-finite-common-field).

Now apply [X161's four-row theorem](../X161/theorem.md#L9), [ACCEPTED](../X161/REVIEW.md#L64). Its [longitudinal identities](../X161/rows.md#L10) $Q_2,C_{32},Q_3,C_{43}$ are a subset of the forced equations. A place over $k=\infty$ with generic clock always exists. At a pole of $P=D\log k$ the four possible leading squares of $P/k$ are excluded by first-harmonic comparisons. For bounded $P$ the coefficient derivative matters. At an oriented clock end $t=0$ the successive limits and two-variable calculation leave one last resonance. The required vanishing contradicts a quadratic with leading coefficient $31/30$ in a nonzero first amplitude times a free parameter. See [fields §4](fields.md#4-curvature-infinity-over-generic-clock) and the [projection check](projection.md), including a direct comparison at $t^2Z^4$ with $Z=1/(kt)$. This proof needs no prior tilt test at clock infinity. The field hypotheses above use level six even though the four rows themselves occur by level five.

**5. Recover the rotation.** Once the axis is a circle, [X154 items 1–2](../X154/REVIEW.md#L515) give actual equality of $K$ with the unit rotation on an open core neighborhood, including smooth flat departures in the initial data. [X155 §§5–6](../X155/REVIEW.md#L97) and [Q5 §5c–d](../../rounds/R22/strategy/REVIEW.md#L122) propagate that same rotation through the connected regular interval, including arbitrary zeros of $A$. See the [endpoint check](geometry.md#5-from-one-circle-to-the-whole-solid). Its flow stays on each compact torus and preserves $B$ since $[K,B]=0$. Continuity includes the core and any regular outer boundary. A nearby rotational longitude has zero linking with the circle, proving the helicity assertion.
