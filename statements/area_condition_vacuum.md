# Quasisymmetric vacuum fields on flat tubes: the area condition

*Motivation (one sentence, not part of the statement):* question A asks whether flatness forces the symmetry field
of a quasisymmetric vacuum field around an elliptic axis to preserve the area of every flux torus, one scalar
condition that for flat metrics is equivalent to the symmetry field being a Killing field.

Everything is real-analytic. $(M,g)$ is an oriented Riemannian 3-manifold ($g$ positive definite) with volume form
$\mu$, gradient $\operatorname{grad}$, divergence $\operatorname{div}$, Lie derivative $\mathcal L$, and
$v^\flat=g(v,\cdot)$, $|v|^2=g(v,v)$.

**Flat QS vacuum tubes.** A *flat QS vacuum tube* is $(M,g,B,u,\Gamma)$ with:

1. *Vacuum field.* $B$ is a vector field on $M$ with $dB^\flat=0$ and $\operatorname{div}B=0$ (locally
   $B=\operatorname{grad}\chi$ with $\chi$ harmonic).
2. *Normalised symmetry field.* $u$ is a vector field on $M$ with $\operatorname{div}u=0$, $[u,B]=0$ and $g(u,B)=1$.
   (Then $(\mathcal L_u g)(B,\cdot)=0$ and $u(|B|^2)=0$.)
3. *Axis.* $\Gamma\subset M$ is an embedded circle; $B\neq0$ on $\Gamma$, and $B$ and $u$ are tangent to $\Gamma$.
4. *Rank two on the axis.* With $F=|B|^2$, $G=B(F)$ and $W=\mu(\operatorname{grad}F,\operatorname{grad}G,B)$:
   $W\neq0$ on $\Gamma$.
5. *Closed fibres.* Every orbit of $u$ is a closed curve.
6. *Elliptic axis.* By 1-3 the 1-form $\mu(B,u,\cdot)$ is closed and vanishes at the points of $\Gamma$, so on a
   neighbourhood of $\Gamma$ it equals $d\psi$ for a function $\psi$, unique up to a constant. At every point of
   $\Gamma$ the Hessian of $\psi$, restricted to a plane transverse to $\Gamma$, is definite.
7. *Flat.* The Riemann curvature tensor of $g$ vanishes. ($g$ need not be the metric of a domain in $\mathbb R^3$:
   its holonomy around $\Gamma$ may be nontrivial. For instance, a helically symmetric harmonic field in
   $\mathbb R^3$ can have an elliptic helical field line with $W\neq0$; a tubular neighbourhood of that line, divided
   by the translation that maps the helix to itself after one turn, is a flat QS vacuum tube on which $u$ is a
   Killing field.)

Near $\Gamma$ the level sets of $\psi$ other than $\Gamma$ are compact tori, invariant under the flows of $B$ and $u$:
the flux tori. On them $u$ and $B$ are tangent and independent, and the parallelogram they span has area
$(|u|^2|B|^2-1)^{1/2}$ in the metric that $g$ induces on the torus.

**Question A (the area condition).** Does every flat QS vacuum tube satisfy $u(|u|^2)=0$ on a neighbourhood of
$\Gamma$? Equivalently (since $u(|B|^2)=0$ and $[u,B]=0$): does the flow of $u$ preserve the area form that $g$
induces on every flux torus near $\Gamma$?

**Question B (the off-diagonal strain).** Does every flat QS vacuum tube with
$(\mathcal L_u g)(u,\operatorname{grad}\psi)=0$ on a neighbourhood of $\Gamma$ have $\mathcal L_u g=0$ ($u$ a Killing
field of $g$) on a neighbourhood of $\Gamma$?

**Answers.** For each question: a proof, or a flat QS vacuum tube for which the conclusion fails (explicit, or with
a rigorous existence proof), saying whether its metric is that of a domain in $\mathbb R^3$.
