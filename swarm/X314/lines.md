# Local symmetry of unparameterized magnetic lines

**Theorem E. CLAIM, complete proof for review.** In [the brief](BRIEF.md), allowing a symmetric field, suppose there is a nonzero **local** vector field $K$ on a nonempty open subset with
$$
                       [K,B]\wedge B=0 .                         \tag{1}
$$
This means that its local flow sends magnetic lines to magnetic lines, allowing a different time parametrization. Assume one of the following.

1. $K$ is conformal Killing in Euclidean space, with arbitrary pressure and current.
2. $K(x)=Mx+a$ is affine and at least one of the following holds. Pressure is constant (including every vacuum and force-free field), some magnetic trajectory is nonclosed, or $K$ is tangent to one selected angular QS torus.

Then a **single** nonconstant angular QS torus suffices for an ambient physical rotation commuting with $B$ throughout the connected analytic domain. This holds for arbitrary shear, transform, resonance, helicity and shape. No global group action, invariance of the solid under $K$, or preservation of the torus or filling by $K$ is assumed.

In the linewise constant-strength case $B=c\nabla\phi$ in a rigid frame and the rotation preserves every supplied torus. Otherwise $K$ itself is a rotation, commuting with $B$ and preserving **every selected angular QS torus**. It preserves the entire supplied filling for nonconstant pressure. For constant pressure and strength varying along some lines, no assertion about the other freely labeled tori is needed.

This is a structural exclusion in versions (C) and (I). The extra assumption concerns only the geometry of the line foliation on an open set. In particular it need not hold near the selected tori. We have no implication from the angular hypotheses alone to (1).

## 1. Preliminary consequences of the filling

Write $F=|B|^2$, $\alpha=B^\flat$, and $g$ for the Euclidean metric. We use $i_B d\alpha=dp$ and $Bp=0$.

**Parallel-plane observation.** If the span of the values of $B$ on an open set is proper, the selected torus gives $B=c\nabla\phi$ by [X169 turning](../X169/turning.md). Indeed the constant plane normal relation continues through the whole solid.

**Strength constant on lines.** If $BF=0$ throughout the solid, we also have $B=c\nabla\phi$. For detail, $dp=0$ on the axis. At any point there choose two independent transverse rays. Every sufficiently small supplied torus meets both, and also the opposite rays, at distances tending to zero. A nonzero transverse derivative of $p$ would give values on opposite sides of its axial value on the same small torus. The same argument for $F$ shows that a sequence of shrinking tori of individually constant strength would make $dF=0$ on the axis. This is impossible by $\nabla_B B=\nabla(p+F/2)$ at a curved point of the axis. This is the two-ray argument in [X186 §1](../X186/proof.md).

Thus every sufficiently small torus has nonconstant strength. Since $BF=0$, it has rational direction and strength is a function of one primitive angular phase in the joint straight angles. Apply the accepted angular filling theorem [9bf982ee](../../knowledge/graph/9bf982ee.md) to that smaller filling. It gives rotation and preserves the small tori. The field is purely azimuthal there. In fact its azimuthally invariant meridional component, if nonzero somewhere on one torus of revolution, never vanishes there by the divergence equation on the foliation. In meridional level and angle coordinates the volume density times the angle component is independent of the angle. A nonzero such component traverses the meridian, forcing $F$ constant on it. Hence $B=v(r,z)e_\phi$ on that open solid off the rotation line. Force balance gives $\nabla(p+F/2)=-F e_r/r$, so $v$ depends only on $r$. The pressure is constant on each of the small tori with nonconstant radius, hence constant on an open set. This gives $v=c/r$, $c\ne0$. Continue $r^2 B=c R$ analytically with $R$ the rotation field, excluding the line itself by unboundedness near it. Every supplied torus is preserved by $R$ by tangency.

## 2. A non-similarity conformal symmetry forces a constant plane normal

Here we prove a local statement about (1) without using any QS assumption. The details are in [conformal.md](conformal.md). A conformal field has the form
$$
          K=a+M_0 x+k x+2(b\cdot x)x-|x|^2 b,\qquad M_0^T=-M_0 .
$$
If $b\ne0$ then $b\cdot B=0$ on its open set. The parallel-plane observation proves the result in that case, since the continued field is azimuthal. If $b=0$, $K$ is an infinitesimal similarity. The local polynomial field extends globally, and (1) continues analytically from its open set.

## 3. Reduction of affine line motions

For the nonclosed trajectory or tangency hypotheses see [tangent.md](tangent.md). Those arguments give a physical Killing field in the full-span case on the selected torus, and in the proper-span case either a contradiction or the same Killing conclusion.

For constant pressure see [affine.md](affine.md). The argument is local up to the use of bounded complete trajectories and an invariant subsolid. Unless the values of $B$ have proper span, the metric changes under the affine motion force $M+M^T$ to be scalar, so again we have only an infinitesimal similarity. In this alternative too (1) holds globally by analyticity.

