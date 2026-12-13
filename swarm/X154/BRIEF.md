# X154 · Can angular QS depart smoothly from rotation at the core?

Astra Persistent in the repository, five hours, cores 8–11, 2 GB locally
(`SW_MEM_GB=2`), cluster available. Follow [LANE](../../rules/LANE.md)
and [COMMON](../../rules/COMMON.md).

## Local question

Take [Question 1 with pressure](../../OPEN_QUESTIONS.md#L5).
A smooth nonvanishing Euclidean field $B$ satisfies
$\operatorname{div}B=0$, $(\operatorname{curl}B)\times B=\nabla p$
on a filled solid torus with one closed magnetic axis $\Gamma$.
The given nested regular tori are levels of a smooth first integral $s$,
$p=P(s)$, $P'\not\equiv0$ globally. Allow constant pressure near
the core. Require $|B|=b_s(M\vartheta_B-N\varphi_B)$, nonconstant on
**every** regular torus, with one fixed primitive pair.

Write $K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}$.
By [S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732)
it extends smoothly as a free circle action, $|M|=1$,
$A=B^\flat(K)\ne0$ near $\Gamma$, $[K,B]=0$, and
$B\times K=\nabla\Psi$ for a smooth primitive. Suppose $K-R$ vanishes
to infinite order along $\Gamma$ for one Euclidean rotation generator
$R$ of least period $2\pi$ about the line through the center of the
circular core perpendicular to its plane.

**Must $K=R$ on a whole neighborhood of $\Gamma$?** This would give
actual invariance of both the field and the given tori, including
pressure plateaus. Seek the general implication. The first target is
a definite transverse Hessian of $\Psi$, equivalently the regular
Boozer disk with nonzero leading phase speed. Keep arbitrary ellipse
and tilt. A result also covering slow phase would reach further.
Leave continuation through a regular $A=0$ torus to separate work.

## Why the hypothesis occurs

In the [definite disk](../../rounds/R22/strategy/strategy.tex#L793)
take $M=1$, $\theta=\vartheta_B-N\varphi_B$, $\phi=\varphi_B$,
$\psi=r^2/2$ normalized toroidal flux, $w=\iota-N$, $d\Psi=w\,d\psi$.
For $w(0)\ne0$, constant curvature and tilt around the closed core
force the stated infinite-order agreement, even with closed lines.
[Q5 §6c](../../rounds/R22/strategy/REVIEW.md#L141) shows that
$\kappa',\sigma'=O(l^6)$ at one point in centered arclength suffices.
X151–153 study the earlier axis constraints.

With $\alpha=B^\flat$ the [angular equations](../../rounds/R22/strategy/strategy.tex#L55)
give $\operatorname{div}K=0$ and
$$
 (\mathcal L_K g)(B,\cdot)=\mathcal L_K\alpha=-h_s\,ds,\qquad
 B h_s=0,\qquad \langle h_s\rangle_K=0
$$
on regular leaves, with $g$ the Euclidean metric. In flux units
$h_\psi=-\partial_\phi\beta$. Transport allows a one-form flat at
the core and supported on rational plateaus reaching or accumulating
there. Keep this possibility. Imposing a current profile removes it.

## What a result changes

[S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L486),
[checked by Q5](../../rounds/R22/strategy/REVIEW.md#L111), already
handles the definite core when the one-form vanishes on a neighborhood.
Even with the defect, equality on an open shell propagates through its
connected interval of regular tori with $A\ne0$. Thus one such shell
near the core suffices. A positive local result would leave cores
without formal rotation, any excluded degeneracies and possible
departures at $A=0$.

[S6 §7.6](../../rounds/R22/strategy/strategy.tex#L416) suggests strong
unique continuation for the normalized displacement $U$ of Appendix A.
The [pilot](brief/pilot.md) suggests a way to retain defect transport
when the binormal is tangent to a radial weight. Choose your own route.

A negative answer should check actual embedding, nesting, force,
angular strength and field symmetry. A local example with constant
pressure throughout would still need an extension with nonconstant
pressure for R22. A mode of a larger PDE can identify a missing
geometric condition. If continuation remains open, aim to eliminate
a genuine class of smooth departures with possible current defect.

Started 2026-12-13 01:36 workstation time. Finish by 2026-12-13 06:36.
