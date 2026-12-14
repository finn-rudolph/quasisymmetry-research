# 29. Rigidity of the real pressure equations at level six

**Exact source.** [Companion 29](../../rounds/R24/formalization/companions.md#the-definite-disk),
[X162, proof steps 3–4](../../swarm/X162/proof.md#L28),
[disk §4](../../swarm/X162/disk.md#4-which-result-applies),
[review, links 5–11](../../swarm/X162/REVIEW.md#verdicts),
[X165, first review](../../swarm/X165/REVIEW_1.md#verdicts) and
[X164, audit §3](../../swarm/X164/audit.md#3-the-definite-case-and-all-rational-plateaus).
The cases are [b2332274](../../knowledge/graph/b2332274.md),
[dca0c785](../../knowledge/graph/dca0c785.md),
[e775be49](../../knowledge/graph/e775be49.md) and
[497c0ed0](../../knowledge/graph/497c0ed0.md), with the common
independent case of [f7336e11](../../knowledge/graph/f7336e11.md).

> With 19's full real row system and 18's dichotomy, split by first transported degree. If one or two, at a real Taylor center either 25 or 28 contradicts activity. If three, use 26. Otherwise apply 23, also to a flat remainder or varying transform. Obtain constant curvature, torsion and tilt.

## Theorem

Let $J\subseteq\mathbb R$ be a nonempty connected open interval of
arclengths $l$, possibly the entire line. Write $D=d/dl$. Take smooth
real curvature $k>0$, torsion $\tau$ and tilt $\sigma$ on $J$ in the
[conventions of 19](PressureRows.md#theorem). Use one set of real
[profile coefficients](PressureRows.md#the-data-and-source-polynomials)
throughout $J$. Thus $g>0$, $n\ne0$, $q=u^2+v^2=2\psi$, and the jets are
$$
\begin{aligned}
 b_*&=1+u+\sum_{2\le i+j\le5} B_{ij}u^iv^j,\qquad B_{03}=0,\\
 I_*&=I_2 q+I_4 q^2+I_6 q^3,\qquad \omega_*=n+j_2 q+j_4 q^2,\\
 (p_{{\rm phys},\psi})_*&=\mathrm{pp}+\mathrm{pp2}\,q+\mathrm{pp4}\,q^2 .
\end{aligned}
$$
All three pressure coefficients may vanish.

For each $(j,m)$ in
$$
 (1,1),\ (2,2),\ (3,1),\ (3,3),\ (4,2),\ (4,4)
$$
take smooth real cosine and sine coefficients $(a_{jm},b_{jm})$
on $J$ satisfying $Da_{jm}=-mn b_{jm}$, $Db_{jm}=mn a_{jm}$.
In degree $j$ add the sum of
$r^j(a_{jm}\cos(m\theta)+b_{jm}\sin(m\theta))$ over the listed indices
to the centered particular radial coefficient of 19, where
$(u,v)=r(\cos\theta,\sin\theta)$.

Impose the finite consequences of [radial transport](RadialTransport.md).
Either all six pairs vanish identically on $J$, with $j_2,j_4$ free,
or $j_2=j_4=0$ and $gn=p_*/h$ for a nonzero integer $p_*$ and a positive
integer $h$ in lowest terms, with each pair for which $h\nmid m$
identically zero. The first alternative includes a flat remainder.

Suppose the following identities hold throughout $J$,
$$
\begin{aligned}
 2\tau+k^2 D\sigma+n\big(k^{-2}+k^2(1+\sigma^2)\big)&=2I_2,\\
 Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5&=0 .
\end{aligned}
$$
Use [19's mean equations and full reconstruction](PressureRows.md#reconstruction-and-equations)
at every step, carrying all earlier displacements and their derivatives
into the later rows.

Then there are real constants $k_*,\tau_*,\sigma_*$ such that
$(k,\tau,\sigma)=(k_*,\tau_*,\sigma_*)$ on all of $J$.
The assertion requires neither an embedding nor spatial closure.

## Witnesses

* On $\mathbb R$ there are data satisfying all the hypotheses with
  $g=n=k=\tau=\mathrm{pp}=1$, $I_2=2$, $\sigma=0$ and $j_2j_4\ne0$.
  Take the particular [X87 helix](../../swarm/X87/helix.txt) of
  [23](QuarticRigidity.md#witnesses) in the gauge $B_{03}=0$.
* With just P5 (Riccati and the first six rows), there are data on
  $\mathbb R$ with nonconstant $k$, $n>0$, $gn=1/2$,
  $\mathrm{pp}=0$, $\mathrm{pp2}\ne0$, a quadratic pair of positive
  squared amplitude everywhere and both quartic pairs of squared
  amplitude one. All other hypotheses remain in force. Use the
  [matched conic of X164](../../swarm/X164/controls.md#the-two-tests-on-one-conic)
  as in [25](ClockCurveExclusion.md#witness). The quartics first
  enter the last four rows of P6.
