# The dimension bound for a constant level-five profile

**Theorem (D3).** Fix the complex lower constants and \(w_0\ne0\). In the fixed-\(w_0\) frame quotient \(tcd\ne0\), let \(S\) be an irreducible \(D\)-invariant subvariety on which \(\Phi\) is constant and \(t\) varies. Then \(\dim S\le3\).

**Degree bound (V).** For arbitrary fixed complex lower **and upper** constants, the generic affine position fibre of the eight fixed-profile rows through derivative order two has length at most \(23\), or \(21\) if \(\omega_F=4\). This bounds \([\mathbb C(S):\mathbb C(t,c,d)]\) for any such \(S\) dominant over the positions. Section 3 gives the velocity field and the complete reduced boundary (VI).

The calculations below are exact in characteristic zero. The two raw inputs are the level-three polynomial and the level-four and level-five Bishop rows. The identification of the level-four output and the fixed-profile correspondence are the accepted statements of M126 and X73. In particular, on evaluating the rational functions \(\Phi\) at the generic point of \(S\), the seven level-five residuals vanish at the resulting profile values. This follows by restricting the rational row identities from the cubic-recovery open set wherever \(\Phi\) is defined. Equivalently, one can impose the eight fixed polynomial rows directly on \(S\) throughout \(tcd\ne0\). Invariance gives their derivatives with the profiles held constant. [Raw C3](../X64/lane/polys/C3.txt) · [Raw L4/L5](../X73/brief/res_L45.json) · [M126, Proposition 7.1](../M126/lane/result.md) · [X73, compatibility lemma](../X73/fibers.md)

## 1. Recovering the field from two rows

Write \(k=K\bar K=1/t\), \(a=g/K\), \(b=\bar g/\bar K=a+\delta t\), with \(\delta=w_0/(2i)\). The positions are \(t,c=\bar KQ/K,d=K\bar Q/\bar K\), so \(q=cd=Q\bar Q\). Use the frame-invariant Bishop jets

\[
r_j=Q^{(j)}/Q,\qquad s_j=\bar Q^{(j)}/\bar Q,\qquad
u=r_1,\quad v=s_1,\quad \eta=(r_2-s_2)/2=iJ/q .
\]

They satisfy \(r_{j+1}=(D+u)r_j\) and \(s_{j+1}=(D+v)s_j\). Level two gives \(DK/K=a-2c\), \(D\bar K/\bar K=b-2d\), and hence

\[
\begin{aligned}
Dt/t&=2(c+d-a)-\delta t,& Da&=h_F-a^2-2\delta tc,\\
Dc/c&=u+\sigma,& Dd/d&=v-\sigma,\qquad
\sigma=\delta t+2(c-d).
\end{aligned} \tag{1}
\]

For a raw row of frame charge \(m\), divide by \(K^m\) and evaluate at \(K=1\). The resulting dictionary has \(\bar K=t^{-1}\), \(g=a\), \(\bar g=b/t\), \(Q_j=tc\,r_j\), \(\bar Q_j=(d/t)s_j\). Inverse frame variables take the reciprocal values. Divide each \(W\) row by its common \(i\). The code checks the charge of every monomial before collecting terms. For subsequent physical derivatives of a normalized row \(f\), the operator is \(D+m(a-2c)\), since the physical row was \(K^m f\).

Put \(A=(r_2+s_2)/2\). The coefficients of \(r_2,s_2\) in \(\mathcal C_3\) are both \(8cd/t\), with no other occurrence of either jet. Thus

\[
 A=-\frac{t}{16cd}\,\mathcal C_3\big|_{r_2=s_2=0},\qquad
 Du=A+\eta-u^2,\quad Dv=A-\eta-v^2 .
\]

