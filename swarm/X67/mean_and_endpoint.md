# The ordinary mean and the six endpoint moments together

**Theorem.** There are real analytic closed embedded spatial axes with
\[
 W_0=6,\qquad h_F=-191/256,\qquad \inf_\Gamma |Q|>0 ,
\]
and Euclidean vacuum potentials realizing their data, for which all the following conditions hold simultaneously.

1. The entire quotient flow \(X\) holds along the axis, including levels two and three and the two-dimensional area trace \(w_{11}=0\) at level four.
2. With \(h_{FFF}=\langle\Xi_4\rangle\) the single arclength mean on the axis, \(h_{FFF}>\Xi_4^{\min}\) pointwise.
3. For \(r=\Xi_4-h_{FFF}\) all six components of \(D{\cal H}_\Gamma[0,r]\) vanish. The actual Euclidean endpoint is the identity.
4. The remaining full level-four equation fails. In a family with arbitrarily many field periods its failure has a nonzero second Fourier harmonic at second order in the branch amplitude.

For each fixed \((\alpha,\beta)\ne(0,0)\) one can instead impose \(D{\cal H}_\Gamma[\alpha r,\beta r]=0\), with the same ordinary mean and strict bound. The construction below first uses \(\beta k-\alpha\tau\ne0\) at \(k=\tau=1\). A small change of reference curvature treats \(\alpha=\beta\). These are families for each chosen test separately. The sign \(h_F<0\) and the obstruction apply at finite \(W\).

### A real algebraic helical control

Use the seven real coordinates, the analytic zero-pitch shooting construction, and the field-period embedding proof in [endpoint_test.md](endpoint_test.md) and [closed_axes.md](closed_axes.md). Set \(k=\tau=1,\ q=1/32+i/4,\ p=1/16,\ q_1=2iq,\ J=0\), hence \(w=3/2,\ h_F=-191/256\). Write \(a=\omega_F,\ g=\omega_G\). For these two real parameters, \(h_{FF},\ell_{FF}\) are chosen by stationarity and \(\ell_{FG},\ell_{GG}\) by requiring the simple eigenpair \(\pm i\sigma\), with \(\sigma=\sqrt2\), as in the previous shooting proof. At the control used here the two resonant-profile equations are nonsingular and all remaining eigenvalues have nonzero real part.

Use harmonics in \(\cos(\sigma s),\sin(\sigma s)\), equivalently the second basis vector divided by \(\sigma\) in the checker. Normalize \(\delta k=\cos(\sigma s)\). The following exact properties are needed.

* The two real first-harmonic coefficients of \(\delta\Xi_4\) are both zero at the control. Their Jacobian in \(a,g\), with the two resonant profiles adjusted, is nonsingular.
* \(\delta\tau\) has a nonzero sine component. In particular \(\delta k,\delta\tau\) are independent as real first harmonics.
* Since \(\partial_J\Xi_4\ne0\), the value of the level-four quadratic at the equilibrium strictly exceeds its minimum.
* With the lower equations enforced, the second positive harmonic of the last residual has nonzero coefficient of the squared branch amplitude.

Here are the certificate and its field of definition. The two mode coefficients are rational functions of \(a,g\) computed from the exact seven-by-seven derivative, reconstructing the eigenvector by the level-two equations. Their two numerators have bidegrees \((6,6)\) and no common factor. The last subresultant in \(g\) has a simple irreducible factor \(m(a)\) of degree ten. Take its unique real root in \((136/35,35/9)\). The penultimate subresultant is linear in \(g\) and defines a real \(g\) there. The checker substitutes this value in both mode numerators in \(\mathbb Q[a]/(m)\) and verifies zero exactly. The integer polynomial and the computation are in [mean_witness.txt](mean_witness.txt) and [mean_witness.py](mean_witness.py).

To certify nonvanishing, reduce this specified algebraic number using \(p=65521,\ a=10177,\ g=56767\pmod p\). In the output the two profile and mode Jacobians, the complementary characteristic polynomial at zero, the resultant excluding further imaginary roots, the sine bending coefficient, and the quadratic derivative all have nonzero residues. All denominators used by the test are checked. After the subresultant substitution, any rational-coefficient numerator vanishing at the real root would be divisible by the primitive irreducible \(m\) and would vanish at this good reduction as well. The *existence* of the common real zero was established in characteristic zero. The modular calculation supplies nonvanishing witnesses only.

