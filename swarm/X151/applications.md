# Interface with angular quasisymmetry in a filled tube

**Corollaries (CLAIM, conditional on the X151 results).** These
are implications for [Question 1](../../OPEN_QUESTIONS.md#L25).
The geometric input and continuation statements are from
[S6](../../rounds/R22/strategy/strategy.tex#L790), as reviewed by
[Q5](../../rounds/R22/strategy/REVIEW.md). Here we apply the
[finite theorem](closed.md), the [period restriction](periodic.md)
and [Proposition R](quartic.md). They do not assert that passing the
finite test produces an equilibrium.

## Sufficient hypotheses at the core

Take the smooth Euclidean hypotheses of Question 1, in particular
nonconstant pressure somewhere, strength varying on **each**
regular torus and one fixed primitive helicity. Suppose there is a
smooth flux label of this same filling with definite transverse
Hessian at the core, and the leading helical phase speed $w_0$
is nonzero. A definite pressure Hessian suffices for both by
[Q5, 4a](../../rounds/R22/strategy/REVIEW.md#L65). A definite
primitive Hessian of the action also suffices. The derivative of
pressure in toroidal flux units can be zero when using the latter.

Use $M=1$, the helical angle $\theta=\vartheta_B-N\varphi_B$,
$\phi=\varphi_B$, $w=\iota-N$, $g=\mathcal L/(2\pi)$ and arclength
$s=g\phi$ on the axis. Then $n=w_0/g$. Q5, 2a and 4a supply a
smooth regular disk, $k>0$ everywhere, a nonzero first strength
harmonic and the normalizations of the brief. Remove the flux mean
of $\beta$. Write $\beta^{\rm osc}$ for its difference from the X28
particular branch, with the same profiles. Require only
$$
   [\beta^{\rm osc}]_1=[\beta^{\rm osc}]_2=[\beta^{\rm osc}]_3=0.
   \tag{A}
$$
Every one of the following suffices for (A).

* The full-profile equations hold on a neighborhood of the core.
* The transform is **not constant rational on any initial interval**
  of flux radii. This includes shear arbitrarily close to the core
  and rational plateaux accumulating there without an initial one.
* $w_0$ is irrational or has reduced denominator at least **four**.

Indeed a coefficient of the homogeneous solution of frequency
$(j,h)$ in $(\theta,\phi)$ is supported on $jw+h=0$.
Any first nonzero Taylor degree gives such a coefficient nonflat
at zero, hence nonzero at every sufficiently small positive radius.
Here $0<|j|$ is at most that degree. See
[Q5, 4b](../../rounds/R22/strategy/REVIEW.md#L77).
These criteria concern the Fourier coefficient with its two indices
fixed, so no uniform claim about arbitrarily high frequencies is needed.

## Conclusion for the Taylor series

The axis is a circle, $k,\sigma$ are constant and $\tau=0$.
In case (A) use [Proposition R](quartic.md), which needs no
condition on the quartic modes. When $w_0$ has denominator at
least four or is irrational, the first six equations alone suffice,
by [the intrinsic period test](periodic.md) since
$n\mathcal L/(2\pi)=w_0$. In particular a genuine quartic resonance
at denominator four cannot restore a moving solution.

Let $K_{\rm act}=\partial_\phi$ be the primitive generator at fixed
$\theta,\psi$ and let $\mathcal R$ be the Euclidean rotation about
the normal to the circle's plane through its center, of period
$2\pi$ and oriented as $K_{\rm act}$ on the core. Then
$K_{\rm act}-\mathcal R$ is flat there. This is the conclusion
of [Q5, 4b](../../rounds/R22/strategy/REVIEW.md#L93). In this
special case it follows immediately from the last part of
[Proposition R](quartic.md). All higher nonconstant modes in the
Taylor series of $\beta$ vanish successively, and H3–H6 give
constant coefficients for the position series in the Frenet
frame. The frame and core position rotate together on translating
$\phi$ at fixed $\theta$. Termwise differentiation therefore gives
$X_\phi=\mathcal R(X)$ to every order in the disk. A smooth
diffeomorphism preserves flatness. Since $[K_{\rm act},\mathbf B]=0$,
all jets of $[\mathcal R,\mathbf B]$ vanish as well.

## Actual symmetry under additional hypotheses

* For **analytic physical $\mathbf B$**, Question 1 has a positive
  answer under the preceding assumptions, including (A). No
  analyticity of angle coordinates is required. Analyticity gives
  $[\mathcal R,\mathbf B]=0$ on the connected solid. Force balance
  gives $\mathcal L_{\mathcal R}dp=0$, so $\mathcal R p$ is
  constant, hence zero by its core value. The pressure is analytic
  since its differential is. Its nonzero gradient set is dense by
  nonconstancy. Thus $\mathcal R$ is tangent to the given leaves by
  continuity, and compactness integrates the symmetry on each
  torus. See [Q5, 1b](../../rounds/R22/strategy/REVIEW.md#L28).
* On a **smooth full-profile neighborhood** of this core, the
  symmetry is an actual rotation there. To check the hypothesis
  of [Q5, 5b](../../rounds/R22/strategy/REVIEW.md#L120), let $y,z$
  be displacements along the principal normal and binormal and
  $a=\eta/k$. The linear disk map gives
  $\psi_{[2]}=((y/a)^2+(az-\sigma y/a)^2)/2$. Its mixed Hessian
  is $-\sigma$ and the mixed primitive Hessian is $-w_0\sigma$,
  constant. This is the [X85 dictionary](../X85/constant_curvature.md)
  and [X82 criterion](../../knowledge/graph/256043c4.md). The
  same rotation then continues along the connected regular
  interval where $\mathbf B^\flat(K_{\rm act})\ne0$ by
  [Q5, 5c](../../rounds/R22/strategy/REVIEW.md#L122). This covers
  the given regular filling if that nonvanishing holds throughout.

For **smooth angular data** with a possible flat defect, the
formal conclusion above is the hypothesis studied in
[X154](../X154/BRIEF.md). No result of that lane is assumed.
Continuation across a regular zero of the pairing is separate
[X155 work](../X155/BRIEF.md). Slow phase, absence of a definite
label and an initial rational interval with a nonzero homogeneous
term at degree at most three are also outside these implications.

