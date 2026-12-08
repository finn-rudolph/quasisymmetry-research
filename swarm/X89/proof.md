# The generic affine velocity fibre is empty

> Canonical text since round 18: `swarm/M165/n0.tex` (M165 REVIEW verdict 1, ACCEPTED (proved)). It proves the
> stronger statement for the nine \(h_{FFFF}\)-free rows \(0,\ldots,8\) (\(6H_{03},W_{12}/i,W_{21}/i\) at orders
> \(0,1,2\); M160 REVIEW verdict 1: lift 4 below is replaced by a 79-term lift in rows \(0\)-\(7\), and the upper bound
> moves to degree 10). This 24-row theorem is its Corollary 2. Graph: [fa81b4a3](../../knowledge/graph/fa81b4a3.md).

**Theorem.** Fix the thirteen complex profile constants and \(w_0\ne0\). At the generic point of the position torus the 24 equations of X88 have empty affine zero scheme. Equivalently \(h\in\sqrt I\) for their nominal homogenizations on the cover \(\eta=2w^2\). This answers [866bc8b6](../../knowledge/graph/866bc8b6.md).

The proof removes the two boundary conics by five polynomial identities. This leaves three possible limits for an affine point. At two of them the entire available length is already present on the boundary. At the third, three of the equations define a quadratic algebra. A norm and two-by-two determinants in that algebra exclude the remaining points.

## 1. The family and the five identities

Use the accepted dilation to set \(\delta=1\). Number the rows \(0,\ldots,23\), grouping the orders \(0,1,2\) of each of \(6H_{03},W_{12}/i,W_{21}/i,H_{04},H_{13},H_{22},H_{31},H_{40}\) in that order. Use the ordinary derivatives for the first output and the charged derivatives for the others. Write \(d_i\) for the nominal velocity degree. Give \((a,u,v,\eta,h)\) weights \((1,1,1,2,1)\). Passing to \(2w^2=\eta\) recovers ordinary projective space. On each chart \(u=1,v=1,a=1\), the cover is free with basis \(1,w\). [Equations, degrees and boundary](../X88/proof.md)

Divide each row by \(t^{\nu_i}cd\), where \(\nu_i=2,1,0,3,2,1,0,-1\) for the eight respective outputs, including their derivatives. For the radial family put

\[
 (t,c,d)=(1,C,D)/z,\qquad
 (a_{\rm old},u_{\rm old},v_{\rm old},\eta_{\rm old})
       =(a/z,u/z,v/z,\eta/z^2).
\]

Keep \(h\) fixed and multiply the normalized row by \(z^{d_i}\). Denote the result by \(P_i\). Its coefficients are regular at \(z=0\) by the state-degree bound \(d_i+\nu_i+2\). Its \(h=0\) form is the normalized velocity boundary polynomial \(b_i(a,u,v,\eta,G)\), at \(G=(\omega_F-4)z^3/(16CD)\). Its \(z=0\) form is the profile-independent state limit. All these statements also hold at \(C,D\) variable and invertible.

Take the five homogeneous identities \(\sum_i A_i b_i=0\) in \(\mathbb Q[a,u,v,\eta,G]\) supplied with the proof. Their lists have 27, 28, 62, 75 and 79 terms. A list entry \((i,A,U,V,E,j,n)\) denotes multiplier \(n a^Au^Uv^V\eta^EG^j\) on row \(i\). Each list has constant \(d_i+A+U+V+2E\). Thus

\[
 L=\frac{1}{h}\sum_i A_i(a,u,v,\eta,G) P_i
\]

is a homogeneous polynomial throughout the family. At \(z=0\) its value is obtained with \(G=0\) and the state rows. Let \(\mathcal I=(P_i)\), and let \(\mathcal J\) also include these five \(L\)'s. We have \(\mathcal J\subseteq\mathcal I:h\), including the corresponding inclusion for the specialized generators. This is X78's relation-lifting construction. Direct polynomial multiplication checks the five supplied identities. [Five identities](lifts.json) · [Checker](lifts.py) · [Earlier construction](../X78/proj6_projective.md)

## 2. A closed fibre of length 42

