## 3. Theorem 2: the signature must be used

**Theorem 2.** On $\mathbb R^{2,1}$ with metric $dR^2+R^2d\phi^2-dz^2$ and volume form $R\,dR\wedge d\phi\wedge dz$ let
$$\chi=\phi+\tfrac12(R^2-R_0^2)\,z+\tfrac13z^3,\qquad \mathbf B=\nabla\chi,\qquad \mathbf u=\partial_\phi ,
\qquad \Gamma=\{R=R_0,\ z=0\}.$$
Then: $\mathbf B$ is a gradient with $\operatorname{div}\mathbf B=0$; $\mathbf u$ is a Killing field with
$\operatorname{div}\mathbf u=0$, $[\mathbf u,\mathbf B]=0$, $\langle\mathbf u,\mathbf B\rangle=1$; on the closed spacelike curve
$\Gamma$: $\mathbf B=R_0^{-2}\mathbf u\neq0$; $\iota_{\mathbf u}\iota_{\mathbf B}\mu=d\psi$ with
$$\psi=\tfrac18(R^2-R_0^2)^2+\tfrac12R^2z^2,$$
which has a strict minimum along $\Gamma$ with Hessian $R_0^2\,(dR^2+dz^2)$ on the normal planes. Moreover $W\ne0$ on
$\Gamma$, $F=R_0^{-2}$ there, and in the coordinates $(\chi,F,G)$: $\mathbf u=\partial_\chi$, $H=h(F,G)$, $W=w(F,G)$,
the Gram matrix of $(d\chi,dF,dG)$ has first row $(F,G,h)$ and determinant $-w^2$, and
$$h_F(R_0^{-2},0)=-R_0^2<0 .$$
Equivalently ($z\mapsto -iz$): $\chi_{\mathbb C}=\phi+i\,[\tfrac13z^3-\tfrac12(R^2-R_0^2)z]$ is a complex-valued harmonic
function on a real Euclidean tube around the real circle $\Gamma$, and $(\nabla\chi_{\mathbb C},\partial_\phi)$ satisfies
1–3 of the brief (complex bilinear dot product) with the same function $h$ (and $w$ multiplied by $\pm i$); in
particular $h_F<0$.

*Proof.* $\nabla\chi=R^{-2}\partial_\phi+Rz\,\partial_R-(\tfrac12(R^2-R_0^2)+z^2)\partial_z$, so
$\operatorname{div}\nabla\chi=R^{-1}\partial_R(R^2z)-\partial_z(\tfrac12(R^2-R_0^2)+z^2)=2z-2z=0$.
$\partial_\phi$ is Killing; the components of $\nabla\chi$ do not depend on $\phi$; $d\chi(\partial_\phi)=1$.
On $\Gamma$ the $R$- and $z$-components vanish. Contracting,
$\iota_{\mathbf u}\iota_{\mathbf B}\mu=R\,[B^R\,dz-B^z\,dR]=R^2z\,dz+R(\tfrac12(R^2-R_0^2)+z^2)\,dR=d\psi$.
$\psi_{RR}=\tfrac12(3R^2-R_0^2)+z^2$, $\psi_{zz}=R^2$, $\psi_{Rz}=2Rz$ give the Hessian.
$F=R^{-2}+R^2z^2-(\tfrac12(R^2-R_0^2)+z^2)^2$. To first order at $\Gamma$, with $r=R-R_0$:
$F-R_0^{-2}=-2R_0^{-3}r$, $G=\mathbf B(F)=-2R_0^{-2}z$, $H=\mathbf B(G)=2R_0^{-1}r$. Hence
$dF\wedge dG\wedge d\chi\neq0$ on $\Gamma$ ($W=-4R_0^{-6}$), and $H=-R_0^2(F-R_0^{-2})+O(2)$. The statements about
$(\chi,F,G)$ follow as in (S2) and Theorem 1.1, whose proofs use only non-degeneracy of the metric; the
determinant of the Gram matrix is $\det(g^{-1})\cdot(\partial(\chi,F,G)/\partial(R,\phi,z))^2=-R^{-2}\cdot R^2W^2$.
The complex version is the same computation with $z$ replaced by $-iz$. $\square$

*Exact check.* For $R_0=1$, on $z=0$: $F=1-\rho+\tfrac34\rho^2+O(\rho^3)$, $H=\rho+O(\rho^3)$ with $\rho=R^2-1$, so
$h(F,0)=-(F-1)+\tfrac34(F-1)^2+\dots$, i.e. $h_F=-1$, $h_{FF}=\tfrac32$. `code/check_complex_solution.py` verifies with
exact arithmetic that the corresponding complex axis data ($K=\bar K=1$, $Q=-\tfrac12$, "$\bar Q$"$=+\tfrac12$,
$C=\tfrac5{24}$, "$\bar C$"$=-\tfrac5{24}$) satisfy the hierarchy of Section 5 through level 4 and returns the same $h_{FF}=\tfrac32$.

**Consequences (the precise negative result).**

1. Every identity that follows from 1–3 by differentiation, algebra and integration by parts holds verbatim for this
   example (complexify). Hence *no argument of that type can prove (N)*, and none can prove the step "Killing
   $\Rightarrow$ no elliptic axis". A proof must use an inequality that is true only for a definite metric
   (maximum principle, positivity of a square, hyperbolic geometry of the disc $|\varsigma|<1$ of Section 4, ...).