In \(W_{11}/i\), the coefficients of \(r_3,s_3\) are \(16cd,-16cd\). Substitute \(r_3=DA+D\eta+u r_2\), \(s_3=DA-D\eta+v s_2\). The \(DA\) terms cancel and the pivot for \(D\eta\) is \(32cd\). This solves the seven-coordinate field using only units on the stated torus. Substitution gives zero in both original rows. M126's normalized \(H_{03}\) is \((\Xi_4-h_{FFF})/6\) on this field, since \(\bar K^3H_{03}=k^3(\Xi_4-h_{FFF})/6\) before choosing the section. Its multiple \(6H_{03}\) in the section represents a charge-zero scalar. From the same proposition, or by substituting \(r_j,s_j\) through \(j=4\), the coefficient of \(\eta^2\) in \(\Xi_4\) is exactly \(-16cdt^2\). [Field derivation](raw.py) · [Pivot and support checks](raw.txt) · [Full symbolic comparison](crosscheck.txt)

## 2. The exact generators and their two degrees

Take the eight outputs \(6H_{03}, W_{12}/i,W_{21}/i,H_{04},H_{13},H_{22},H_{31},H_{40}\). The last seven are level five. Take orders \(j=0,1,2\) of **each** output, giving 24 generators. For the last seven use the charged derivative above and for \(6H_{03}\) use \(D\). These are necessary equations on \(S\). They also generate the same homogeneous ideal as ordinary derivatives of the corresponding quotient rows. Indeed, writing \(p=m(a-2c)\), the first two charged derivatives are \(Df+pf\) and \(D^2f+2pDf+(Dp+p^2)f\). This is a unitriangular change. The degrees below bound the multipliers by one and two, so homogenizing each multiplier to that bound gives the same change at \(h=0\).

Use two Laurent degrees. For the velocity degree give \(a,u,v\) degree one and \(\eta\) degree two, with positions of degree zero. For the state degree also give \(t,c,d\) degree one, so their inverses have degree minus one. Both degrees assign zero to all profiles and \(\delta\). In each grading every monomial in \(Dx\) has degree at most \(\deg x+1\) for each state coordinate \(x\), verified on the universal field before any constants are assigned. The inverse rule \(D(x^{-1})=-x^{-2}Dx\) gives the same inequality in the Laurent ring. Thus each differentiation raises the bound by one. Each \(r_j,s_j\) has bound \(j\) by its recurrence, and its nominal degree-\(j\) part uses only the degree-raising part of the field. Multiplication by the connection \(m(a-2c)\) obeys both bounds as well.

The table gives bounds at order zero, obtained from **all** raw terms with these independent jet degrees. At order \(j\) the bounds are \(d+j,b+j\) in the respective columns. All state-degree-\(b\) terms in the raw rows and all state-leading field coefficients are free of profile constants. The code checks this with the lower and upper constants present as indeterminates. [Universal support audit](raw.txt)

| Output | Physical charge used for its derivatives | Velocity degree \(d\) | State degree \(b\) |
|---|---:|---:|---:|
| \(\Xi_4-h_{FFF}=6H_{03}\) in the section | 0 | 4 | 8 |
| \(W_{12}/i\) | 1 | 5 | 8 |
| \(W_{21}/i\) | −1 | 5 | 7 |
| \(H_{04}\) | 4 | 6 | 11 |
| \(H_{13}\) | 2 | 6 | 10 |
| \(H_{22}\) | 0 | 6 | 9 |
| \(H_{31}\) | −2 | 6 | 8 |
| \(H_{40}\) | −4 | 6 | 7 |

The double cover in the question is \(iz^2=\eta\). Make the invertible \(\mathbb Q(i)\)-linear change \(z=(1-i)w\), so \(\eta=2w^2\). This gives a rational coefficient field and ordinary velocity degree on \(V=(a,u,v,w)\). The derivations always act **before** this substitution. For profiles \(\lambda\) and positions \(P=(t,c,d)\), let \(F_{\ell j}(\lambda,P,V)\) be the resulting affine row and define

\[
 \widetilde F_{\ell j}(\lambda,P,V,h)
 =h^{d_\ell+j} F_{\ell j}(\lambda,P,V/h).
 \tag{2}
\]

This fixes the homogenization degree even where coefficients vanish. Write \(X_P\subset\mathbb P^4\) for the zero scheme of these 24 homogeneous forms. Its \(h=1\) chart is exactly the covered affine scheme of the rows. The projective closure of each affine component lies in \(X_P\). The eventual Hilbert function of the homogeneous quotient computes the Hilbert polynomial of this projective scheme.

