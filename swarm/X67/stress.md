# What the Maxwell force and torque measure on the near-axis tube

Let \(\chi\) increase along the normalized core, with period \(L\) modulo its additive increment. Work in the actual coordinates \((\chi,F,G)\) of a Euclidean vacuum field with \(W_0\ne0\). By compactness and the transverse inverse function theorem they identify a sufficiently small closed-axis tube with a product, after taking \(\chi\bmod L\). Write \(H=H(\chi,F,G)\) and \(W=W(\chi,F,G)\) for the actual field. Let \(h,w\) be model profiles satisfying \(\partial_G(h/w)=-\partial_F(G/w)\). For \(h_F<0\), the level sets of \(d\psi=(h\,dF-G\,dG)/w\) give small closed contours \(C_\rho\) in the \((F,G)\)-plane, with \(|\psi|=\rho^2\) and \(\psi(1,0)=0\). Their preimages are embedded tori.

For any Euclidean Killing field \(\xi\), orient the torus by its outward normal. With a consistent choice of orientation on \(C_\rho\),
\[
 \frac12\int_{\Sigma_\rho} F\,\xi\cdot n\,dA
 =\int_0^L d\chi\oint_{C_\rho}
       \frac{B\cdot\xi}{W}\,(H-h)\,dF. \tag{1}
\]
Indeed the Maxwell stress \(B\otimes B-FI/2\) has zero divergence and its contraction with the skew part of the derivative of \(\xi\) is zero. This gives the surface integral of \((B\cdot\xi)(B\cdot n)\) on the right. The volume form is \(d\chi\wedge dF\wedge dG/W\) and \(B=(F,G,H)\). Its contraction with \(B\) on the torus is \(d\chi\wedge(H\,dF-G\,dG)/W\), and \(h\,dF-G\,dG=0\) along the contour. This proves (1), including the leakage when the torus is only a proposed QS surface.

**The coefficient that contains \(h_{FFF}\).** Suppose the regular quotient flow holds, including all the \(W\) equations of level four. In the invariant coordinates \(x=F-1,\ y=G\), the full residual is
\[
  H-h=\tfrac16(\Xi_4(\chi)-h_{FFF})x^3+O((|x|+|y|)^4). \tag{2}
\]
In the Bishop expansion this follows from \(e_{12}=3(\bar K/K)e_{03}\) and \(6e_{03}/K^3=\Xi_4-h_{FFF}\). The cubic residual is \((\Xi_4-h_{FFF})F_1^3/6\). Passing from \(F_1\) to \(F-1\), and from the axial \(s\) to \(\chi\), preserves this degree. Equation (2) also fixes the normalization of the residual used in the endpoint test. [M126, Proposition 7.1](../M126/lane/result.md)

In (1) the term of order \(\rho^4\) arising from (2) vanishes separately at every \(\chi\), because \(\oint_{C_\rho}x^3\,dF=0\). This holds for all six fields including the transverse torques. Integrating the remainder around the contour gives \(O(\rho^5)\). Analyticity of the contour integral in \(\rho^2\) improves this to \(O(\rho^6)\). For the last assertion, use planar Stokes and analytic Morse coordinates for \(\psi\), then integrate the analytic density on the round disk of radius \(\rho\). Odd total degrees integrate to zero. The embedded finite-\(W\) fields in [endpoint_test.md](endpoint_test.md) therefore obey all six stress balances through order \(\rho^4\) on these very tori while (2) is nonzero. The next coefficient can contain degree-four and degree-five transverse data. This calculation supplies no exclusion based on those coefficients.

