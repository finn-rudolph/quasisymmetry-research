# Pressure audit of the angular implication

**ACCEPTED.** [X162's implication](../X162/proof.md) with the [supplement](../X162/force_free.md) holds with the global pressure condition deleted. This is an independent check of scope and composition. I use the accepted internal theorem verdicts, including [X161](../X161/REVIEW.md#L5). My additional lower-order test is unnecessary here.

Keep the [Question 1](../../OPEN_QUESTIONS.md#L5) geometry in [X162's statement](../X162/proof.md#L3). The whole punctured solid is smoothly and regularly foliated by the nested compact magnetic tori, collapsing to one embedded closed magnetic field line. The axis label can be arbitrarily degenerate. Use smooth scalar MHS, $B$ nowhere zero, $p$ constant on each torus and exact dependence of strength on one fixed primitive phase in **joint** Boozer angles, with strength varying on **each** torus. Then one Euclidean rotation group preserves $B$ and every one of these tori. The magnetic axis is a circle. The primitive phase is QA in the meridian and zero-linking longitude.

The new logical case is $p$ constant throughout. The regular foliation is still part of the data. None of the implications below needs an extension of the field outside the solid or a pressure-changing perturbation.

For clarity, the following are my checks on how the two pressure regimes fit together.

* Everywhere in the regular reduction $J$ is tangent. Where $dp\ne0$ this follows from $Jp=0$ and regularity of the label, and where $dp=0$ it follows from the force equation. At the core $dp=0$ by equal pressure values on opposing rays of each small torus. The curvature argument in §2 therefore has the same input in both regimes.
* In the rank-zero case with variable pressure, at $w_s\ne0$ the averaged equation gives $\bar\lambda=-A_\Psi-Ap_\Psi/F$. Take secants against $1/F$ between the two intersections with an opposite ray pair along a fixed principal normal. Since $\partial_{N_f}(1/F)\ne0$, the ratio of differences is bounded by smoothness and the one-dimensional mean value theorem. This bounds $p_\Psi$ because $A_0\ne0$, then $A_\Psi$ too. Therefore $dp,dA=O_3$ and $B\lambda=A p_\Psi BF/F^2=O_3$, with zero speeds handled in §1. In rank one the signed-square construction works for $p(H)$ just as for $A(H)$. X157 allows arbitrary $p_H(0)$.
* For the definite case with varying pressure the right side of the transport equation in (2) becomes $(G_l)_\psi+\omega I_\psi+p_\psi S$, $S=(G_l+\omega I)/F$. Its average is zero. Subtract the centered particular solution $(p_\psi/\omega)R^{-1}(S-\langle S\rangle_\theta)$, where the inverse is the rotation primitive of §3. Apply the same pair test to the difference, retaining the particular solution in all shape equations. This agrees with [X162's disk identity](../X162/disk.md#1-the-equations-in-one-gauge). Setting $p_\psi=0$ is regular here because $\omega(0)\ne0$.
* The rotation and continuation inputs use the undivided defect, total pressure $p+F/2$ and, where $A=0$, a smooth pressure function of the regular primitive. All are available. The variation on a regular endpoint torus used in §4 is strength variation.

## 1. Action, current and resonance

Write $F=|B|^2$, $\alpha=B^\flat$, $J=\operatorname{curl}B=\lambda B$, $\Omega$ for volume. Then $\lambda=J\cdot B/F$ is smooth and $B\lambda=0$. This says nothing yet about different closed magnetic lines on the same leaf.

On any regular band choose an outward label $s$ and write $\Omega=ds\wedge\nu_s$. The forms $b=\alpha|_{TS_s}$ and $c=\iota_B\nu_s$ are closed on the torus because $d\alpha=\iota_J\Omega$, $J$ is tangent and $B$ is solenoidal. They satisfy $b\wedge c=F\nu_s$ and are dual to $Y=B/F$, $Z=\nabla s\times B/F$. Integrating them and normalizing the two periods on transported cycles gives a degree-one covering by the angle map, hence a diffeomorphism. A different regular label multiplies $c$ by a leaf constant. A different choice of origins changes only translations. These are precisely the joint period angles of [X145 §1](../X145/surface.md#L17) and [S6](../../rounds/R22/strategy/strategy.tex#L47). The families can be taken smooth locally by smooth dependence of the forms and cycles. A nonzero Fourier coefficient of $F$ persists on a neighborhood, so the primitive frequency line is unambiguous even for waveforms with a smaller period.

Thus $K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}$ is smooth, of least period $2\pi$, and preserves $F$, $s$, $B$ and $\Omega$. Indeed $Y$ is a constant vector in each angle chart, and $F\nu_s=b\wedge c$. We have
$$
 A=b(K),\quad w_s=c(K),\quad K=A Y+w_s Z,\quad
 d\Psi=\iota_K\iota_B\Omega=w_s\,ds .
$$
Here $w_s$ is a coefficient. It and $A$ are functions of the leaf and cannot vanish together. With $\bar\lambda$ the $K$-mean, Cartan's formula and averaging pullbacks over one period give
$$
 \mathcal L_K\alpha=dA+\lambda d\Psi,\qquad
 dA=-\bar\lambda d\Psi,\qquad
 \mathcal L_K\alpha=-h\,d\Psi,\quad
 h=\bar\lambda-\lambda,\quad Bh=0 .
 \tag{1}
$$
Commutation gives the last transport equation. For general pressure the first equation acquires $(A/F)dp$ on the right, and the same extra term occurs on the left of $dA+\bar\lambda d\Psi=0$. At $w_s=0$ two strengths imply $dp=dA=0$ there. Off those leaves use $J=-p_\Psi K-(A_\Psi+h)B$ and divergence for transport, as in [X162 §1](../X162/geometry.md#1-the-regular-interval). No division by speed is needed in (1).

Three different cases matter.

* On $w_s\ne0$ only the **average** $\bar\lambda=-dA/d\Psi$ is immediately a profile in the force-free case. An irrational straight direction makes $\lambda$ constant on that torus. On a set where a nonconstant line invariant persists, the direction must therefore be rational throughout an interval, hence fixed by continuity. There is no reason to assume irrational tori dense.
* On a zero-speed leaf $K=A Y$, so $BF=0$ and $h=0$ there. On an open interval of such leaves, $A$ is constant by (1). The common $Y$ period $2\pi|A|$ holds in a neighborhood, including the differential of the return. [S6 Appendix B](../../rounds/R22/strategy/strategy.tex#L648), [Q5 §3](../../rounds/R22/strategy/REVIEW.md#L50) now gives $B=c_0\nabla\phi$ about one line there, and $K$ is the signed unit rotation by primitivity. The proof starts with arbitrary line-constant $\lambda$. The pressure test at S6 line 70 is dispensable here.
* On an interval of closed magnetic lines with **nonzero** speed, $BF$ varies away from zero somewhere on each leaf. The preceding binormal argument does not apply. The transported coefficients in §3 handle exactly this distinction.

For the older statements, [C3 Theorem B](../../knowledge/graph/c8f41894.md) assumes analytic data and strength constant along the closed lines. [C7](../../knowledge/graph/edee85c6.md) and [X140 verdict 4](../X140/REVIEW.md#L38) concern vacuum. None supplies the general transverse closed-line implication.

## 2. The core and the two singular ranks

I checked [X72 v5](../X72/REVIEW.md#L137), [S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732), [Q5 §2](../../rounds/R22/strategy/REVIEW.md#L30) against the following argument. Only smooth off-core labels are needed in the integrations.

Put $G=BF$, $Z_F=B\times\nabla F$. Then $A G+w_s Z_F s=0$. If $F$ varied on the core, averaging $G^2$ over the fixed core period in magnetic time gives a positive uniform lower bound on a small tube. With $v(s)$ enclosed volume and $\nu_s$ invariant, the integral of $G^2$ is at least $c v'$. Integration of the identity times $G$, followed by the divergence theorem for $GZ_F$, gives $c |A|v'\le C|w_s|v$. Hence $w_s\ne0$ there and $|Z_F v|\le C'v$. The exponential bound makes the zero extension of $v$ invariant at its zero set. The field $Z_F$ must be tangent to the axis, hence zero there by orthogonality. Force balance $(B\cdot\nabla)B=\nabla(F/2)$ would make the closed curve straight. Thus $F$ is constant there.

At a curved point $a$ we have $\nabla F=2F k N_f\ne0$ in the principal normal direction. Shrinking tori with $A=0$ would be invariant under $Z_F$, impossible because its flow moves $a$ off the core. Therefore $d\rho=d\Psi/A$ exists on the small punctured tube and $Z_F\rho=-G$. Transport to a fixed small time when a neighborhood of $a$ has moved off the core gives a smooth extension. Indeed the formula holds on segments missing the core, dense since the sweep of the core over bounded time has empty interior. Transport by $B$ extends it around the axis. Opposite rays meet each small torus, forcing $d\rho=0$ on the core.

Now $K/A=Y+\nabla\rho\times B/F$ extends, with positive geometric longitude speed. A local section at $a$ has finite return order $|M|$ since off-core orbits wind longitudinally $|M|$ times. This count uses the preferred marking, equivalently the inclusions of cofinal nested punctured solids and geometric tubes as in [X162 §1](../X162/geometry.md#1-the-regular-interval). The derivative preserves orientation and fixes the nonzero restricted covector $dF$, so is identity. Averaging the iterates in section coordinates gives an invertible invariant map near the center. Thus return is identity, $|M|=1$, and with positive sign the smooth one-turn time gives $2\pi A$. Consequently $K$ extends freely, $A_0>0$, $d\Psi=A\,d\rho$ extends with zero core value, and invariance of $dF$ gives $k>0$ throughout the axis.

One useful scalar check on [X162's potential](../X162/geometry.md#a-smooth-potential-for-the-fluctuating-covector) follows from (1). For the flow $\Phi_v$ of $K$ set
$$
 r_h=-\frac1{2\pi}\int_0^{2\pi}v\,h\circ\Phi_v\,dv .
$$
Then $Kr_h=-h$, $Br_h=0$, $\langle r_h\rangle_K=0$ and $\alpha-\bar\alpha=r_h d\Psi$ by differentiating and averaging. This is smooth through all degeneracies. Its construction uses the full action. It makes no general assertion about division of arbitrary smooth forms.

The transverse Hessian of $\Psi$ has constant signature by the free action. Two rays on any small enclosing torus exclude a saddle and, at rank zero, any leading cubic.

* **Rank zero.** With transverse order denoted by a subscript, $d\Psi=O_3$, $dp=B\lambda=0$, $dA=O_3$ and $Y-K/A=O_3$. Thus $Tf=O_3$ for $T=B/|B|$, $f=\log|B|$, and the linear magnetic return is identity. These are [X156's exact inputs](../X156/moments.md#L10). Use [the two moments](../X156/moments.md#L172) with **both** mean subtractions and [the corrected trace](../../rounds/R22/strategy/review/moments.md#third-jets) with factor $-24/A_0$ in S6 notation. [The periodic obstruction](../X156/rigidity.md#L13), [referee](../X156/REVIEW.md#L38), allows the current constant and both signs of quartic, including zero. It gives constant curvature and $\tau=\lambda/2$ on the axis, hence a circle. A flat or locally constant primitive is included.
* **Rank one.** Put $H=(\Psi-\Psi_0)/A_0$. Along a diameter with nonzero quadratic term this is a signed square in a smooth coordinate. Every small torus hits the ray where its derivative is nonzero. Hence $H$ is regular off the axis there and strictly monotone in the original leaf label. Opposite equal square values lie on the same torus, giving smooth $A(H)$ by evenness, and $p_H=0$. In a product with $K=\partial_\phi$, $Y$ projects to the Hamiltonian field for $\iota_K(F\Omega)$ with contraction $-d\Psi$. Its linearization is nilpotent. At any first nonzero degree of $r_h$, the $j$th mode for $j\ne0$ is killed by $ij/A_0$ plus a nilpotent on homogeneous polynomials, hence zero. The mean is zero too. This proves flatness of the defect, without inferring it vanishes off the axis. In [X157's disk](../X157/disk.md#L12) the profile relation becomes $a_H(0)=-2I$. When the binormal Hessian entry is nonzero a shear gives V. When zero the mixed Hessian entry is zero and one has L. [X157 §§1–3](../X157/REVIEW.md#L13) include $P=0$ in both orientations and both mixed-cubic cases. At vanishing mixed cubic use the [smooth slice estimate](../X157/constant.md#L176) with the actual transported scalar above. These yield a circle without finite type of the residual extremum.

Whenever the arclength curvature and torsion are constant, $\tau T+k L$ for Frenet binormal $L$ is fixed. Its product with total displacement forces $\tau=0$, and the center of curvature is then fixed.

## 3. The definite case and all rational plateaus

Here the signed primitive is regular off the core and labels the same nearby leaves. The following direct construction also applies to [the reverse implication](vacuum.md).

Normalize axial strength by constant field scaling. Take a product section with $K=\partial_\phi$. The form $\omega_d=\iota_K(F\Omega)$ is a smooth positive disk area form with a suitable orientation. It satisfies $\iota_Y\omega_d=-d\Psi$. Taylor integration and a smooth positive matrix square root give disk coordinates $z$ with $\Psi-\Psi_0=\epsilon t$, $t=|z|^2/2$, $\epsilon=\pm1$. In polar angle $\theta$ write $\omega_d=j(z)dt\wedge d\theta$. Set $J_d=\langle j\rangle_\theta$ and replace $\theta$ by $\theta+f$, $\partial_\theta f=j/J_d-1$. A zero-mean disk source $a$ has the smooth primitive $\int_0^{2\pi}v a(\mathrm{Rot}_v z)\,dv/(2\pi)$, so the change is smooth and invertible in Cartesian variables. Radial averages are smooth in $t$ by restriction to a diameter and evenness.

Now $Y=q(z)\partial_\phi+\nu(t)\partial_\theta$, $\nu=\epsilon/J_d$, $q(0)=1/A_0>0$. Shift $\phi$ by the primitive of $(\langle q\rangle_\theta-q)/\nu$ to make $q$ radial. Then
$$
 \iota_B\Omega=d\psi\wedge(d\theta-w\,d\phi),\qquad
 \frac{d\psi}{dt}=J_d q>0,\quad \psi(0)=0,\quad w=\nu/q\ne0.
$$
In particular $d\Psi=w\,d\psi$. The disk coordinates $\sqrt{2\psi}(\cos\theta,\sin\theta)$ are regular. The two pairings $b(K)=A$, $b(Y)=1$ make the tangential covariant coefficients radial with angular coefficient $I=(1/q-A)/w$, $I(0)=0$. These are joint Boozer angles with $\phi=\varphi_B$, $\theta=\vartheta_B-N\varphi_B$ up to translations by the marking. Thus $w=\iota-N$. This verifies [X162's direct disk](../X162/geometry.md#4-a-direct-definite-boozer-disk) independently of special integrability results requiring a pressure label.

Use $l=g\phi$ with $2\pi g$ the full length, $D=\partial_l$, $R=\partial_\theta$, $\omega=w/g$, $n=\omega(0)\ne0$. The nonzero core $dF$ allows a phase translation and dilation of length for the normalized strength $1+u_d+O_2$ in disk variables $(u_d,v_d)$. Write
$$
 \alpha=G_l\,dl+I\,d\theta+\beta\,d\psi,\qquad G_l=A/g,\qquad G_l(0)=1.
$$
Here $G_l$ names the longitudinal covariant coefficient. Smoothness of $I\,d\theta$ follows from $I=O(\psi)$. The remaining smooth disk form annihilates $R$, so each component is divisible by its corresponding Cartesian coordinate and the two quotients agree. This proves smoothness of $\beta$. Comparing $d\alpha=\lambda\iota_B\Omega$ gives
$$
 \lambda=I_\psi-R\beta,\qquad
 (D+\omega R)\beta=(G_l)_\psi+\omega I_\psi=0.
 \tag{2}
$$
The last equality uses the mean in both angles. It contains no shear derivative of $\omega$. The $\theta$ mean of $\beta$ is therefore independent of $l$. Shift $\theta$ by a multiple of $2\psi$ to kill the strength coefficient $c_{03}$ via the linear strength term, then shift $l$ by a radial function to eliminate the mean using $G_l\ne0$. Both shifts preserve (2). The particular solution in [X162's convention](../X162/disk.md#1-the-equations-in-one-gauge) vanishes identically in this case.

If a finite jet of the centered $\beta$ is present, a fixed Fourier coefficient in $(\theta,\phi)$ has a nonzero leading term and persists at **every sufficiently small positive radius**. By (2), $(mw+h_*)\beta_{m,h_*}=0$ with $m\ne0$. Hence an initial plateau $w=p_*/q\ne0$ in lowest terms is necessary, including when there are other plateaus accumulating elsewhere. Conversely, all possible degree-$j$ pairs have $1\le m\le j$, $j-m$ even, $q\mid m$ and $D(a+ib)=imn(a+ib)$ in the cosine and sine convention. A present real pair has positive squared norm at every arclength. A flat part is invisible to these tests.

The embedding gives the arclength Riccati equation
$$
 2\tau+k^2D\sigma+n(k^{-2}+k^2(1+\sigma^2))=2I_2,
 \qquad I=I_2(2\psi)+O(\psi^2),
$$
and the P6 rows $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4,C_{52},C_{53},C_{54},Q_5$. I checked the dictionary in [X28](../X28/higher_order_reduction.md), [X152 §1](../X152/axis.md#L46), [Q5 §§4a–b](../../rounds/R22/strategy/REVIEW.md#L64) and [X162 §3](../X162/disk.md#3-checking-the-level-six-dictionary). The density is $(G_l+\omega I)/F$ and the straight direction is $D+\omega R$. The new degree $j$ term of $\beta$ pairs with the Euler field as $2\psi\beta_j$ so enters at level $j+2$. No coefficient at a later degree is implicitly set to zero. Each pressure jet is a common real constant equal to zero. No proof here divides by one.

| First active degree | Applicable verdict and scope |
|---|---|
| At least four, flat or absent | [X151 §§1,6](../X151/REVIEW.md#L13) with [X153](../X153/theorem.md) and [quartic allowance](../X151/quartic.md). The through-three particular test allows arbitrary quartic transport. Without an initial plateau retain the transform derivatives. This gives constant $k,\tau,\sigma$. |
| Three | $q=1,3$. [X152 V and smooth corollary](../X152/REVIEW.md#L19) exclude either or both cubic modes. The characteristic combination of the two cosine components cannot be constant by their distinct nonzero frequencies. |
| Two | $q=1,2$. [X159](../X159/theorem.md), [review](../X159/REVIEW.md#L9) excludes the second pair including simultaneous later modes. |
| One | $q=1$. Use [X152 R–S](../X152/REVIEW.md#L58), [X160](../X160/REVIEW.md#L7) and [X161](../X161/REVIEW.md#L26) as detailed below. |

At any real axial Taylor germ in the last case take fractions after Taylor expansion. The positive pair norm survives everywhere. With $u=e^{il/g}$, $\xi=u^{|w|}$, $i_*=i\operatorname{sgn}(w)$ one has $D\xi=i_*n\xi$. For example $a+ib$ is a constant times $\xi^{m\operatorname{sgn}(w)}$, and $a-ib$ has the conjugate constant and inverse power. All higher pairs are on this same clock. X152 gives algebraic independence of $k,u$, hence of $k,\xi$. X160 gives transcendence degree two for $\mathbb C\langle k,\sigma,\tau,u\rangle_D$. Thus $x=-n\sigma$, $p_d=D\log k+x$, $Y_d=\tau-I_2+n/k^2$ are algebraic over $\mathbb C(k,\xi)$. Adjoining them gives a finite differential field since $Dk=(p_d-x)k$ and separability computes all further derivatives in that field. Riccati gives $Dx=x^2+n^2(1-k^{-4})+2nY_d/k^2$. This is exactly [X161's four-row input](../X161/theorem.md#L9), with $Q_2,C_{32},Q_3,C_{43}$ from the longitudinal reconstruction. Its contradiction permits arbitrary real profiles including zero pressure slope. At zero slope the final exceptional comparison can even stop at the forced $\mathrm{pp}=-4/3$ in [X161's diagonal calculation](../X161/diagonal.md#L98). No spatial analyticity of the data is being assumed.

**If X161 is withheld**, the cited P6 chain through X160 still proves the conclusion except for a definite primitive with an initial **nonzero integer** plateau and a nonzero linear transported pair. Its formal data would have transcendence degree two. In (2) the linear term of $\lambda$ would be $-R\beta_1$ and its differential would be nonzero at every axis point. Thus even without X161 one point of $d\lambda=0$ on the axis suffices. In particular vacuum and constant-multiplier fields need neither X161 nor the synthesis in X162. With X161 accepted there is no remaining proviso.

## 4. Equality with the actual rotation

The preceding steps give a circle in every case. Let $R_0$ be the signed unit rotation selected by $K$ on it. By commutation and (1),
$$
 (\mathcal L_{K-R_0}g_{\rm Eucl})(B,\cdot)=-h\,d\Psi ,
$$
exactly [X154 (80)](../X154/circle.md#L31), even at zero speed. [X154 items 1–2](../X154/REVIEW.md#L515) give equality with $R_0$ on an **open** tube. I checked the [continuation](../X154/continuation.md#L28), [flat case](../X154/flat.md#L25) and [zero Hessian](../X154/zero_hessian.md). Total pressure has nonzero differential there from $F/2$ and the slope term $J_1$ for the averaged parallel multiplier is zero in the force-free case. No inference of equality from smooth jets alone is needed. If a zero-speed interval already occurs in the small $A\ne0$ tube, §1 supplies a rotation on a shell and the next argument works inward too. Its core values identify it with $R_0$.

Take an interior endpoint of a maximal regular interval of equality. Agreement is flat on its torus. For $A\ne0$ strength variation gives a whole $K$ circle with $d_S F\ne0$. The tangential gradient kills $K$ by pairing, so cannot be parallel to $B$. Hence $(B\times\nabla F)\cdot\nabla s\ne0$ there, giving the transverse binormal and nonzero curvature required by [S6](../../rounds/R22/strategy/strategy.tex#L553), [Q5 §§5c–d](../../rounds/R22/strategy/REVIEW.md#L122). The local conclusion $K-R_0=fK$ extends over whole nearby $K$ circles in the patch. Divergence gives $Kf=0$ and the two least periods give $f=0$ by continuity of sign. At nonzero speed every straight magnetic direction crosses those circles. Along the magnetic flow $K$ is a pushed-forward vector. The magnetic-time analyticity result of §5d uses acceleration equal to a gradient, valid here with $F/2$. It extends equality along the whole trajectory. On open zero-speed intervals the azimuthal result of §1 identifies the two affine rotations by agreement on the patch, and the other zero-speed leaves follow by continuity.

For $A=0$ we have $w_s\ne0$ and smooth local $\Psi$ as a coordinate. [X155 §5](../X155/continuation.md#L169), [review §§1–6](../X155/REVIEW.md#L11) include constant pressure and arbitrary orders and nearby zeros of $A$. This excludes an endpoint also in that case. Thus the same $K=R_0$ acts throughout. Compactness and tangency preserve **the given tori**, and commutation preserves the field. Continuity includes the core and any included regular boundary. A nearby rotational orbit has linking number zero with the core circle, giving the stated preferred helicity.

Only now infer the current profile. Rotation preserves curl, hence $K\lambda=0$, and $B\lambda=0$ already. The directions span nonzero-speed leaves, $\lambda=0$ on open zero-speed intervals, and continuity covers the remaining leaves. These are profiles of the given foliation. No parametrization by a constant pressure is possible.