## 3. The velocity boundary at every position

Let \(D_v\) be the derivation of velocity degree \(+1\) from the field in section 1. With \(s=u+v\) and \(G=(\omega_F-4)/(16tcd)\), the full formulas are

\[
\begin{aligned}
D_vt&=-2at,& D_vc&=cu,& D_vd&=dv,&D_va&=-a^2,\\
D_vu&=Ga^2-as/4+\eta-us,&
D_vv&=Ga^2-as/4-\eta-vs,\\
D_v\eta&=5a^2(v-u)/4+5a\eta/2-\eta s,&
D_vG&=(2a-s)G .
\end{aligned}\tag{3}
\]

The first seven identities are polynomial coefficient comparisons in the universal field. The last uses the first three and constancy of \(\omega_F\). In particular position differentiation contributes even when evaluating a fibre at one position. [Extraction and checks](raw.py) · [Transcript](raw.txt)

To construct \(X_P\cap\{h=0\}\), take the nominal velocity parts from (2). In the jet recurrence use \(D_v\). After \(\omega_F=4+16tcdG\), collect the terms of each row by position monomial and all remaining profiles. There is exactly one position monomial \(U=t^\nu cd\) per row, with \(\nu=2,1,0,3,2,1,0,-1\) in table order, and the remaining factor \(f\) lies in \(\mathbb Q[a,u,v,\eta,G]\). Its charged derivative divided by the same unit is

\[
 f\longmapsto D_v f+\bigl(s-2\nu a+ma\bigr)f .
\tag{4}
\]

Use (4) twice. This computes the actual 24 nominal velocity forms on the whole homogeneous space. The only units removed are position monomials and numerical constants. [Global construction](boundary.py) · [Position factors and exact results](boundary.txt)

**The plane \(a=0\).** Here the first equation divided by \(t^2cd\) equals \(16(us-\eta)(\eta+vs)\). Substitution of each root into all eight order-zero forms gives zero. The ideals \((a,\eta-us)\) and \((a,\eta+vs)\) are preserved by (3), as direct differentiation of both generators verifies. Equation (4) therefore vanishes on both loci at every derivative order. After \(\eta=2w^2\) the plane section consists of the two conics

\[
 2w^2=u(u+v),\qquad 2w^2=-v(u+v).
\tag{5}
\]

Both are smooth by their gradients and their equations are relatively prime. Each row restricted to the plane is divisible by both equations and hence by their product. The first row supplies that very product up to a unit. In particular the plane quartic is a closed subscheme of every boundary. Its Hilbert polynomial is \(4n-2\), from the difference between the degree-\(n\) and degree-\((n-4)\) pieces of a polynomial ring in three variables. The conics are also generically reduced in the whole \(h=0\) scheme for every \(G\). At \(u=1,v=2\) on the two respective branches, the determinant of the \(a,\eta\) derivatives of the first row and its first prolongation, both divided by \(t^2cd\), is \(-124416\) or \(497664\). These give two independent normals in the smooth ambient cone, and the cover is étale at both points. [Normal minors](boundary.txt)

**The chart \(a\ne0\).** Set \(a=1\) by weighted homogeneity, so the chart variables are \(U_1=u/a,V_1=v/a,E=\eta/a^2\). In the polynomial ring \(\mathbb Q[U_1,V_1,E,G]\), where \(G\) is a variable, the eight order-zero forms generate exactly

\[
 3(U_1+V_1)-4G,\qquad 2E-(U_1-V_1),\qquad U_1V_1 .
\tag{6}
\]

The certificate checks both ideal inclusions by zero remainders. The printed basis is \(3V_1+3E-2G,\ 3U_1-3E-2G,\ 9E^2-4G^2\). For tangency take the homogeneous forms \(3s-4aG,\ 2\eta-a(u-v),\ uv\), apply (3), then set \(a=1\). All three remainders are zero modulo (6). On dividing a homogeneous form of degree \(e\) by \(a^e\), the normalized derivative \(D_v/a\) adds a multiple of the original form. Thus the whole chart ideal persists through every prolongation. This argument over the polynomial parameter ring gives the same ideal after each base change \(G\mapsto G_0\). [Ideal equalities and tangency](boundary.txt)