We use either of the directions \((C_0,D_0)=(3,5),(2,3)\). The following calculations apply to both. Write \(J_0,I_0\) for the respective specialized generators at \(z=0,\ C=C_0,\ D=D_0\).

First take the weighted ring \(R=\mathbb Q[a,u,v,\eta,h]\). Degree 9 has 420 monomials. Multiples of the 29 generators of \(J_0\) have rank at least 399 in that degree. Next set \(a=-u-v\). In degrees 10 and 11 the multiples span the respective spaces of dimensions 161 and 203. The program clears integer denominators and computes a nonzero integer determinant of each indicated order. The same three sets of indices work at both directions. [Minor indices](state_minors.json) · [Integer arithmetic](state_ranks.py) · [Sizes and checksums](state_ranks.txt)

Consequently \((R/J_0)_9\) has dimension at most 21. The quotient by \(a+u+v\) vanishes in every degree from 10 onwards, by induction using the variable weights 1 and 2. Multiplication by \(a+u+v\) therefore surjects from degree \(n\) to \(n+1\) for \(n\ge9\). The double cover has graded pieces \((R/J_0)_n\oplus w(R/J_0)_{n-1}\). Its eventual Hilbert function is at most 42. Hence the corrected projective closed fibre is finite of length at most 42.

For the opposite inequality, work before the cover at

\[
 p_v:\ v=1,\ a=u=\eta=h=0,\qquad
 p_u:\ u=1,\ a=v=\eta=h=0,\qquad
 q:\ a=1,\ u=v=\eta=h=0.
\]

In the local coordinates of each chart let \(T_n=R_{\rm chart}/(I_0,\mathfrak m^{n+1})\), where \(\mathfrak m\) is the indicated point ideal. Ordinary total degree is used for this truncation. Exact ranks of monomial multiples give the following dimensions. The matrices have 70 columns for \(n=4\) and 126 for \(n=5\). [Local rank checks](state_ranks.txt)

| Centre | \(n\) | \(T_n\) | \(T_n/h\) | \(T_n/h^2\) | \(T_n/h^3\) |
|---|---:|---:|---:|---:|---:|
| \(p_v,p_u\) | 4 | 17 | 10 | 16 | 17 |
| \(q\) | 5 | 9 | 2 | 4 | 6 |

In all three cases the cyclic module \(hT_n\) has length 7. Multiplication by \(h\) maps the chart ring modulo \(J_0\) onto this module, since \(hJ_0\subseteq I_0\). Each quotient doubles in length on the free cover and is supported at the unique lift of its centre. The three lower bounds sum to 42. This proves that these are all the closed-fibre points, with corrected length 14 at each.

Here is the passage to the generic position that we use throughout. Fix the profile vector. For either direction take the complete local base

\[
 A=\mathbb C[[C-C_0,D-D_0,z]],\qquad K_A=\operatorname{Frac}A .
\]

The field \(K_A\) contains \(\mathbb C(t,c,d)\) through the radial substitution, with inverse rational expressions \(z=1/t,\ C=c/t,\ D=d/t\). It suffices to exclude affine geometric points after this field extension.

The corrected projective scheme \(Z=V(\mathcal J)\) over \(A\) is finite. Indeed its closed fibre is finite, properness gives an open neighbourhood of the closed point with zero-dimensional fibres, and a proper quasi-finite morphism is finite. Every open neighbourhood of the closed point of a local base is the whole base. The three idempotents of the finite closed-fibre algebra lift over the complete local ring. The three resulting summands have generic dimension at most 14 each by Nakayama's lemma. The residual scheme \(Y=V(\mathcal I:h)\) is closed in \(Z\). Its generic fibre is the desired colon scheme since field localization is flat. Every affine point of the original scheme belongs to \(Y\).

## 3. The two conic branches

The \(n=4\) row in the table holds at the generic position of **every** fixed profile. To see this, first take all positions and profiles as independent variables. In the chart \(v=1\) the coefficient of the linear \(\eta\) term of row 0 is a nonzero rational constant after position normalization. The same holds at \(u=1\). Solve this equation for \(\eta\) through order four by successive homogeneous degrees. The remaining local variables are \(a,h\) and the other slope. They have 35 monomials through degree four.

