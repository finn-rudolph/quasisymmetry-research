# Every curvature zero on an algebraic pressure orbit

**Theorem (exact, internally checked).** On the branch and with the normalization of the level-six matrix, let a nonconstant curvature \(k\) belong to an algebraic lower orbit. At **every** zero of \(k\) on its compact normalization, levels through 4 imply that both limits
\[
 A=\lim -k^2\sigma,\qquad B=\lim k k'/\nu
\]
are finite and obey
\[
 (A^2+1)\big((A+2B)^2+1\big)=0 .
\]
In particular a real algebraic branch cannot approach \(k=0\) through real regular values with real limiting data. Also \(k^2(\tau-I_2)/\nu\) has limit \(-(2AB+A^2+1)/2\), and one of the two \(k^2(P\pm\mathrm{i}T)/\nu\) vanishes in the limit. At levels 5 and 6 the leading parts with these same weights have this same zero set. Higher coefficients can exclude particular orbits.

The evidence comprises a valuation proof, exact identities from the direct exporter, and an independently implemented leading recurrence within this lane. All exponents below are rational Puiseux exponents. The sign and resultant exclusions in this proof hold for real exponents in their stated ranges as well. [Certificate](zero_table.py) · [Output including input hashes](zero_table.txt) · [Full Euler supports](euler_rows.py) · [Reduced equations](reduced_faces.py) · [All ten leading rows](zero_face.txt)

## Coordinates and leading coefficients

