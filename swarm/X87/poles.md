# Bounds at every curvature pole

On an algebraic orbit of the branch in [the level-six statement](level6.md), put
\[
 x=-\sigma,\qquad l=k'/(\nu k),\qquad z=(\tau-I_2)/\nu,\qquad E=k\,d/dk .
\]
At each pole of \(k=\kappa\), levels through 4 force \(x,l,z=O(k^2)\). The following table gives finer necessary conditions. It applies on the compact normalization, allows all complex residues and includes zero residues wherever an order is given as a bound. The unrestricted level-5 and level-6 pole table is incomplete. Evidence is an exact valuation calculation checked internally. [Polyhedral face certificate](pole_table.py) · [Checked output and support hashes](pole_table.txt)

| Local behavior | Necessary conditions |
|---|---|
| \(x,l\) bounded | \(X=\lim x=J,\ J^2=-1,\ z=O(k)\). For \(Y=\lim l,\ Z=\lim z/k\), \(2JY+2b_{02}-2Jb_{11}-2b_{20}-1+(8JY-2)\nu^2 Z^2=0\). |
| \(x\) bounded, \(l\) unbounded | \(l\sim Yk,\ 4\nu^2Y^2=-1,\ z=O(1)\). In particular \(k'^2/k^4\to-1/4\). |
| \(x\sim Xk^a,\ a>0\) | \(0<a\le2,\ l\sim Yk^a,\ X=aY,\ z=O(k^{\max(a,1)})\). Thus \(\dot x/x^2\to1\), where \(\dot{}=D_s/\nu\). |
| In the preceding row with \(1<a\le2\) | \(z/k^a\to Z,\ Z^2=-(a+1)^2Y^2\). One of \((P\pm\mathrm{i}T)/\nu\) has exact power \(2-a\); the other has leading term \(2(a+1)Yk^a\). |

Write \(r=Y/J\) in the bounded first row. If \(Z\ne0\), then \((r+1)(2\nu^2 Z^2-9r-4)=0\). If \(z\) has a power \(0<c<1\), then \(c^2r^2-2cr^2-cr-8r^2-12r-4=0\). In the last row with \(1<a<2\), put \(K=2b_{02}-4b_{20}-\mathrm{pp}\). The lower profiles must satisfy \(5K b_{11}+12b_{11}b_{20}+6b_{11}\mathrm{pp}-4c_{03}+4c_{21}=0\).

A real branch approaching a real curvature pole must have unbounded tilt, since the two bounded-tilt cases force an imaginary tilt or speed residue.

Both controls have \(x\to J=\mp\mathrm{i},\ l\to\pm\mathrm{i}\omega/\nu,\ z=O(1)\) at each infinity. Thus the first row gives \(b_{02}-b_{20}=1/2-\omega/\nu\) since \(b_{11}=0\), in agreement with both exact lower profiles. All four local ends of each curve have finite level-six rejection tests. [Individual-place tests](exporter.md)

## Proof

Use the eliminated, spin and reduced differential charts and nominal Puiseux coefficients defined in the [zero-place proof](zeros.md). A weak bound is evaluated with a possibly zero leading coefficient. Each monomial of a row has affine weight in the exponents. For all polynomials used below the script checks the asserted maximal face at all vertices and along all rays of its region. This handles ties, identically zero functions and rational Puiseux exponents. In the reduced chart write \(h=k^{-2},\,s=x-Jh,\,q=l+x-J(z+h),\,R=l+x+J(z+h),\,G=qR\). Whenever a signed reduction is used its chosen \(R\) is nonzero. Two combinations used at infinity are
\[
 W_p=\Xi-2\nu s(R+q)C,\qquad H=G\Xi-\alpha C,\qquad
 \alpha=-JR\nu^{-5}\,\partial_{R_3}\Xi ,
\]
where \(C=C_{32}\) after the \(Q_2\) substitution, \(\Xi=Q_3+2xD_s C\) and \(R_3=\dot{}^3R\). The formula \(\partial_{R_3} C=J\nu^5 G/R\) cancels the third derivative in \(H\). The named converted rows \(C_r,C_i\) are the two coefficients of \(1,J\) in \(R^3 C\), expressed back in the spin chart. They are necessary when both signs have nonzero \(R\), because the same reduction applies at both signs. [Chart conversion](spin_faces.py) · [Reduced equations](reduced_faces.py)

### Unbounded tilt

Let \(x\sim Xk^a,\ l\sim Yk^b,\ a>0\). If \(b<a\), the eliminated \(Q_2\) initial term is \(X^6\nu^4/6\). For \(b>a\) its nonconstant exponent factors are \(a^2(a+b+2)(2a+3b+2)\), all nonzero. On \(a=b\), remove the common factor \(t^2(t-a)^2\) of the \(Q_2,C_{32}\) faces with \(t=X/Y\). Their resultant is \((a+1)^3(5a+2)^2(9a+8)(31a+26)^2/2592\). Hence \(X=aY\). Riccati gives \(z=o(k^{2+2a})\). If \(z\sim Zk^c\) with \(\max(a,1)<c<2+2a\), the spin \(Q_2\) requires \((a+4c)(a-c+1)=0\). At \(c=a+1\) the converted \(C_i\) coefficient is \(Z^6Y^2a\nu^5(18a+13)/2\). It excludes this exponent, giving the spin bound.

For \(a>1\), \(Q_2\) at the weak spin bound \(a\) gives \(Z^2=-(a+1)^2Y^2\). Choose \(J\) so \(q=o(k^a)\). For \(q\sim Z_qk^d,\ 2-a<d<a\), the reduced \(Q_2\) requires \((3a+2d)(a-d+2)=0\), impossible in this range. At \(q=O(k^{2-a})\) set \(U=\nu^2Y\lim q/k^{2-a}\). The leading \(Q_2,C\) are affine in \(K,U\). If \(U=0\), the first forces \(K=2+4/a\); the second then has the nonzero factor \(10a^3+42a^2+48a+16\). Thus the small quadrupole has exact power \(2-a\). For \(a>2\), the three augmented rows \(Q_2,C,W_p\) in \((K,U,1)\), after the nonzero scalings in the certificate, have determinant
\[
 \frac{J}{2}a^4(a+1)^2(a+2)(185a^3+378a^2+216a+32).
\]
It is nonzero throughout that interval. For \(1<a<2\), the \(H\) face yields the profile relation in the table.

For the remaining tie \(a=1\), set \(t=\lim R/(Yk)\), using a sign with \(t\ne0\). Such a sign exists because the two limits sum to 4. With \(K\) as above, the \(Q_2,C\) faces require
\[
 \begin{split}
 K+20Y^2\nu^2t(t-4)-6&=0,\\
 2Kt-17K+Y^2\nu^2(72t^3-692t^2+1616t)+46t-14&=0 .
 \end{split}
\]

### Bounded tilt and bounded speed

Write \(X=\lim x,\ Y=\lim l\). Riccati gives \(Z_2=\lim z/k^2=-(1+X^2)/2\). If \(X^2+1\ne0\), form the weak faces at \((a,b)=(0,0)\) of the three eliminated rows and at \((a,b,c)=(0,0,2)\) of \(C_r,C_i\). Divide by the displayed nonzero powers of \(1+X^2,\nu\) in the certificate. The resulting five polynomials have Gröbner basis \([1]\) over \(\mathbb Q\). Thus \(X^2=-1\) and \(z=o(k^2)\). For \(1<c<2\), the spin \(Q_2\) and \(C_i\) require \((4Yc+J)(2Yc-2Y-3J)=13Yc+4J=0\). The first factor is incompatible with the linear equation; the other would give \(c=8/47\). At the weak bound \(c=1\), the spin \(Q_2\) gives the first table row. The converted \(C_i\) then gives the stated relations on the exact-power sectors \(c=1\) and \(0<c<1\). Here \(z\) dominates \(l+x\) whenever the signed equations are used.

### Bounded tilt and unbounded speed

Let \(l\sim Yk^b\) with \(b>0\). Riccati implies \(z=o(k^{2+b})\) since \(Ex=o(1)\). If the spin exponent \(c>\max(b,1)\), the \(Q_2\) face has the nonzero factor \(c(b+2c-2)\). For \(0<b<1\), \(Q_2\) at \(z=O(k)\) forces \(4\nu^2(\lim z/k)^2=-1\), then \(C_i\) has the nonzero factor \(b+3\).

For \(b>1\), the weak \(c=b\) face of \(Q_2\) gives \((\lim z/k^b)^2=-Y^2\). Select the sign with \(q=o(k^b)\), thus \(R\sim2Yk^b\) and \(s\) is bounded. If \(q\) has power \(2-b<d<b\), the reduced \(Q_2\) requires \((b+d)(2b+d-2)=0\). Both factors are positive. For \(q=O(k^{2-b})\), \(Q_2\) fixes \(8Y\nu^2\lim q/k^{2-b}=-1\), after which \(C\) has the nonzero factor \(b(b+1)(b+2)\).

There remains \(b=1\). Put \(U_0=\nu^2Y^2,\ V_0=\nu^2(\lim z/k)^2\). The weak spin \(Q_2\) gives \(4(U_0+V_0)+1=0\), so both signed quadrupoles have nonzero leading coefficient if \(V_0\ne0\). After removing the nonzero prefactors the two converted faces are
\[
 12U_0^2+8U_0V_0+U_0-4V_0^2+5V_0,\qquad
 4U_0^3-8U_0^2V_0+U_0^2-12U_0V_0^2+3U_0V_0-2V_0^2 .
\]
Together with the linear equation they have basis \([1]\). Hence \(V_0=0,\ U_0=-1/4\). For an actual spin power \(0<c<1\), the converted \(C_r\) then has exponent factor \(c(c+2)(c+3)\), also nonzero. This proves bounded spin in the second row.