**How the helical quotient is distinguished.** For a tube between a cut \(S\) and its translate \(S+D\), assume the field and its surface are translation-periodic and the side is a true flux surface. Let \(K_S=\int_S (B\otimes B-FI/2)n_S\,dA\) with \(n_S\) forward on the cut. The two end cap forces cancel. The signed sum of their torques about the same spatial origin is \(D\times K_S\). Hence the side pressure torque about that origin is \(2D\times K_S\) with the outward orientation. On the Killing helix take cuts normal to the core. Then \(K_S=(|S|/2) T+o(|S|)\) on shrinking cuts. The displacement \(D\) is along the screw axis and \(T\) is tilted to it. The lost transverse torque sees the displacement already at leading order. For a closed tube \(D=0\) this contribution vanishes for any tangent vacuum field. More generally, if a periodic developed tube has a pure translation period and all these leading torque moments vanish on every normal cut, \(D\) is parallel to every \(T(s)\), so positive curvature forces \(D=0\).

For a true QS germ the normalized QS current is \((B\cdot u)B-Fu/2=B-Fu/2\). In invariant coordinates it is \((F/2,G,h)\). Its flux across a cut \(\chi=\mathrm{const}\) is the integral of \(F\,dF\,dG/(2w)\), independent of the cut. Both \(u\) and \(B\) are tangent to the side, so its normal flux vanishes pointwise. These statements also hold on the helical quotient. Even for the relaxed data, defining \(u=\partial_\chi\) in \((\chi,F,G)\) gives \(B\cdot u=1\) and \(u\) tangent to the model tori. The *integrated* side flux of \(B-Fu/2\) is therefore the flux of the divergence-free \(B\), hence zero.

## Every finite list of radial force and torque coefficients

**Theorem.** Fix any sufficiently large \(N\) in the ordinary-mean, pure torsion witness of [mean_and_endpoint.md](mean_and_endpoint.md), and fix analytic profiles \(h,w\) with the jets there. For every finite \(M\), one can choose the higher multipoles of an actual analytic vacuum potential on that same closed axis so that all six magnetic-pressure force and torque integrals on \(\Sigma_\rho=\{|\psi(F,G)|=\rho^2\}\) vanish through order \(M\) in \(\rho\). The prescribed finite-\(W\) data, their endpoint and mean tests, and the nonconstant \(\Xi_4\) persist. This concerns the pressure moments as tests on the proposed QS tori. Their pointwise magnetic leakage is given by (1)–(2).