Write \(x=-\sigma,\ h=k^{-2},\ l=k'/(\nu k),\ z=(\tau-I_2)/\nu,\ E=k\,d/dk,\ \dot{}=D_s/\nu=lE\). The local germs are Laurent series in a uniformizer with \(k\) a power of that uniformizer, after changing it by a unit. Thus \(E^jf/k^d\to d^jF\) when \(f/k^d\to F\). The formula holds with \(F=0\) when \(k^d\) is only a bound. If \(x\sim Xk^a,\ l\sim Yk^b\), their nonzero leading coefficients are \(X,Y\). Powers smaller than \(-2\) are the possible exceptions to boundedness of \(k^2 x,k^2 l\). Riccati gives
\[
 2z=k^2(lEx-1-x^2-h^2).
\]
In the first chart the exporter uses unrestricted Euler jets of \(l,x\) and this value of \(z\). In the spin chart it keeps the Euler jets of \(l,z\) and differentiates \(x\) by Riccati. These substitutions are identities on the orbit.

For the two exceptional directions choose \(J^2=-1\), and set
\[
 p=l+x,\quad t=z+h,\quad s=x-Jh,\quad q=p-Jt,\quad R=p+Jt,\quad G=qR .
\]
Then \(\dot s=1+s^2+2Jh q,\ z=J(q-l-s)\). A shifted chart can eliminate \(q\) by \(q=-Jk^2(lEs-1-s^2)/2\). Where \(R\ne0\), the direct \(Q_2\) row has coefficient \(4\nu^4/3\) on \(\ddot G\). Solve it for \(\ddot G\) and differentiate with this substitution when building the next rows. Let \(C\) be the resulting \(C_3\) and set
\[
 \Xi=Q_3+2xD_s C,\qquad W=\Xi-2\nu sR C.
\]
All three are necessary on a level-4 orbit with \(R\ne0\). The largest derivative of \(R\) in \(C,\Xi,W\) is the third. This reduction divides by \(R\), which will have a nonzero leading coefficient in both exceptional directions. It uses no inverse of \(q\) or \(G\).

Each displayed initial polynomial is computed before specializing exponents or amplitudes. For each monomial in the full jet polynomials, the valuation is affine in the exponents. The certificate checks that every monomial attains or exceeds the asserted weight at each vertex and in each recession direction of the stated region, including the one-dimensional ties. Therefore the limiting coefficients apply throughout its relative interior. In the reduced equations, with \(R\sim R_* k^d,\ l\sim Yk^b\), the nominal coefficient of \(\dot{}^jR\) is \(R_*Y^j\prod_{m=0}^{j-1}(d+mb)\). A vanishing nominal coefficient makes that term drop out of the initial polynomial.

## Bounds on the two orders

The following are \(Q_2\) initial factors. Nonzero amplitude and numerical factors are removed. For \(x\equiv0\), the row for \(a>-2\) applies with the zero \(x\) amplitude.

| Orders | Necessary factor |
|---|---|
| \(a<-2,\ b>a\) | \(1\) |
| \(b<a<-2\) | \(a^2(a+b+2)(2a+3b+2)\) |
| \(a>-2,\ b<-2\) | \(b(3b-2)\) |
| \(a=-2,\ b<-2\) | \(b(3b-2)(X^2+1)\) |

This leaves \(a=b<-2\), or \(a=-2,\ b<-2,\ X^2=-1\).

### Equal fast orders

Let \(a=b<-2\). The \(Q_2,C_3\) initial polynomials are homogeneous of degrees 6 and 8 in \(X,Y\). Put \(T_*=X/Y\). Both contain \(T_*^2(T_*-a)^2\). After removing this factor and powers of \(\nu\), their resultant in \(T_*\) is
\[
 (a+1)^3(5a+2)^2(9a+8)(31a+26)^2/2592 .
\]
It is nonzero here, so \(X=aY\). Riccati now gives \(z=o(k^{2+2a})\). For \(z\sim Zk^c,\ 2+2a<c<a\), the spin-chart \(Q_2\) gives \((a+4c)(a-c+1)=0\), impossible. At the remaining bound \(z=O(k^a)\), the same row gives \(Z^2=-(a+1)^2Y^2\) for \(Z=\lim z/k^a\), including \(Z=0\). Select \(J\) so \(q=o(k^a)\). Then \(s\sim aYk^a,\ R\sim2(a+1)Yk^a\).

From here let \(c\) be the order of **\(q\)**, with leading coefficient \(Z\) when nonzero. For \(a<c<-a\), \(Q_2\) requires
\((3a+2c)(a-c+2)=0\). Only \(c=a+2\) is in range. There \(C\) requires \((3a+2)(3a^2-8a-4)=0\), impossible for \(a<-2\).

At \(q=O(k^{-a})\) take the nominal \(Z=\lim q/k^{-a}\), allowing zero. The leading \(Q_2,C\) are homogeneous linear equations in
\[
 K=b_{11}+JI_2^2/3,\qquad U=\nu^2 YZ .
\]
Their determinant after the nonzero scalings in the certificate is \(56a^3(a+1)^2(3a+2)\). Hence \(K=U=0\). Substitute the resulting \(b_{11}\) in the full equations **before** taking the next faces. For \(-a<c<2-a\), \(Q_2\) again requires \((3a+2c)(a-c+2)=0\). At its only possible root \(-3a/2\), \(C\) requires \(13a+8=0\).

At \(q=O(k^{2-a})\) take \(Z=\lim q/k^{2-a}\), allowing \(q\equiv0\). The three rows \(Q_2,C,W\) are linear in \(2b_{02}-4b_{20}-\mathrm{pp}\), \(\nu^2 YZ\), and 1. The three-column determinant is
\[
 J a^4(a+1)^2(a+2)(185a^3+378a^2+216a+32)/2 .
\]
After \(a=-2-t\), the cubic has all coefficients negative. Thus this final range is impossible as well.

### Faster logarithmic speed

Let \(a=-2,\ b<-2,\ X=J\). Then \(s=o(k^{-2})\) and \(q=-Jk^2(lEs-1-s^2)/2=o(k^b)\). If \(s\sim S_* k^d\) with \(-2<d<0\), the shifted \(Q_2\) requires \(d(d+3b)(d+2b+2)=0\). This is impossible. With \(s\) bounded, \(R\sim2Yk^b\). For \(q\sim Zk^c,\ b<c<2-b\), \(Q_2\) requires \((b+c)(2b+c-2)=0\). At the only possible root \(c=-b\), \(C\) requires \(b^2(b+2)=0\). At the remaining bound \(q=O(k^{2-b})\), including the identically zero case, \(Q_2\) requires \(8\nu^2 YZ=-1\), after which \(C\) requires \(b(b+1)(b+2)=0\). This excludes the faster logarithmic speed.

## Finite limits

Boundedness is now unconditional. At \(x=O(k^{-2}),\ l=O(k^{-2})\), evaluate at the weak exponents \(a=b=-2\) with \(X=A,\ Y=B\). Writing \(H=(A^2+1)((A+2B)^2+1)\), the \(Q_2\) initial polynomial, divided by \(\nu^4\), is
\[
 H(64B^2+24BA+A^2+1)/6.
\]
The three initial rows through level 4 are divisible by \(H\). Their cofactors have lexicographic basis, up to nonzero scalings,
\[
 216B-8A^5-25A^3-17A,\qquad (A^2+1)^3 .
\]
This forces \(H=0\). The Riccati identity gives the claimed spin limit. Indeed \(p\pm Jt\) are the normalized quadrupoles, and the product of their two limits after multiplying by \(k^2\) is \(H/4\).

One can take the same face directly to arbitrary fixed degree by replacing the angular variable \(v\) by \(V/k^2\). Through level 6 the transverse degree-\(m\) shape is \(O(k^{5-6m})\), the tangential shape \(O(k^{8-6m})\). The bounds follow inductively from E1, E3, E4. At leading order an angular derivative is \(-k^{-2}V\partial_u\). After factoring out \(\nu k^{-2}\), the spatial derivative on a coefficient \(k^d f(u,V)\) is \(B(d+2V\partial_V)f\), with Frenet spin limit \(-(2AB+A^2+1)/2\) in its transverse components. E1 uses the transverse dot products and the new tangent, E3 adds the \(s\)-derivative of the new tangent and the linear normal term, and E4 uses the transverse area. The degree-\((m+1)\) projected rows have orders at least \(4-6m+2j\) for \(C_{mj}\) and \(4-6m\) for \(Q_m\). The upper profile sources have strictly higher powers at these orders. The separate leading recurrence verifies the result against the unspecialized Euler exporter at levels 3–4. All ten principal equations through level 6 have the same common zero set \(H=0\). [Graded recurrence](zero_face.py) · [Factored rows and Gröbner bases](zero_face.txt)

On both control curves \(k'^2=\omega^2(2A_{\rm geom}-k^2-k^{-2})\). At either zero \(k k'/\omega=\pm\mathrm{i}+o(1)\), so \(A=\mp\mathrm{i},\ B=\pm\mathrm{i}\omega/\nu\). M23 meets both factors, and X31 at \(\nu=2\omega\) meets the first. Their level-six exclusions need further coefficients of the germ. [Full direct control comparisons](controls.py)
