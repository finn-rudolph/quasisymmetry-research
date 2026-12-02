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

In (1) the term of order \(\rho^4\) arising from (2) vanishes separately at every \(\chi\), because \(\oint_{C_\rho}x^3\,dF=0\). This holds for all six fields including the transverse torques. In fact the six integrals are \(O(\rho^6)\): the leading term is an exact differential, the remainder is \(O(\rho^5)\) after integrating around the contour, and the contour integral is analytic in \(\rho^2\). For the last assertion, use planar Stokes and analytic Morse coordinates for \(\psi\), then integrate the analytic density on the round disk of radius \(\rho\). Odd total degrees integrate to zero. The embedded finite-\(W\) fields in [endpoint_test.md](endpoint_test.md) therefore obey all six stress balances through order \(\rho^4\) on these very tori while (2) is nonzero. The next coefficient can contain degree-four and degree-five transverse data. This calculation supplies no exclusion based on those coefficients.

**How the helical quotient is distinguished.** For a tube between a cut \(S\) and its translate \(S+D\), assume the field and its surface are translation-periodic and the side is a true flux surface. Let \(K_S=\int_S (B\otimes B-FI/2)n_S\,dA\) with \(n_S\) forward on the cut. The two end cap forces cancel. The signed sum of their torques about the same spatial origin is \(D\times K_S\). Hence the side pressure torque about that origin is \(2D\times K_S\) with the outward orientation. On the Killing helix take cuts normal to the core. Then \(K_S=(|S|/2) T+o(|S|)\) on shrinking cuts. The displacement \(D\) is along the screw axis and \(T\) is tilted to it. The lost transverse torque sees the displacement already at leading order. For a closed tube \(D=0\) this contribution vanishes for any tangent vacuum field. More generally, if a periodic developed tube has a pure translation period and all these leading torque moments vanish on every normal cut, \(D\) is parallel to every \(T(s)\); positive curvature forces \(D=0\).

For a true QS germ the normalized QS current is \((B\cdot u)B-Fu/2=B-Fu/2\). In invariant coordinates it is \((F/2,G,h)\). Its flux across a cut \(\chi=\mathrm{const}\) is the integral of \(F\,dF\,dG/(2w)\), independent of the cut. Both \(u\) and \(B\) are tangent to the side, so its side traction gives zero pointwise. These statements also hold on the helical quotient.
