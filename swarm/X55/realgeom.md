Last updated 2026-11-27 15:15 by X55

# Real geometry of Theorems G and G*

## 1. From the field to the guarded jet sets

1. **Standard, vacuum regularity.** A local potential \(\chi\) for a classical curl-free, divergence-free field is
   harmonic, hence analytic. The starting witness is \(C^1\), with \(u\cdot B=1\), \([u,B]=0\) and
   \(\operatorname{div}u=0\). On regular Boozer tori the usual vacuum normalization gives this system under the
   nonzero profile and axis-extension hypotheses in X53 §1. An elliptic Hessian or a strict extremum in the
   normalized label supplies the corresponding geometric hypothesis below. [Axler–Bourdon–Ramey, *Harmonic Function Theory*, 2nd ed., Thm. 1.28, p. 21](https://axler.net/HFT.pdf) · [X53 §§1–3](../X53/backbone.md)
2. **Specific, the rank guard and regularity of \(u\).** Put \(F=|B|^2\), \(G=B(F)\),
   \(N=\nabla F\times\nabla G\) and \(W=B\cdot N\). Cartan's formula and commutation give \(u(F)=u(G)=0\).
   Then \(N=Wu\), also at zeros, and \(\operatorname{div}N=\operatorname{div}u=0\) gives \(u(W)=0\).
   On a connected axis \(\Gamma\) with \(B\ne0\) tangent and \(B\times u=0\), \(u=B/F\). Thus \(F=F_0\) and
   \(W\) are constant along \(\Gamma\). If \(W\) is nonzero somewhere on \(\Gamma\), \(N/W\) makes \(u\) analytic
   on a tube about a closed \(\Gamma\). Also \(\nabla F=2F_0\boldsymbol\kappa\), so \(W\ne0\) forces positive
   curvature. If \(Q=\operatorname{Hess}_\perp\psi\) for \(\nabla\psi=B\times u\), then
   \(W=-F_0\langle R\nabla F,Q R\nabla F\rangle\), with \(Rr=(B/|B|)\times r\). Definiteness on a closed axis
   implies \(W\ne0\), since the \(u\)-flow transports \(dF\) and zero curvature everywhere cannot close.
   [M26 Lemmas 10, 17–19](../M26/stellarator_vacuum.tex) · [X53 §2](../X53/backbone.md)
3. **Standard analytic dependence, specific normalization.** An axis arc is an integral curve of the analytic field
   \(B\); arclength is an analytic parameter since \(B\ne0\). Translate to the axis point, use the oriented Frenet
   frame, normalize \(F_0=1\) once by \((\chi,u)\mapsto(\chi/B_0,B_0u)\), and spatially dilate to curvature one
   at the chosen point. Positive curvature makes the frame and dilation analytic in arclength. Taylor truncation
   gives an analytic curve \(j_L(l)\) in the algebraic set \(N_L(\mathbb R)\) of stage-\(L\) jets in the axis
   normal form. The degrees are \(L\) for \(\chi\) and \(L-1\) for \(u\). Write its second jet as
   \(q=(P,T,u_{11},u_{12},u_{21})\), with \(s_1=u_{11}\), \(s_2=(u_{12}+u_{21})/2\), and \(\tau=-u_{12}\) at
   curvature one. [Teschl, *Ordinary Differential Equations and Dynamical Systems*, Thms. 4.1–4.2, pp. 113–114](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf) · [Guide, Def. 4.1](../../reports/guide.tex) · [M32 §3](../M32/theorem.md)
4. **Specific, why strained arcs move.** Before the pointwise dilation write \(x=P+s_1\), \(y=T-\tau\),
   \(\tilde x=x/\kappa\), \(\tilde y=y/\kappa\). In \(F_0=1\) units M32 Lemma 2 gives
   \[
      \kappa'=-\kappa s_1,\qquad x'=-2ys_2,\qquad y'=2ys_1,\qquad W=-4\kappa^2 y.
   \]
   Hence \((\tilde x',\tilde y')=\kappa^{-1}(-2ys_2+s_1x,3ys_1)\) is nonzero wherever the strain is
   nonzero. If \(P=s_1=0\) throughout a strained arc, \(x'=0\) forces \(s_2=0\). Thus any strained open arc
   has a subarc in the primed set
   \[
      E_L=\{j\in N_L(\mathbb R):W_0\ne0,\ s_1^2+s_2^2>0,\ P^2+u_{11}^2>0\}.
   \]
   The pointwise input of G makes \(E_L\) empty. Proposition Z excludes a curve in \(E_L\) with moving \(q\);
   the field supplies one on the subarc. The moving-jet implication and treatment of the symmetric-type
   alternative are the project-specific content of Z. [M32 Lemma 2 and Cor. 4](../M32/theorem.md) · [M37 Lemma H and H.5](../M37/theorem.md) · [M66 §6.4](../M66/result.md)
5. **Standard extremum argument, specific polynomial.** On a closed axis with strain somewhere, the positive
   maximum of \(\phi=E/\kappa^2\), \(E=S:S\), occurs where \(E>0\). At that point the normal-form third jet
   satisfies \(A=2S:D_z S+2s_1E=0\). More generally \(w=\exp(a\tilde x)\) is positive and dimensionless, and
   \(D(w\phi)=0\) gives \(A+a\tilde x'E=0\), with \(\tilde x'=s_2 W_0/2+u_{11}(P+u_{11})\) in normal form.
   On a half-turn-invariant strained jet \(A=0\) and \(A+a\tilde x'E=2ags^3\ne0\) for \(a\ne0\). The positive
   exponential has an odd exponent under the half-turn. With unit weight, invariant jets satisfy the
   stationary equation and supply the (AX)(i) part of the finite input. The second derivative at a maximum
   also gives the corresponding inequality on a fourth jet. [M37 §4](../M37/theorem.md) · [M66 §6.3](../M66/result.md)
6. **Specific conclusion, standard curve geometry.** Once \(S=0\) on \(\Gamma\), M32 Lemma 2 gives constant
   curvature and torsion. A constant-curvature, constant-torsion curve is a circular helix or circle, and a
   closed one is a circle. Then \(\det Q=-(P^2+T^2)<0\) since \(W\ne0\). An indefinite transverse Hessian
   excludes even a degenerate local extremum of the normalized \(\psi\). To exclude elliptic axes alone,
   one can restrict each input to \(\det Q>0\). This conclusion uses strain on the axis and makes no
   neighbourhood Killing assertion. [M32 Cor. 3](../M32/theorem.md) · do Carmo, *Differential Geometry of Curves and Surfaces*, Prentice-Hall (1976), §1-5, p. 19.

## 2. Exactly what curve selection gives

**Standard theorem, applied to this input.** Take \(L\ge3\). The normal-form conditions and equations defining \(N_L\) are
polynomial, and the guards of \(E_L\) are polynomial strict inequalities after squaring \(W_0\). Thus
\(Z_L=\pi_2(E_L)\subset\mathbb R^5\) is semialgebraic by Tarski–Seidenberg. The following conditions are
equivalent, including when \(E_L\) is restricted to \(\det Q>0\).

- \(E_L\) contains no real-analytic arc with nonconstant \(\pi_2\).
- \(Z_L\) is finite.
- \(Z_L\) is empty or has semialgebraic dimension zero.

Indeed, finitely many connected Nash cells cover \(E_L\). If the image is infinite, \(\pi_2\) is nonconstant on
at least one cell. There it has a nonzero derivative somewhere, and an analytic chart line gives a moving arc
in \(E_L\) itself. The finite-image direction uses connectedness of an interval. This is the same real-geometric
mechanism as analytic curve selection, with a cell in the **source** to guarantee an analytic lift. Selecting a
curve in an image alone does not address lifting or prescribed velocity. For comparison, Milnor, *Singular
Points of Complex Hypersurfaces*, Ann. Math. Studies 61 (1968), Lemma 3.1, p. 25. [Coste, *An Introduction to Semialgebraic Geometry*, Thm. 2.3, §3.1.3 (Nash cells), Cor. 3.8 and §3.3.1](https://arxiv.org/pdf/2611.31550)

A zero-dimensional algebraic container for \(Z_L\) suffices. The dimension of its **real** Zariski closure agrees
with the semialgebraic dimension by Coste Thm. 3.20. For an affine guarded lift the ordinary elimination ideal gives
the scheme-theoretic image, which can contain extra points or components contributed by complex jets. The mirror's
Stacks tag 056A begins “If \(A\to B\) is a ring map with kernel \(I\), then the scheme theoretic image”.
Here \(A\) is the base coordinate ring and \(B\) includes all coefficient and inverse-guard variables.
[Coste Thm. 3.20](https://arxiv.org/pdf/2611.31550) · [Stacks 056A](https://stacks.math.columbia.edu/tag/056A)

## 3. Smaller sufficient tests on the real locus

**Fixed first integrals.** Let \(p(j)=(\tilde x,\tilde y)\), a linear function of the normal-form second jet.
Set \(d=\det Q\) in \(F_0=1\) units and \(c=d^3/W^2\), which is unchanged by the pointwise dilation and is constant
along actual axes. It suffices, for each \(c_0\in\mathbb R\), that
\[
   \{p(j): j\in E_L,\ c(j)=c_0\}
\]
be finite. A strained primed arc would stay in one fibre and have nonzero \(p'\) there. This replaces a global
five-coordinate projection with a two-coordinate projection at fixed invariant. One can use any finite list of
additional rational dilation-invariant first integrals of order \(\le L\) from M37 Lemma C and Proposition F,
for example \(H_{GG}\) and \(c\). Use the projected **joint** image of the integrals and \(p\). Positive-dimensional
fibres of the projection to the integrals are the only tests left. If the joint image \((c,p)\) has real dimension
at most one, the bad \(c\)'s form a finite set by semialgebraic triviality and the fibre dimension bound. This
applies also after a necessary filter such as M37's \(v\in\pi_2(T_jN_L)\) or an obstruction from stage \(L+1\).
Those filters must hold on the entire guarded scope. For example, on a covered smooth 3-dimensional chart, two
obstruction rows with independent differentials at their common zeros cut the dimension to at most one. Singular
strata and other sheets need their own bounds. [M37 Lemmas H, C and Prop. F](../M37/theorem.md) · [Coste Thm. 4.1 and Cor. 4.2](https://arxiv.org/pdf/2611.31550)

**A maximum condition inside the primed scope.** Use the nonnegative dimensionless weight
\(f=(P/\kappa)^2+(s_1/\kappa)^2\) in \(F_0=1\) units. If strain occurs on a closed axis with \(W\ne0\), §1.4
makes \(fE>0\) somewhere. A positive maximum of \(fE/\kappa^2\) is attained at \(f>0\), \(E>0\), and supplies
the pointwise equation
\[
       f A + E\,D f=0
\]
in normal form. \(D f\) is polynomial in levels at most three after the normalized derivative is taken. In
particular \(D(P/\kappa)\) and \(D(s_1/\kappa)\) at \(\kappa=1\) are their Frenet derivatives plus \(s_1 P\)
and \(s_1^2\), respectively. Thus emptiness of this stationary set **inside \(E_L\)** implies the closed-axis
conclusion of G, and is implied by (AXG′_L). A positive maximum automatically discards every symmetric-type
second jet, including non-invariant jets of that type. The same proof allows multiplication by another
nonnegative analytic factor which is positive somewhere on a strained primed arc. In particular
\(f(P^2+T^2)/\kappa^2\) selects a maximum in M66's regular chart if \(P,T\) do not vanish identically.
The resulting stationary equation remains polynomial in the normalized third jet. [M32 Cor. 4](../M32/theorem.md) · [M37 §4](../M37/theorem.md)

**Weights at fixed invariants.** For \(a\ne0\) the bad parameters of the odd-weight test at a fixed invariant
\(c_0\) form a semialgebraic set. Off \(\tilde x'=0\) they are exactly the image of
\(-A/(E\tilde x')\) on the strained stage-\(L\) set with \(c=c_0\). A jet with \(A=\tilde x'=0\) makes every
parameter bad on its fibre. The \(a\) used in the maximum argument may depend on \(c_0\), since \(c\) is
constant on each actual axis. With \(w=\exp(a\tilde x+b\tilde y)\), a strained jet gives the affine line
\(A/E+a\tilde x'+b\tilde y'=0\) in weight space by §1.4. A finite image in
\((A/E,\tilde x',\tilde y')\) at fixed \(c_0\) then suffices, because finitely many lines cannot cover the weight
plane. On invariant jets the extra \(\tilde y'\) vanishes, so \(a\ne0\) still avoids those jets. The quantified
condition is that for each relevant \(c_0\), at least one weight lies outside the bad set. Sample ranges of the
ratio give no such coverage conclusion. [M37 H.5 and Remark G*.1](../M37/theorem.md) · [Coste Thm. 2.6](https://arxiv.org/pdf/2611.31550)

## 4. The real \(\eta=0\) stratum for closed axes

Here \(\eta=-P-iT\) is M66's complex pivot, distinct from the first-order strength amplitude of X28. Off
\(\eta\equiv0\) on the actual axis, its zero set is isolated by analyticity. A strained primed subarc can be
chosen off it, including in the first-integral test, or the extra factor in §3 can select a maximum off it.
The pointwise input as stated in the graph still includes the entire real stratum. For the closed-axis field
implication the one case that needs its own argument is \(P=T\equiv0\).

**Specific, periodic Riccati restriction.** In physical arclength, M37 Lemma H(vii) gives
\(x'=x^2-y^2+d\), \(y'=2xy\) when \(P=T=0\). At a minimum of \(|y|>0\) on the closed axis, \(x=0\) and
\((|y|)''=2(d-y^2)|y|\ge0\). Thus \(d>0\) and the axis must be elliptic. In particular the degenerate and
indefinite cases of \(P=T\equiv0\) require no jet elimination for closed axes. [M37 Lemma H](../M37/theorem.md)

**Standard normal form, specific connection to M23.** An elliptic closed axis in the normalized-witness setting has
an analytic chart producing the formal vacuum Boozer data used by X28 and M23:

- On a small tube, the closed form \(B^\flat\) has period equal to the axis length \(\ell\) since \(F_0=1\).
  Integrate it modulo \(\ell\) to define a circle-valued \(\chi\). The map \((F,G,\chi\bmod\ell)\) has
  nonzero Jacobian \(W\) on the axis and is one-to-one there. The analytic inverse function theorem and
  compactness give a product chart on a smaller tube. For injectivity, any pairs arbitrarily close to the axis
  with the same image would have limiting points on the axis with the same image, hence a common limiting point
  where the map is a local diffeomorphism.
- In the product chart M37 Lemma C gives \(u=\partial_\chi\), \(H=B(G)=H(F,G)\), \(W=W(F,G)\) and
  \(d\psi=(H\,dF-G\,dG)/W\). The horizontal part \(V=(G\partial_F+H\partial_G)/F\) of \(B/F\) is the Hamiltonian
  vector field of \(\psi\) for \(\mu=(F/W)dF\wedge dG\), with convention \(\iota_V\mu=-d\psi\).
  On the cross-section \(\chi=\mathrm{const}\), \(\mu\) is the magnetic flux form. The transverse determinant
  \(d>0\) makes the critical point of \(\psi\) on the section a definite Morse point. The section is a disk
  and the closed form \(d\psi\) there has a single-valued primitive, which extends constantly in \(\chi\).
- The real-analytic isochore Morse lemma gives analytic section coordinates \((X,Y)\) with
  \(\mu=dX\wedge dY\) and \(\psi=\psi_0+\Lambda(I)\), \(I=(X^2+Y^2)/2\), \(\Lambda'(0)\ne0\). Use the lemma
  on \(-\psi\) for a maximum. A nonconstant analytic density is first flattened by integrating it in one
  variable, an analytic local diffeomorphism since the density is nonzero. Then in polar coordinates
  \(B/F=\partial_\chi+\Lambda'(I)\partial_\theta\), the volume is \(F^{-1}dI\wedge d\theta\wedge d\chi\), and
  \(B^\flat=d\chi\). This gives X28's \(g=1\) vacuum covariant and contravariant forms and the flux radius
  \(r=\sqrt{2I}\). Also the Taylor coefficients of \(|B|\) in \(X,Y\) are independent of \(\chi\).
  Since \(dF\ne0\) on the section, rotation of \(X,Y\) makes the linear strength term a nonzero multiple
  of \(r\cos\theta\). The signed transform per length is \(\Lambda'(0)\ne0\). The inverse product chart
  is analytic in \(X,Y,\chi\), so its Taylor coefficients give the requisite periodic Frenet expansion.

This application of the analytic isochore Morse lemma uses a nondegenerate extremum and a nonvanishing area form.
[Anastassiou, *On normal forms and first integrals of planar maps at elliptic fixed points*, arXiv:2609.21417v4, Lemma 3.3, pp. 5–8](https://arxiv.org/pdf/2609.21417v4) · [M37 Lemma C](../M37/theorem.md) · [X28 Theorem A](../X28/theorem.md) · [X28 vacuum conventions](../X28/vacuum_reduction.md)

Now M23 Lemma 1 identifies its \(P,T\) with the transverse Hessian entries of \(\chi\). Its Lemma 5 rules out the
nonconstant zero-quadrupole class at third radial order. The constant case has constant curvature and nonzero
torsion \(-\nu/\kappa^2\), hence cannot close. Thus the closed-axis case \(P=T\equiv0\) reduces to an existing
Boozer obstruction, with the conclusion inheriting the **accepted-in-outline** grade of M23 Lemma 5 until that
input is upgraded. This is a shortcut for field implications on closed axes, including the guarded maximum
test. The real \(\eta=0\) stratum of the original finite inputs and the open-arc version still have their own scope.
[M23 Lemmas 1 and 5](../M23/theorem.md) · [M23 verdict](../ORCH/referee_round3.md#M23)

## 5. What the interval certificates certify

**Standard theorem, M36's application.** For a square \(C^1\) system on a box, the preconditioned interval
Newton/Krawczyk inclusion in the interior gives a root and nonsingularity. M36 uses a 680-equation square
restriction with 26 frozen coordinates. The 624 row-basis equations and 56 compatibility coefficients imply
all stage-9 equations by M36 Proposition 3, which is the specific step needed for an overdetermined jet system.
The signs of \(P,u_{11},W_0,d\) on each box give the guards at the enclosed root. Floating preconditioning
and pivot selection only propose matrices. Arb checks the inclusion and signs. [Rump, *Verification methods*, Acta Numerica 19 (2010), Thm. 13.3](https://www.tuhh.de/ti3/rump/intlab/ActaNumerica2010.pdf) · [M36 Prop. 3 and Thms. 4, 4′](../M36/theorem.md)

**Specific new check, exact and internally checked.** Let \(g(z,a)=0\) be the same system in scaled unknowns
\(z\) and frozen parameters \(a\). At each certified zero, the analytic IFT gives a local graph with the 26
frozen coordinates free. The scaled derivative \(U=dz/da\) satisfies
\[
   (1-C)U=R,\qquad C=1-Yg_z,\qquad R=-Yg_a
\]
for the certificate's preconditioner \(Y\). The script encloses \(R+CR\) and adds a per-column sup-norm bound
\(\|C\|_\infty^2\|R_j\|_\infty/(1-\|C\|_\infty)\) on the remainder. It projects to \(q\) and differentiates the
rational map \((c,\tilde x,\tilde y)\). The enclosed minors certify rank three of the latter projection at
both existing roots. The \(q\)-projection also has rank at most three in a neighbourhood because its kernel
contains the 23-dimensional affine stage-9 fibre with fixed levels \(\le6\) from M66. The constant-rank theorem
makes the image in \(q\) locally a 3-manifold, with \((c,\tilde x,\tilde y)\) as local coordinates.
Consequently Proposition Z's unfiltered stage-9 input fails, including elliptic jets, and fixed-\(c\)
fibres near these points still have moving \((\tilde x,\tilde y)\). These arcs concern stage 9, and the
velocity of an actual axis remains a separate condition. [Krantz–Parks, *A Primer of Real Analytic Functions*, 2nd ed., §2.3, p. 35](https://link.springer.com/chapter/10.1007/978-0-8176-8134-0_2) · [M66 fibre proof](../M66/REVIEW.md#verdicts) · [Script](projected_rank.py) · [Run log](projected_rank.txt)

**Specific certificate, M66's application.** Fix the six-jet and use M36's affine linearity in levels 7–9.
On the regular chart the fibre rank and the column identities make six coefficients of \(\Phi_6\) with
\(z\)-exponent at least four invariant under every such fibre move. One nonzero enclosure suffices to rule out
stage 10. The full-coefficient boxes used in the interval evaluations certify this for any stage-9 jet in
either box that has the regular guards, including all alternate completions of its six-jet. A six-jet
neighbourhood also follows by a constant-rank local section: hold the free high coordinates at their central
values and solve a fixed invertible minor for the pivot coordinates on the consistent six-jet locus. An
explicit radius in six-jet coordinates would require bounding that section into the full box. For a larger
patch, use a **parametric** inclusion with the free parameters in the box, followed by an interval evaluation
of the obstruction on the resulting graph. A finite cover requires controlling every guard boundary and
unbounded end. [M66 §4.2](../M66/result.md) · [M66 certificates](../M66/runs/c2_cert10_a.txt) · [Elliptic certificate](../M66/runs/c2_cert10_ell.txt)