Multiply the other 23 rows by every monomial that can contribute through this degree, and row-reduce. Before adding any further equation, and upon adding \(h,h^2,h^3\), the ranks are respectively \(18,25,19,18\) in both charts. The arithmetic takes place in the rational function field of the positions and all profiles. For a polynomial coefficient implementation the two degree-one slope coordinates and \(\eta\) are multiplied by \((tcd)^4\), and \(h\) by \((tcd)^8\). These are invertible rescalings. The resulting echelon calculation verifies rank upper bounds under every profile specialization by vanishing of the larger minors. [Four-jet elimination](branch_rank.py) · [Both echelon calculations](verify.txt)

For the reverse ranks, apply the radial specialization of §2 to these truncated local rings. At \(z\ne0\), dehomogenizing in either slope chart multiplies \(h\) by a unit and preserves the maximal-ideal filtration. The ranks at the generic position are at least the closed-fibre ranks, for each fixed profile. These give precisely the dimensions \(17,10,16,17\) above.

We therefore have a length-14 quotient on the cover, supported at each of the two fixed sections of \(Y\) on the generic fibre. The sections belong to their respective summands of \(Z\). Indeed their generic points satisfy \(\mathcal J\), so their evaluation maps extend to the fixed sections over \(A\), and their reductions identify the summands. Each quotient exhausts its summand's upper bound. In particular neither summand has an affine point. At each section the images of \(h,h^2,h^3\) in the original local ring have lengths \(14,2,0\). For the latter two values use the surjection from the full \(h\)-image to the truncated \(h\)-image, now an isomorphism by equality of lengths.

## 4. The quadratic algebra at the third point

Work at \(a=1\) before the cover. Put \(x=u\). The completed algebra of rows \(0,3,6\) at \(q\) is free of rank two over \(A[[h]]\). In the basis \(1,x\) write

\[
 v=v_0+v_1x,\quad \eta=e_0+e_1x,\quad x^2=s_0+s_1x .
\]

At the closed point of the base with \(h=0\), the initial values are \(v=-x,\ \eta=x,\ x^2=0\). For a pivot row \(P\) at this base point, the three columns governing the change in the three pairs of coefficients are

\[
 P_v(x,-x,x),\quad P_\eta(x,-x,x),\quad P(x,-x,x)/x^2
       \pmod{x^2}.
\]

The last column follows by varying the right-hand side of \(x^2=s_0+s_1x\). The constant matrix for the three normalized rows is

\[
 \begin{pmatrix}45&0&-4\\-414&-18&-20\\396&-18&20\end{pmatrix},
 \qquad \det=-90720.
\]

Thus the full matrix is invertible over the dual numbers. For existence of the asserted algebra presentation, the upper left two-by-two minor first eliminates \(v,\eta\) by the formal implicit function theorem. The nonzero full determinant makes the remaining equation of order exactly two in \(x\) on the closed fibre. Weierstrass preparation gives the monic quadratic. The displayed three-column calculation then finds its coefficients and those of \(v,\eta\) uniquely, degree by degree.

At \(h=0\) the accepted boundary formula gives \(v=U-x,\ \eta=x-U/2,\ x^2=Ux\), with \(U=4G/3\). These solve the three pivot rows, so uniqueness identifies them with the restriction of the presentation. Every remaining row consequently has remainder \(h(A_i+B_i x)\), with \(A_i,B_i\in A[[h]]\). Since \(h\) is regular in the free quadratic algebra, the quotient defining \(Y\) in this completed chart is

\[
 V=A[[h]][x]/(x^2-s_1x-s_0,\ A_i+B_i x\ \text{for all remaining } i).
\]

Colon by \(h\) commutes with the flat completion of the ambient chart and with its free quadratic cover. The completed local quotient gives the corresponding finite summand, since a finite local factor over the complete base is already complete. We can compute its rank before adjoining \(w\).

Two scalar elements of the residual ideal will suffice.

\[
 F=A_1^2+s_1 A_1 B_1-s_0 B_1^2,\qquad
 D_{1j}=A_1B_j-A_jB_1 .
\]