For the last check [second_harmonic.py](second_harmonic.py) starts again with the four **unreduced** Bishop polynomials. At the same algebraic parameters retain a positive harmonic \(y\) with \(y'=i\sigma y\), modulo \(y^3\). Use \(k=1+y+k_2y^2\), \(p=1/16+p_1y+p_2y^2\) and level two to reconstruct \(\tau,q\) and all aligned \(Q\)-derivatives. All four original residuals vanish through the first harmonic. At the second harmonic the two equations \(\mathcal C_3=w_{11}=0\) have a unique \((k_2,p_2)\), with determinant reducing to \(22431\). Then \(e_{03}\) reduces to \(783\ne0\) and \(e_{12}\) to \(2349\). The computation is the reduction of rational operations. A vanishing characteristic-zero complex harmonic would have vanishing real and imaginary algebraic coefficients and thus zero residue. Using the positive exponential with coefficient one rescales the actual real mode's second harmonic by a nonzero factor. The negative exponential contributes only to the constant and negative harmonics at this order. Variations of the profile constants along the branch and of \(h_{FFF}\) add constant or first harmonics at this order. Therefore the detected second harmonic persists on the nonlinear branch.

### Two conjugacy invariants of a cell

For a cell with end motion \((R,D)\) near a helical turn, let \(\omega=\log R\) denote its rotation vector and put
\[
 J_1=\tfrac12|\omega|^2,\qquad J_2=\omega\cdot D .
\]
These two scalars are analytic at the pure translation. They are independent of the spatial origin and of conjugation by any proper rigid motion. They are invariant under inversion of the motion. On a zero-pitch cell with nonzero angle \(2\pi/N\), the linearized full endpoint after repeating a perturbation on the \(N\) cells is zero if and only if \(\delta J_1=\delta J_2=0\). Indeed a nearby screw motion has rotation angle \(\theta\), unit axis \(e\), and displacement \((I-R)c+d e\) with \(c\perp e\). Its \(N\)-th power has angle \(N\theta\) and displacement \((I-R^N)c+Nd e\). At \(R^N=I,\ d=0\) its first variation vanishes exactly when \(\delta\theta=\delta d=0\), and \(J_1=\theta^2/2,\ J_2=\theta d\) locally.

We need the two Hessians on first-harmonic variations of the controls at the reference helix. Write \(P=2\pi/\sigma,\ t_0=\tau/\sigma,\ n_0=k/\sigma\) (the last two are scalars). For a variation \(v=(\delta k,\delta\tau)\), set
\[
 A_v=(\tau\delta\tau+k\delta k)/\sigma,\qquad
 B_v=(k\delta\tau-\tau\delta k)/\sigma .
\]
Regard a first harmonic as its vector of cosine and sine coefficients, with their ordinary Euclidean dot product. For a second variation \(w\) of the controls define \(A_w,B_w\) the same way. At fixed cell length the Hessians are
\[
\begin{split}
D^2J_1(v,w)&=(P^2/4)B_v\cdot B_w,\\
D^2J_2(v,w)&=\frac{P^2}{8\sigma}
 \left[t_0 B_v\cdot B_w-2n_0(A_v\cdot B_w+A_w\cdot B_v)\right].
\end{split}\tag{1}
\]

Here is a derivation. Use the right-handed spatial basis \(e_\perp,n(0),e_D\) of the helical calculation. The tangent is \(t_0e_D+n_0 e_s\), where \(e_s=e_\perp\cos(\sigma s)+n(0)\sin(\sigma s)\). The spatial variation of the angular generator is \(h_v=A_v(s)e_D+B_v(s)e_s\). It suffices to take two cosine modes. Shifting their common phase conjugates the endpoint. Simultaneously replacing \(s\) by \(-s\) in the two intrinsic profiles conjugates the inverse endpoint (reverse arclength and rotate the initial Frenet frame by a half-turn about the normal). Both \(J_i\) are invariant under these operations, so the sine-sine coefficient equals the cosine-cosine coefficient and both mixed coefficients vanish.

For cosine amplitudes denoted by the same letters,
\[
 \omega_v=P B_v e_\perp/2,\qquad
 e_\perp\cdot D_v=P\{B_v t_0/(4\sigma)-A_v n_0/(2\sigma)\}.
\]
The second formula integrates \((\int_0^s h_v)\times T(s)\). Factoring the perturbed frame as a left factor times the reference frame, that factor solves \(U'=U\widehat h\). Thus the mixed second term in its logarithm is the integral over \(r<s\) of \((h_v(r)\times h_w(s)+h_w(r)\times h_v(s))/2\). Its \(e_D\) component is \(-P B_v B_w/(8\sigma)\), since \(\int_0^{2\pi}dy\int_0^y dx\,\cos x\cos y\sin(y-x)=-\pi/4\). Substitution into the two derivatives of \(J_i\), using \(D=P t_0 e_D\), proves (1).

### Imposing the ordinary mean

Use the analytic zero-pitch periodic cells in [endpoint_test.md](endpoint_test.md), now carrying \((a,g)\) as two external parameters. The two adjustable profiles still solve the periodic return equations after dividing by the amplitude \(\epsilon\). The full-rank two-parameter crossing and the simple pair with hyperbolic complement were just certified. The helical state \(k,\tau,q\) is fixed as \(a,g\) vary. At fixed \((a,g)\) the first-order changing state is the mean-zero resonant mode \(v\), and the first derivative of the period is zero. Indeed the first angular increment has axial component \(\int A_v+\sigma\,\delta P=\sigma\,\delta P\), which vanishes by the pitch equation.

Set \(h_{FFF}\) equal to the cell mean of \(\Xi_4\). For each cell family let \(f\) be the first harmonic of \(\delta\Xi_4\) with constants fixed, viewed as a real two-vector depending on \(a,g\). In a fixed-period parametrization \(r=\epsilon f(s)+O(\epsilon^2)\) and every Taylor coefficient of \(r\) has zero mean. On that cell consider the derivatives of \(J_1,J_2\) under the auxiliary control variation \(w_\epsilon=(\alpha r,\beta r)\), holding its length fixed. Both derivatives vanish to second order in the sense \(O(\epsilon^2)\). Their coefficients of \(\epsilon^2\) are exactly (1) with \(w=(\alpha f,\beta f)\). To check the order, \(DJ_1=0\) at the helical endpoint. There \(DJ_2(w)=P t_0\int A_w\), which kills any mean-zero residual, including the order-two part. The period has no linear change. Taylor expansion of the two analytic endpoint invariants now gives the assertion.

With \(B_w=((k\beta-\tau\alpha)/\sigma) f\ne 0\) as a linear map of \(f\), the two coefficient functionals on \(f\) span \(A_v\cdot f,\ B_v\cdot f\), by (1) and \(n_0>0\). The vectors \(A_v,B_v\) are independent because \(\delta k,\delta\tau\) are independent first harmonics. At the certified control \(f=0\) and its Jacobian in \(a,g\) is invertible. Therefore after dividing both analytic moment equations by \(\epsilon^2\), their Jacobian in \(a,g\) is invertible. Solve them exactly by the implicit function theorem. The cell angle still has nonzero first derivative, since \(B_v\ne0\), so choose \(\epsilon\) to give angle \(2\pi/N\) for each sufficiently large \(N\). The two vanishing conjugacy-invariant derivatives give the six zero endpoint rows. The arclength cell mean equals the full-axis mean.

Strict square slack at the limiting helix persists by uniform one-cell continuity and \(h_{FFF}=\langle\Xi_4\rangle\). The proven second-harmonic obstruction gives \(\Xi_4\ne h_{FFF}\) somewhere for every sufficiently large \(N\). The azimuthal argument and harmonic-potential Cauchy data in [closed_axes.md](closed_axes.md) apply. For the exceptional assignment \(k\beta=\tau\alpha\), vary the reference \(k\) slightly. The invertible Jacobians continue both the spectral resonance and the common zero of the two mode coefficients. The sine component, the second harmonic, and the positive gap persist by continuity. This proves the theorem for each specified assignment.

The spatial symmetry group of these axes is exactly cyclic of order \(N\). Torsion is strictly positive on the branch, excluding orientation-reversing ambient isometries since they reverse its sign. Any proper isometry reversing arclength would fix an axis point about which both curvature and torsion were even. Their derivatives would vanish there together. After division by \(\epsilon\) the two derivatives tend uniformly on the normalized cell to independent first harmonics, which never vanish together. Finally, an arclength shift preserving curvature must be a multiple of the cell period because its first cell Fourier coefficient is nonzero. A proper rigid motion fixing the curve pointwise fixes three noncollinear points and is the identity. Thus these examples have field-period symmetry with no reversing half-turn.

### Pairings against the six Killing fields along the principal normal

A second interpretation of the proposed six tests also admits counterexamples with the ordinary mean and the strict bound. In place of item 3, impose
\[
 \int_\Gamma r\,\xi(\gamma)\cdot n\,ds=0
 \quad\hbox{for all six Euclidean Killing fields }\xi .
\]
For every such field, \((\xi(\gamma)\cdot T)'=\kappa\,\xi(\gamma)\cdot n\). Integrating by parts converts the six pairings exactly into \(D{\cal H}_\Gamma[0,-(r/\kappa)']=0\). The inserted scalar has zero mean at every amplitude. Its first harmonic at first order is \(-f'/k\), an invertible real change of the two harmonic amplitudes at the reference helix. Consequently the two divided moment equations in the preceding proof still have invertible parameter Jacobian. Solving those equations yields a family satisfying these six normal tests. The second harmonic of the residual persists. No simultaneous tuning of this second set and the first six rows is claimed.