2. In the flat-metric form the signature enters only through the sign of the determinant ($+w^2$ versus $-w^2$) and the
   positivity of the lower block. With the other sign there are solutions with closed axis and trivial holonomy.
3. In the near-axis language of Section 4: for Killing data $h_F=4Q\bar Q-\tau_0^2$ (Lemma 6.1). A closed orbit of a
   Killing field needs $\tau_0=0$, so $h_F=4|Q|^2\ge0$ in the real case; the example has "$Q\bar Q$"$=-\tfrac14R_0^4<0$.
   So the reality condition $\bar Q=\overline{Q}$ is exactly what excludes the Killing solutions with closed elliptic
   axis, and any proof that non-Killing solutions do not exist must be compatible with their existence over $\mathbb C$
   being undecided.

---


---

### 8.1 Attempts that failed (exact scope)

1. **Generalising the Killing argument (maximum principle / Ampère).** In the coordinates of Theorem 1.5 put
   $Q_*=Fp/(1+p)=F\sin^2\angle(\mathbf u,\mathbf B)$ and $\theta=dt-(q/p)d\psi$. Then (M) is
   $g=\tfrac p{Q_*}(d\chi-Q_*\theta)^2+Q_*\theta^2+d\psi^2/p$, and $d\chi-Q_*\theta=\mathbf u^\flat/|\mathbf u|^2$. For a Killing
   rotation this 1-form is $d\phi$, so $Q_*\theta$ is exact, which contradicts $\oint Q_*\,dt>0$ on the poloidal loops:
   this is the brief's argument. In general $\Delta\psi=-\mathbf B\cdot\operatorname{curl}\mathbf u$, and on an elliptic axis
   $\mathbf u\cdot\operatorname{curl}\mathbf u=-\Delta\psi=2\Omega\cosh d\ne0$ (Theorem 3(d), $b=1$): the plane field
   $\mathbf u^\perp$ is *not* integrable along the axis. So the obstruction for Killing fields (a closed orbit forces zero
   pitch) has no pointwise analogue; one would have to show that a field with non-zero helicity density on a closed
   orbit and with strain of the form $\lambda(e_1e_1-e_2e_2)$, $S\mathbf B=0$, cannot have all orbits closed. I found no
   way to do this. Scope: no maximum principle for $\psi$, $|\mathbf u|^2$, $p$, $|S|^2$ was found; none was disproved.
2. **Integral identities.** Every identity I derived from $\oint_{\mathbf u\text{-orbit}}\mathbf u(f)\,d\chi=0$ or
   $\int_{\text{flux surface}}\mathbf B(f)\,d\chi\,dt=0$ with $f$ built from $x$, $\mathbf B$, $\mathbf u$, $\psi$ (momentum,
   angular momentum, virial, vector area of the orbits, centroid of the orbits) is either a tautology of
   periodicity or valid for every vacuum field with nested flux surfaces. This agrees with BRIEF item 6, and
   Theorem 2 shows that identities without a sign cannot suffice.
3. **Averaging over the circle action.** $\bar g=\frac1P\oint\phi_s^*g\,ds$ is $\mathbf u$-invariant, has $\nabla_{\bar g}\chi=\mathbf B$ and
   $\operatorname{vol}_{\bar g}\ge\operatorname{vol}_g$ with equality iff $\mathbf u$ is Killing (concavity of $\det^{1/3}$). But $\bar g$ is not flat
   and I found no inequality in the other direction.
4. **Hodograph.** Along $\mathbf u$-orbits $\partial_\chi\mathbf B=\tfrac12\operatorname{curl}\mathbf u\times\mathbf B$ (this is $S\mathbf B=0$), so the
   orbits in $\mathbf B$-space lie on spheres and are level curves of $G$ there. No further structure was found; the
   hodograph map is singular on the axis where $\chi_{nn}=0$.
5. **Second order in the distance.** $\mathcal C_3=0$ is equivalent to a forced oscillator equation of frequency
   $\Omega$ for the coefficient of $|Z|^2$ in $F_2$ ($Z$ as in Theorem 3(e)); on a closed axis it has no solvability
   condition off resonance. So there is no integral obstruction at this order (Theorem 4.3 shows more).
6. **Searching for an exact non-Killing solution with $W\ne0$** (real, complex, or with holonomy). The two-mode
   family of Theorem 4.3 dies at level 4. A hand computation (not included) for potentials homogeneous of degree
   0, $\chi=\operatorname{Re}f(\tan\tfrac\theta2e^{i\phi})$, gave only Killing $\mathbf u$ or the fields with $W\equiv0$ of the
   brief. I know no non-Killing solution with $W\ne0$, in any signature.
7. **A first version of the shear of Proposition 7.15**, with $h_{FF},h_{FFF}$ parametrised by hand
   ($h_{FF}=2\omega_Fh_F+\dots$) instead of by the exact change of coordinates in the $(F,G)$-plane, left singular terms
   such as $a_G^2c_1^3K(G\bar K+\tfrac12\bar GK)/\epsilon'^6$ and suggested, wrongly, that $a_G\ne0$ needs a separate argument. The
   terms are produced by the singular part of the constant in $h_{FF}$, which that parametrisation hides.

