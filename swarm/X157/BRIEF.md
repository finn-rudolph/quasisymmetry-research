# X157 · Does a rank-one action primitive force a circular axis?

Astra Persistent in the repository, five hours, cores 12–15, 2 GB locally
(`SW_MEM_GB=2`), cluster available. Follow [LANE](../../rules/LANE.md)
and [COMMON](../../rules/COMMON.md).

## Question 1 with pressure

Use the smooth Euclidean filling of [Question 1](../../OPEN_QUESTIONS.md#L5).
A nonvanishing solenoidal field $B$ satisfies
$(\operatorname{curl}B)\times B=\nabla p$ on a solid torus with a
closed magnetic axis $\Gamma$. Compact nested regular tori of a smooth
first integral fill the punctured tube. Pressure is a function of this
label and is globally nonconstant, allowing plateaus. On **every**
regular torus require $|B|=b_s(M\vartheta_B-N\varphi_B)$ with
nonconstant $b_s$ in a consistent marking and one fixed primitive
helicity, including on closed field lines.

Write $K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}$,
$A=B\cdot K$ and $\nabla\Psi=B\times K$.
Assume the transverse Hessian of **$\Psi$** has rank one on $\Gamma$.
Must $\Gamma$ be a Euclidean circle? Cover both signs, both kernel
orientations and an arbitrary smooth residual minimum, including one
flat to all orders. Assume neither analyticity, a definite original
label, a current profile nor irrational magnetic lines.

## Starting facts

[S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732) and
[Q5 §2](../../rounds/R22/strategy/REVIEW.md#L30) give a smooth free
action with $A_0\ne0$, constant axial strength and positive curvature
$k$. In rank one the projected magnetic linearization is nonzero
nilpotent and $\mathcal L_K B^\flat$ vanishes to every order on
$\Gamma$. The ray argument in [S6's disk reduction](../../rounds/R22/strategy/strategy.tex#L926)
and [Q5 §4d](../../rounds/R22/strategy/REVIEW.md#L97) gives regular
$\Psi$ on the small punctured tube and smooth $A,p$ as functions of
$\Psi$. On the orbit disk one can write
$\pm(\Psi-\Psi_0)=v^2+g(w)$ with $g$ a strict one-variable minimum
at zero. A coordinate change also changes the area density.
[Q5 §13h](../../rounds/R22/strategy/REVIEW.md#L277) proposes actual
defect vanishing via monotone longitude advance for finite order
$2m>2$ of $g$. Check if used. Flatness of $g$ evades that scaling.

In the strength and area coordinates of S6, normalize $|B|_0=1$,
$x=|B|-1$, $H=\Psi/A_0$, and take $H_2=(h x^2+b y^2)/2$ after
a shear. The kernel equals the Frenet binormal $L$ exactly when
$b=0$ and $h\ne0$. Otherwise $h=0$ and $b\ne0$, with kernel
transverse to the strength levels. Both occur in [S6's two rotational
controls](../../rounds/R22/strategy/strategy.tex#L972). In the disk
recurrence the terminal coefficient requires a period condition in
the first case and admits algebraic solution in the second.

Choose your own method. [S6 §7.6](../../rounds/R22/strategy/strategy.tex#L425)
suggests the disk equations. The [brief pilot](brief/pilot.md) finds
a first period constraint and tests angular variations of the two
controls. Its deductions are internally checked claims. The
[nonzero-frequency theorem](../X151/REVIEW.md#L9) requires $\nu\ne0$.

## What an answer changes

[X154](../X154/REVIEW.md#L3) gives actual local rotation from a circle
and [X155](../X155/REVIEW.md#relation-to-the-graph) propagates that
rotation through the solid, preserving the field and the given tori.
A positive answer eliminates rank one from Question 1. A counterexample
would then need the remaining definite or zero-Hessian cases.

An actual negative answer needs a smooth equilibrium with the specified
nesting and angular property. If the full implication resists, seek a
proved restriction on moving axes or a concrete survivor of a stated
finite system and identify the outstanding extension conditions. For
a proposed closed axis check position and frame return over the same
circuit and embeddedness. A solution of finitely many necessary rows
alone leaves existence open.

Started 2026-12-13 04:13 workstation time. Finish by 2026-12-13 09:13.