Put \(Y=4G/3=(\omega_F-4)/(12tcd)\). The two directions \((U_1,V_1,E)\) are \((Y,0,Y/2)\) and \((0,Y,-Y/2)\). Writing \(Z=U_1-V_1\), (6) gives \(Z^2=Y^2,\ 2E=Z,\ U_1+V_1=Y\), a free rank-two algebra over the \(G\)-line. The monic cover \(2(w/a)^2=E\) doubles the rank. For \(Y\ne0\) this gives four distinct ordinary projective points. For \(Y=0\) the isolated local algebra is \(\mathbb C[w/a]/((w/a)^4)\). Together with (5) this exhausts the reduced boundary at all positions.

**Boundary Hilbert polynomials.** Compute the standard basis of the 24 forms from (4), after \(\eta=2w^2\), in the ordinary ring on \(a,u,v,w\). For each basis, a separate integer calculation counts standard monomials from its leading exponents. It groups powers of the last variable in intervals on which the forbidden monomials in the other variables are constant, then recurses. The resulting series agrees with Singular in each case. The following lists are the coefficients of the reduced numerator over \((1-s)^2\), in ascending order. For numerator \(A(s)\), the eventual polynomial is \(A(1)n+A(1)-A'(1)\). [Boundary bases and numerators](boundary.txt) · [Integer Hilbert calculation](hilbert.py)

| Coefficient field | Numerator coefficients | \(P_{X_P\cap\{h=0\}}(n)\) |
|---|---|---|
| \(\mathbb Q(G)\) | \(1,2,3,4,4,1,-6,-9,0,4\) | \(4n+26\) |
| \(\mathbb Q\), \(G=0\) | \(1,2,3,4,4,1,-6,-7,0,2\) | \(4n+30\) |

For fixed \(\omega_F\ne4\) the element \(G\) in \(\mathbb C(t,c,d)\) is transcendental over \(\mathbb Q\), so the generic position boundary is obtained by field extension from the first row. For \(\omega_F=4\) it is obtained from the second row. This covers every fixed profile at the generic position.

## 4. The state limit and the generic affine length

Use spatial dilation to set \(\delta=1\). It multiplies \(\delta\) by the cube of the dilation factor, preserves \(\omega_F\), and is invertible on the state and profiles. Set \(P=T(1,3,5)\) and in (2) replace \(V\) by \(TV\), keeping \(h\) fixed. Divide each form by \(T^{b_\ell+j}\). Each resulting coefficient is polynomial in \(T^{-1}\) by the state bound and the torus-unit denominators. More explicitly, a term with position exponents \(\alpha\) and velocity exponents \(\beta\) contributes a constant times \(T^{\sum\alpha+\sum\beta-b_\ell-j}V^\beta h^{d_\ell+j-\sum\beta}\). All profiles have degree zero. Evaluation at \(T^{-1}=0\) takes exactly the nominal state part, still homogenized to \(d_\ell+j\). This defines a single special scheme independent of the fixed profiles. [Dilation](../X73/curvature_ends.md) · [Universal bounds](raw.txt)

To compute it, integrate the state-leading seven-coordinate field as ordinary Taylor series over \(\mathbb Q[a,u,v,w]\) at positions \((1,3,5)\) and initial \(\eta=2w^2\). The largest needed jet is 6. Its order-two coefficient uses \(u,v\) through order \(7=2+6-1\), since \(r_6=(D+u)^5u\) and \(s_6=(D+v)^5v\). The program retains precisely that many orders. Evaluate the state-leading raw rows on these jets. For charged outputs multiply by the order-two series of \(K^m\) with \(K(0)=1\), so the coefficients multiplied by \(j!\) are physical derivatives. This constructs the specialization of (2) by the product rule and the two degree bounds. The exact standard basis over \(\mathbb Q\) gives 136 minimal leading monomials for the full homogeneous ideal, and the integer count gives the reduced numerator

\[
 (1,3,6,10,14,15,9,-7,-36,-75,-1,56,9).
\]

Its sum is \(4\) and the sum of its coefficients weighted by \(1-j\) is \(72\). Thus the special projective Hilbert polynomial is **\(4n+72\)** already over \(\mathbb Q\), hence over \(\mathbb Q(i)\). The same basis reduces \(h^{10}\) to zero and gives a nonzero remainder for \(h^9\). In particular the special scheme has empty affine chart. A point of a generic fibre can specialize into this boundary. [Exact generator](top.py) · [Basis exponents and transcript](top.txt)

Fix any profile vector. In degree \(n\), form the matrix of all monomial multiples of the homogenized generators of degree \(n\). Base restriction to the \(T\)-line can only decrease matrix rank. Scaling \(V\) and dividing rows by the indicated powers of \(T\) preserves rank over \(\mathbb C(T)\). A nonzero minor at \(T^{-1}=0\) stays nonzero over \(\mathbb C(T)\). Consequently the graded quotient dimension at the generic point of the position torus is at most the special one for each \(n\), and eventually at most \(4n+72\).

Over the algebraic closure of the generic position field, (5) already accounts for degree four in dimension one. A higher-dimensional affine component would give Hilbert polynomial of higher degree. An affine curve would give an additional projective curve distinct from both conics, adding positive degree to the linear coefficient. This follows also from the Hilbert polynomial of their union, since distinct projective curves meet in dimension zero. The covered affine fibre is therefore finite.

Let \(N\) be the length in the original \(\eta\) coordinates. The affine cover is free of rank two, with basis \(1,w\), so its length is \(2N\), including ramification and nilpotents. Its finite support is closed in the projective scheme as well as open on \(h=1\). Its full local schemes and the closed scheme at \(h=0\) are disjoint subschemes of \(X_P\). Add their Hilbert polynomials to get

\[
 2N+P_{X_P\cap\{h=0\}}(n)\ \le\ 4n+72 \qquad(n\gg0).
\]

The two boundary polynomials give \(N\le23\) and \(N\le21\), respectively. For a dominant irreducible \(S\), the field \(\mathbb C(S)\) is a residue field of the finite affine fibre algebra, so \([\mathbb C(S):\mathbb C(t,c,d)]\le N\). In particular its dimension is three. The same degree bound applies to each ramification index over a divisorial valuation of the position field by the valuation degree inequality.

## 5. Position images of smaller dimension

Let \(B\) be the closure of the position image, \(K_B=\mathbb C(B)\), and \(b_0=\dim B\). At the generic smooth point the velocities \(Dt,Dc,Dd\) lie in \(T_B\) after field extension to \(\mathbb C(S)\). Indeed differentiating every position relation gives its tangent equation, since \(D\) preserves \(S\). By (1), these velocities and \(a,u,v\) are related by an invertible affine map over \(K_B\). The fixed \(\Xi_4\) equation with leading coefficient \(-16cdt^2\) makes \(\eta\) algebraic over them. It follows that

\[
 \operatorname{trdeg}_{K_B}\mathbb C(S)\le b_0,\qquad \dim S\le2b_0.
\]

When \(b_0\le1\) this suffices. When \(b_0=2\), a fourfold would give equality. The affine velocity image of its generic fibre is then dense in the whole affine plane corresponding to \(T_B\).

Extend \(K_B\) to an algebraic closure and take the projective closure of the covered generic fibre of \(S\). It maps to \(\mathbb P^3_{a,u,v,h}\) by forgetting \(w\). The only possible projection centre is \(a=u=v=h=0\), excluded by (5) with \(w\ne0\). The image is closed by properness and contains the projective closure of the affine velocity plane. In particular every point of its line at infinity is the image of a point with \(h=0\). Since \(t\) varies, \(dt\ne0\) in \(\Omega^1_{K_B/\mathbb C}\) in characteristic zero. By (1) the linear part of \(a\) on \(T_B\) is \(-dt/(2t)\). Thus infinitely many points on that line have \(a\ne0\). Equation (6) provides at most two images there. This contradiction excludes the fourfold. A separate proof using only level four on a position surface gives the ray, spin and cylinder calculations. [Hand proof](surface.md)

For \(b_0=3\), section 4 gives finiteness at the generic position. These cases exhaust the possibilities and prove (D3).