The first is the norm of \(A_1+B_1x\). The second is \(B_j(A_1+B_1x)-B_1(A_j+B_jx)\). At either closed direction \(F(0,h)\) starts with a nonzero multiple of \(h^8\). In particular \(V\) is finite over \(A\), also directly by Weierstrass preparation. Its generic dimension is at most its dimension over \(\mathbb C((z))\) on the line \(C=C_0,D=D_0\). For this inequality localize \(A\) at \((C-C_0,D-D_0)\) and apply Nakayama. The presentation specializes to the same quadratic calculation on the line. This use of finite modules allows us to choose the direction separately for each fixed profile.

## 5. Two weights suffice on the line

Put \(g=\omega_F-4\), \(k=2\ell_{FG}+\omega_F\omega_G\). These are independent polynomial parameters after replacing \(\omega_F,\ell_{FG}\). The computations below use all other profiles as indeterminates, with the invertible substitution \(b=m_{FGG}+\omega_F\ell_{GG}\). For the printed coefficients the pivot and residual rows are multiplied by the common direction unit \(C_0D_0\).

For weights \((m,n)\) we substitute \(z=\epsilon^m,\ h=\epsilon^n H\) and read the lowest coefficient in \(\epsilon\). The checker keeps the input through weights 45 or 27, so division of a row by \(h\) leaves all coefficients through 40 or 24 respectively. Each of the six implicit series uses at most 63 or 75 bivariate monomials. At a new weight it corrects the six coefficients by the inverse of the matrix over the dual numbers, then substitutes them back into the three rows. No differentiation of truncated series is used. [Quadratic arithmetic](radial.py) · [Exact face checks and coefficients](collision_certificate.py) · [Transcript](collision_certificate.txt)

**When \(k\ne0\)** use \((C_0,D_0)=(3,5)\) and weights \((4,5)\). The initial coefficients of \(F,D_{12}\), of weights 40 and 35, are \(k^2 P(H^4/k)\) and \(H^3 k Q(H^4/k)\). Here \(P\) is quadratic with nonzero leading and constant coefficients, and \(Q\) is linear. They have no common root. In the normalization of the transcript,

\[
 P(\operatorname{root}Q)/P(0)
   =3579721133916709935803/2575906572970517190075 .
\]

Every point of the finite residual algebra over \(\overline{\mathbb C((z))}\) has \(h=0\) or a positive valuation \(r=\operatorname{ord}_z h\), since \(h\) is nilpotent at \(z=0\). For \(0<r<5/4\), the unique lowest term of \(F\) is the pure \(h^8\) term. For \(r>5/4\), or \(h=0\), it is the pure \(z^{10}\) term. These comparisons follow from the weight lower bound on every term and the two nonzero endpoints. Equality would give a common root of \(P,Q\) from the nonzero leading coefficient of \(h/z^{5/4}\). This exhausts the possibilities, so \(V\) has generic rank zero.

**When \(k=0\)** use weights \((2,3)\). Take

\[
 D_* =20D_{12}-9D_{14}+9D_{17}.
\]

At each direction the weight-24 coefficient of \(F\) is, up to a nonzero rational factor, \(P(H^2,g)\), quartic in its first variable. The weight-21 coefficient of \(D_*\) is, up to a nonzero rational factor, \(H Q(H^2,g)\), with \(Q\) cubic. All lower coefficients vanish. The combination cancels every remaining profile except \(g\) on this face. Both leading coefficients in \(H^2\) are nonzero constants.

Let \(E(g)=P(0,g)\operatorname{Res}_{y}(P(y,g),Q(y,g))\) at each direction. The two resultants have degree 12 in \(g\), calculated from quartic and cubic polynomials, hence by determinants of order seven. The exact endpoint and gcd checks are

| \((C_0,D_0)\) | \(P(0,g)/49\) |
|---|---|
| \((3,5)\) | \(g^2(43g+42)(47g-6)\) |
| \((2,3)\) | \(g^2(22g+15)(164g-15)\) |

\[
 \operatorname{monic\,gcd}(E_{3,5},E_{2,3})=g^2 .
\]

For every complex \(g\ne0\) choose a direction with \(E(g)\ne0\). With \(3/2\) in place of \(5/4\), the same valuation argument now uses the pure \(h^8\) and \(z^{12}\) terms of \(F\). At equality the leading coefficient squared would be a common root of \(P,Q\). Again \(V\) has rank zero.

