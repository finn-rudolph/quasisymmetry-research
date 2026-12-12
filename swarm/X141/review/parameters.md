# A proposed extension of X141 to Question 3.a

**CLAIM by the referee, 12 Dec 2026. Needs independent review.** X141 does not use this extension. References and equation numbers below are to [the submitted proof](../proof.md) and [its estimates](../elliptic.md).

**Proposed corollary.** For each fixed $0<a<1$, arbitrarily near the reference one can find a *single* nonsymmetric vacuum equilibrium through which smooth families with arbitrarily many independent parameters pass. Each has a moving interior angular QA leaf of helicity $(1,0)$, with the nested filling of §8. Independence holds for physical fields modulo rigid motions. This addresses the family formulation of [Question 3.a](../../../OPEN_QUESTIONS.md), with no assertion that the full solution space is a manifold.

## Fixing the inverse for each width

The high block in §4 depends on $k$. Perturbing $k$ by a fixed amount moves the critical index by order $n^2$ and the estimates do not justify differentiating the selected inverse uniformly. I propose maintaining **$k=1$ identically** by one more reparametrization after the time change in §6.

Start each step with $k=1$. Keep the same normalization in time, but construct its inverse on width $w-3\delta/4$ using the margin from $w-5\delta/8$. As in (18), the cost through $K$ derivatives is
$O(E)$ with $E=C(\delta M_0+l\delta^{-B_1})\ll\delta$.
Write $\bar X,\bar p$ for the result. In the enlarged strip just specified it satisfies the first bound of (17) and the difference bound there, by the same chain rule. At $s_{w'}$ the value of $\bar D$ is the constant $\bar k D_0(s_{w'})$, with $|\bar k-1|\le C E$ by (18). Here and below $w'=w-\delta$.