**Rank of the two surviving pressure moments.** Take an origin \(c\) on the cell rotation axis with unit direction \(e\). Write \(T_e=T\cdot e,\ m_T=((\gamma-c)\times T)\cdot e\). On one cell \(T_e\) and \(m_T\) are independent modulo constants for the stated family. To prove it, test arbitrary pure torsion perturbations \(f\) in the first cosine and sine modes, rescaling the phase to the actual cell period so each has zero mean. At amplitude \(\epsilon\) the map from these two modes to \((DJ_1[0,f],DJ_2[0,f])\) is \(\epsilon\) times an invertible matrix plus \(O(\epsilon^2)\). This is precisely formula (1) of the ordinary-mean proof with \(w=(0,f)\), using \(P'(0)=0\), the independent control phases, and smooth variation of the parameters. The derivative at the helix kills all zero-mean tests regardless of those parameters. At the selected angle \(2\pi/N\), the two invariant derivatives vanish exactly when the full repeated endpoint variation vanishes. By (2) of [endpoint_test.md](endpoint_test.md), the latter means \(\int f T_e=\int f m_T=0\), because the transverse vector components sum to zero over the cyclic rotations. This proves the independence claim.

Consequently the two weights
\[
 \kappa n\cdot e=T_e',\qquad
 \kappa ((\gamma-c)\times n)\cdot e=m_T'
\]
are linearly independent as periodic functions. Varying a real analytic cell-periodic scalar \(f(s)\) in their two weighted integrals therefore attains any pair of real values. For example, restrict \(f\) to their span and invert their positive Gram matrix.

**A new even harmonic changes just the needed coefficient.** In Frenet coordinates write \(\zeta=x+iy\) for normal displacement, and set \(\Phi=|\psi|\) with the fixed sign on the punctured elliptic disk. Its leading transverse term \(q_s(x,y)\) is positive definite. The limiting helix has a nonround ellipse because its Hessian eigenvalues have product \(-h_F=191/256\) and the absolute value of their sum is \(2|A|=2\). Nonroundness persists uniformly on the closed family. For an even \(m=2j\ge6\), keeping all lower multipoles fixed, change the potential at degree \(m\) by \(\Re(a_m(s)\bar\zeta^m)\). This is exactly the free harmonic part of the degree-\(m\) vacuum expansion. The changes of \(F,G\) start with
\[
 \delta F=O(|\zeta|^m),\qquad
 (\delta G)_{m-1}=2m\kappa\,\Re(a_m\bar\zeta^{m-1}).
\]
Indeed \(\delta B\) at degree \(m-1\) is the transverse gradient of the new harmonic, hence orthogonal to the axial \(B=T\). The leading change of \(G=B(F)\) is its contraction with \(\nabla F_1=2\kappa n\), since transport by \(B\) preserves the transverse order of \(\delta F\). Thus \(\delta\Phi\) first contributes at degree \(m\) by a fixed nonzero multiple of \(G_1\Re(a_m\bar\zeta^{m-1})\) at each \(s\), using \(\psi_G=-G/w(F,G)\).

The induced change in area of the normal section \(\{\Phi<\rho^2\}\) at order \(\rho^m\) can be **any** prescribed analytic cell-periodic \(f(s)\). Map the unit disk by an oriented real linear transformation \(L_s\) to \(\{q_s\le1\}\), using the positive matrix square root. In the radial coordinate \(\zeta=L_s(r e^{it})\) the new degree-\(m\) term changes the boundary radius at order \(\rho^{m-1}\) by \(-(\delta\Phi)_m(L_s e^{it})/2\). The area coefficient is therefore a nonzero scalar times its angular mean before the factor \(-1/2\). Write \(L_s e^{it}=A_s z+B_s z^{-1},\ z=e^{it}\), and \(G_1(L_s e^{it})=g_s z+\bar g_s z^{-1}\). Positive orientation and nonroundness give \(|A_s|>|B_s|>0\), and \(g_s\ne0\) since \(W_0\ne0\). The complex coefficient controlling that real mean, up to conjugation, is
\[
 \left\langle G_1(L_s e^{it})(L_s e^{it})^{2j-1}\right\rangle_t
 =\binom{2j-1}{j}(A_s B_s)^{j-1}(g_s B_s+\bar g_s A_s)\ne0 .
\]
Solving one nonzero real linear functional of the two real parts of \(a_m(s)\) realizes \(f\), analytically and periodically (multiply its representing vector by \(f\) divided by the vector's squared length).

Finally, by the divergence theorem the pressure moment is \(\int_{\{\Phi<\rho^2\}}\xi\cdot\nabla F\,dV\). Its integrand on the core is \(2\kappa\,\xi(\gamma)\cdot n\). Changes of the integrand start at order \(m-1\) in displacement and contribute only from order \(m+1\) after the two-dimensional integration. The volume factor in Frenet coordinates equals one on the axis. Hence the change at order \(\rho^m\) of the force and torque vectors is
\[
 2\int_0^L f(s)\,\kappa(s)\big(n(s),(\gamma(s)-c)\times n(s)\big)\,ds .
\]
The field-period symmetry leaves only their two axial components. The rank assertion allows both to be set to zero at each even \(m\ge6\). The first two even coefficients already vanish by (1)–(2), and all odd coefficients vanish by analytic disk integration. Induct to any prescribed finite order, keeping unspecified odd multipoles arbitrary and cell-periodic. The analytic Cauchy construction in [closed_axes.md](closed_axes.md) realizes each resulting **finite** prescription by an actual harmonic potential. No convergence of an infinite choice of multipoles is used.