**When \(g=k=0\)** there is a persistent boundary point of \(V\). Here \(x^2=0,\ v=-x,\ \eta=x\) on \(h=0\) at every position. The exact constant-in-\(x\) first-\(h\) coefficients give

\[
 A_i(z,0)=0\quad\text{for all }i,\qquad
 \partial_h s_0(z,0)=0 .
\]

For this identity one only needs the three columns above at \(x=0\) and the coefficient of \(h\) in each raw row at \(u=v=\eta=0\). Solve the three pivot equations for the first corrections to \(v_0,e_0,s_0\), then substitute in the 24 rows. The computation is polynomial after clearing the position unit and \((tcd)^{-4}\), with \(t,c,d\) independent. Passing to radial coordinates preserves the zero identities. This gives the section \(h=x=0\) over \(A\) and proves that every \(D_{1j}\) is divisible by \(h\) as a scalar series. [First-layer identity](axis_layer.py) · [Three solved coefficients](axis_layer.txt)

Take the first direction. At \(g=0\) the resultant of \(P,Q\) is nonzero and \(Q(0,0)=-5670\). Valuations \(0<r<3/2\) and \(r=3/2\) are excluded as above. For \(r>3/2\), an affine point must satisfy \(D_*/h=0\). The initial coefficient of this scalar is proportional to \(Q(H^2,0)\) at weight 18. Its pure \(z^9\) endpoint is nonzero and is the unique lowest term for \(r>3/2\).

It remains to count the residual length at \(h=0\) on this line. There \(D_*/h\) has nonzero value in \(\mathbb C((z))\), so \(D_*\) imposes \(h=0\) in the local residual algebra. The coefficient of \(z^3\) in \(B_1(z,0)\) is 18, independent of all remaining profiles. Thus \(A_1+B_1x\) imposes \(x=0\). The entire rank on the line is one. The generic residual rank is at most one, and its section already accounts for one. Hence it is supported at \(h=x=0\). Adjoining \(w\) doubles its length.

## 6. Conclusion and local lengths

The three summands of \(Y\) are supported at \(h=0\) for every fixed profile. Its affine part agrees with that of the original equations, which proves the theorem. A level-five invariant threefold dominates the positions by [5d4db2d5](../../knowledge/graph/5d4db2d5.md), and its generic position fibre satisfies the 24 rows. Thus there are no such threefolds, including at \(h_F=0\).

On the cover \(I:h\) has length 14 at each of \(p_u,p_v\), and \(I:h^2\) has length 2 there. At \(g=k=0\) the extra length of \(I:h\) at \(q\) is 2. In this case the original local algebra before the cover is \(K[x,h]/(x,h)^2\), with \(K=\mathbb C(t,c,d)\). Indeed \(h\) generates the length-one residual module, \(xh=h^2=0\), and the first-layer identity gives \(s_0=O(h^2)\) while \(s_1=O(h)\). Hence \(x^2=0\). These relations and lengths descend along the field extension from \(K\). Since \(\eta=x\) modulo \(h\), the covered algebra is \(K[w,h]/(w^4,w^2h,h^2)\). When \(g=0,\ k\ne0\), the local algebra on the cover at \(q\) is the boundary algebra \(K[w]/(w^4)\). When \(g\ne0\) the four geometric isolated boundary points are reduced.

The projective scheme of \(I:h^3\) is empty. The multiplication-by-\(h\) exact sequence and X88's boundary Hilbert polynomials now give the Hilbert polynomials \(4n+54,\ 4n+58,\ 4n+60\) in the cases \(g\ne0,\ g=0\ne k,\ g=k=0\), respectively. These are statements at the generic position in characteristic zero.

Reproduce the proof checks from the repository root with

~~~sh
swarm/sw run X89 swarm/X89/verify.py
~~~

The verifier regenerates the 24 universal rows from the two raw Bishop inputs. The integer checks and the profile-polynomial calculations above are sufficient. A separate characteristic-zero standard-basis calculation of the two corrected closed fibres gives 146 basis elements at each direction and the same length 42. [Full verification](verify.txt) · [Optional cross-check](state_certificate.txt)