Use
\[
 f_v(s)=\frac{\sin s\,(\cos s+\cosh v)}{\sinh^2 v},\qquad
 \sigma(s)=s+(\bar k-1) f_{w'}(s).
\]
This lift is odd, periodic modulo $2\pi$, fixes $s_{w'}$ and has derivative $\bar k$ there. Indeed $\sin(\pi-i v)=i\sinh v$. Its displacement is $O_W(E)$ through $K+2$ derivatives since $w'\ge W>0$. Choosing the smallness constants after fixing $W$ makes it map width $w'$ inside $w-3\delta/4$. It is a circle diffeomorphism for the real data.

Set $X^+(s,t)=\bar X(\sigma(s),t)$ and $p^+=\bar p$. Orthogonality and alignment persist. The speed $L$ acquires the factor $\sigma'$, the normal and unit meridian tangent just compose, so
\[
 D^+=\frac{\bar D\circ\sigma}{\sigma'},\qquad
 \partial_s D^+=(\partial_s\bar D)\circ\sigma
                 -(\bar D\circ\sigma)\frac{\sigma''}{(\sigma')^2}.
\]
Thus (6) holds with $k=1$. For the last term we also need pure time derivatives of $\bar D$ through $K-1$. These are uniformly bounded by integrating the controlled mixed derivatives from $s_{w'}$ along bounded segments modulo the real period, using the constant value at that point. For the first term compare to $\partial_s D_0$ by moving the known reference, at cost $O_W(E)$. This proves the mixed part of (17) with the same exponents. The ordinary chart norms cost a factor $1+O_W(E)$ on the perturbation plus $O_W(E)$ on the reference, with one spare derivative for differences, just as in §6. The extra composition preserves the residual estimate by strip inclusion. It changes no real physical field.

## Holomorphy in finitely many seed amplitudes

For each $j\ge1$ take the real kernel in §3 at $n=2j$ and scale its normal displacement $\rho_j$ from (3) to have norm $|\rho_j\nu_0|_{K,2W}=1$. The width $3W$ works for every fixed mode by the common tail root $b$ in §3. Only the estimate constants there depend on $j$. For a finite list start §7 with
\[
 Z=X_0+\sum_{j=1}^m c_j\rho_j\nu_0,\qquad \sum |c_j|<c_* .
\]
The linearized residual vanishes. Thus the initial size and error are $O(\sum|c_j|)$ and $O((\sum|c_j|)^2)$ with constants independent of $m$. Use the same widths, cutoff $N$, fixed linear choices of inverses at each width and extra meridian change in every run, including initialization. Appending zeros now gives the very same iteration.

Here are details for complex $c_j$.

* Extend all geometric operations bilinearly, with roots continued from the reference. The three symmetries remain linear parity constraints. The positive-real-part estimates for the pullback problems hold in the complex ball by the auxiliary estimates. In (14) the second coefficient is obtained by changing $iC$ to $-iC$ without conjugating data. Parity identifies the two meridian edges. The model uses the **real** $k=1$ throughout. The inverse $R$ in §5 is fixed and complex linear by complexification.
* For a holomorphic finite-parameter family of aligned charts, $(\mathcal P_X-\mathcal Q)R$ is holomorphic in the Hilbert space operator sense. For finite trace polynomials this follows coefficient by coefficient from the elliptic problems and formulas (3)–(4). Approximate $Rf$ in the now fixed space $Z$ by such polynomials, using (15) and the low-band estimate. This gives weak holomorphy for every matrix element, with local uniform operator norm bound. Scalar Cauchy integrals on a parameter polydisk give operator Taylor coefficients with geometric bounds by duality, hence norm holomorphy on smaller polydisks. The same argument applies to the displacement map. The series inverse in §5 converges uniformly.
* The implicit maps and Picard solutions in §6 are limits of holomorphic contractions. The integral of the square root, its inverse and the new $\sigma$ are holomorphic with the bounds above. Strip margins permit differentiation on the smaller strips. All identities using real physical reparametrization, tangency or the shape derivative hold for complex parameters by holomorphic uniqueness from the real ball. In particular at each finite step continue the identities for the new potential trace and residual from real parameters. The complex pullback problem alone defines these quantities off the real ball. This argument uses no complex ambient change of domain.
* Equations (17)–(19) consequently hold uniformly on the complex ball for small fixed $c_*$. The limit on smaller strips and its field on a fixed inner core depend holomorphically on the parameters by uniform convergence and the auxiliary estimates. The derivative of the physical field at zero in direction $j$ is precisely the gradient of the corresponding harmonic kernel, by the quadratic bound on later normal displacements in §7.

## A uniform enlargement

For clarity the chosen base equilibrium should have the same outer domain for all lists with appended zeros. One needs some common exterior reach. This follows from the uniform analytic bounds on the surface and potential trace, as can be seen directly in normal coordinates $X+y\nu$. On a fixed narrower strip they are regular for small $|y|$ by closeness to the reference. Subtract $t$ from the potential. Its Cauchy equation is
\[
 \partial_y^2 u=g+\sum_{j\le1,\ j+|\alpha|\le2}
 A_{j\alpha}\partial_{s,t}^\alpha\partial_y^j u .
\]
All coefficients and the source are bounded holomorphic functions on an angular strip and $y$ disk of common radius $R<1$, uniformly for the lists. The initial traces are $p-t,0$.

For $u=\sum u_l y^l$, induction gives $|u_l|_{0,v}\le H C^l(R-v)^{-l}$ for $0<v<R$, taking $H,C$ sufficiently large. Indeed Cauchy's bound at increment $(R-v)/(l+2)$ adds at most $C_\alpha(l+2)^{|\alpha|}(R-v)^{-|\alpha|}$ to this estimate as a factor. At the coefficient of $y^p$ a term using the $k$th coefficient of $A$ costs a constant times $R^{-k}$ times the bound for $l=p-k+j$ with the indicated derivatives and at most $(p+2)^j$. Divide by $(p+1)(p+2)$, then by the proposed bound for $u_{p+2}$. The ratio is at most a constant times $C^{-k+j-2}$ since $j+|\alpha|\le2$ and $(R-v)/R\le1$. The source is bounded the same way with a factor $C^{-2}/H$. Summing closes the induction. Hence a uniform smaller collar works and is analytic in the parameters. The gluing in §8 identifies the real solutions.

After shrinking $c_*$, the collar and filled interior contain a common neighborhood of the reference closed solid and the field is close there in $C^1$ by the uniform bounds and dependence along straight parameter rays. At $\phi=0$ choose a common disk slightly larger than the reference. It encloses the selected section curves, and trajectories make a full turn in that neighborhood by closeness. Sweep that disk, moving the intermediate radial levels smoothly to include the selected curve, using §8 with a cutoff vanishing also near the new outer edge. The domain depends smoothly on each list and coincides at appended zeros. The field is smooth in the parameters across the selected torus by the collar argument. The section construction requires only smooth labels.

## One base point and independence

Choose a fixed circular inner core invariant under the three symmetries, strictly inside the region where $Y_X=Y_0$. The first $m$ field derivatives at zero are independent on this core by their distinct cylindrical Fourier modes and harmonic continuation. Test them with $m$ fixed real linear functionals there, for example inner products against these derivatives. The resulting Jacobian determinant along $(c_1,0,\ldots,0)$ is analytic in $c_1$ and nonzero at zero. Avoid the countable union over $m$ of their discrete real zero sets. A single arbitrarily small nonzero $c_1$ then works for every $m$. Section 8 still proves absence of any infinitesimal Euclidean symmetry on this first-seed branch, which is open by injectivity of a map from six dimensions on the core.

In fact the rigid directions are transverse to these derivatives. For any of the three generating orthogonal symmetries $g$ we have $g_*B=\pm B$ with fixed sign. If $[K,B]$ transforms with the same signs as the family, then $[g_*K-K,B]=0$. Injectivity forces $K$ invariant under all three. The half-turn leaves only axial translation and rotation, and the two reflections kill these respectively. Thus $K=0$.

Locally the finite test Jacobian separates parameters. Six further continuous linear tests on core fields can be chosen to vanish on the parity subspace and separate the six rigid directions, by projection onto its complement and finite-dimensional linear algebra. The implicit function theorem applied to those tests of a rigidly moved field shows that only the identity near the identity can take one nearby member to another. Use a slightly smaller core for evaluation. Even allowing distant rigid motions gives at most finite local multiplicity. Translations between the bounded domains are bounded, rotations and reflections lie in a compact group, and two such motions sufficiently close together taking the same source to family members differ on the target side by a motion near the identity. A finite cover suffices. These parameters change the field itself, independently of the chosen labels.

**Review request.** Check the meridian normalization and its mixed derivative estimate first, then complex dependence of the bounded inverse on data with $k$ fixed, and the common enlargement. This proposed conclusion concerns resonant angular QA only.