## 4. Infinitesimal similarities

Assume from here on that $BF$ is not identically zero. Suppose
$$
            \mathcal L_K g=2k g,\qquad [K,B]=u B
$$
with $k$ a real constant and $u$ initially an analytic scalar on the solid. Taking divergence gives $Bu=0$ since $\operatorname{div}K=3k$. Taking the Lie derivative of force balance gives
$$
            d(Kp)=2(u+k)dp-F\,du .
$$
In fact $\mathcal L_K\alpha=(u+2k)\alpha$. Apply $\mathcal L_B$ to the displayed equation. Its left side vanishes since $B(Kp)=0$, so $(BF)\,du=0$. Thus $u$ is constant throughout the solid.

Suppose $p$ nonconstant. Then $Kp=2(u+k)p+c_0$, vanishing on the axis by §1. The local $K$ flow through an axial point stays on the axial pressure level. It cannot reach any regular torus: an arc doing so would make $p$ constant on all intervening tori by continuity of the label extended to the axis, impossible by analyticity. Thus $K$ preserves the compact axis. Its flow is complete there and multiplies distances by $e^{kt}$, so $k=0$. A nonzero Euclidean Killing field with a bounded orbit is a rotation (including about an offset line), by decomposing its translation along and perpendicular to the rotation vector. Periodicity on the axis and $KF=2(u+k)F$ imply $u=0$. Hence $Kp=0$, giving tangency on the regular pressure tori and by density and continuity on every supplied torus.

Suppose $p$ constant. Integrate $\mathcal L_K\alpha$ on the closed axis. The identity
$$
               (\mathcal L_K\alpha)(B)=B(\alpha(K))
$$
holds by $i_Bd\alpha=0$. Since $\oint\alpha>0$, this gives $u=-2k$, hence $KF=-2k F$.

If $k\ne0$, $K$ has a unique center and has a strictly radial dilation component about it. At a zero of $K$ the equality $KF=-2kF$ is impossible, so the center is outside the domain. Every embedded compact torus avoiding that center has at least one point of tangency with $K$. Indeed each orbit off the center meets the unit sphere about it exactly once, with smooth hitting time given by the logarithm of the radius. The projection along orbits onto that sphere has kernel $\mathbb R K$. A transverse torus would project by a local diffeomorphism and hence cover the sphere, impossible. At a point of tangency on a QS torus, tangency propagates along the whole magnetic trajectory by (1). In the transverse case a maximum of strength on the torus is reached on that trajectory, since the phase advances at a nonzero constant times the positive $F$. This contradicts $KF=-2k F$. In resonance, $BF=0$ on the selected torus. The field $K$ cannot be tangent everywhere by the same maximum argument. Therefore the local $K$ flow sweeps out an open set of lines with $BF=0$ by the constant scaling laws for $B,F$. Analyticity gives the excluded linewise constant case. Thus $k=0$ and $[K,B]=0$.

## 5. The Euclidean symmetry preserves each selected torus

In the remaining case $p$ is constant and $BF$ is not identically zero. Fix any selected torus $S$. If the commuting Killing field $K$ is transverse somewhere, the local images of $S$ sweep out an open set. Resonance would give $BF=0$ there. In the transverse case, let $Y=B/F$ and $F_j=Y^jF$. All the $F_j$ on $S$ are functions of one phase. Also $K F_j=0$ since $K$ is Killing and commutes with $B$. Therefore
$$
                         dF_i\wedge dF_j=0
$$
on the swept open set and by analyticity throughout the solid. This is exactly the impossible rank-one case of [M180 §§4.1–4.2](../M180/proof.md). Only one transverse angular torus is used there once the rank bound is given. To spell out the application, the common waveform produces an analytic global action-time phase $\theta$ with $Y\theta=1,\ F=\varphi(\theta)$ by matching at a point with nonzero first derivative and using all the derivatives. The one-form $\alpha-d\theta$ is invariant under $Y$, annihilates $B$, and is nowhere zero. Otherwise the entire line there would be straight by force balance. Its restriction to a connected component of a phase section inside the compact solid bounded by $S$ gives a nowhere-zero covector on a disk, since the solid is a mapping torus of the phase return. Along the disk boundary it pairs constantly with the angular QS generator, tangent to that boundary, by the covariant Boozer equation. Its dual vector thus has winding one up to sign on the boundary, impossible.

Hence $K$ is tangent to every selected torus. It has a bounded orbit there and is a rotation. Since its actual flow preserves each selected compact torus, this is a full circle of Euclidean motions on each. The global commutator identity has its usual local meaning where a freely chosen exterior domain need not itself be invariant. This completes Theorem E.
