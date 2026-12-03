# Parabolic ends of bounded logarithmic curvature speed

The two residual cases isolated here are excluded in the separate [exponent one-half proof](alt1_half.md) and [exponent one proof](alt1_rone.md). Together these statements rule out every alternative-1 pole with \(h_F=0\), over \(\mathbb C\).

**Theorem.** Suppose \(h_F=0\) on an algebraic level-five orbit with \(w_0\ne0\). At a place of X73's alternative 1, all four pure \(F\)-derivatives of \(h\) through this level vanish. Write \(\ell=Dk/k\), \(x=(a+b)/2\), and normalize \(\beta=k(a-b)/2=1\) by a constant complex spatial dilation. For the positive pole-decay exponent
\[
 r=\min\{\operatorname{ord}_{1/k} x,\operatorname{ord}_{1/k}\ell\}
\]
there are just two possibilities, \(r=1/2\) and \(r=1\). An identically zero \(x\) contributes \(+\infty\) to the minimum. The logarithmic speed is nonzero as an element of the function field because \(k\) is nonconstant. In both cases, with \(o=\omega_F\),
\[
 \ell_{FF}=-o^2+6o-12,\qquad m_{FFF}=2o^3-18o^2+54o-48,\qquad
 m_{FFG}=-(4o-10)\ell_{FG}-(2o^2-8o+6)\omega_G .
\]
At \(r=1/2\) one also has \(x\sim X k^{-1/2}\), \(\ell\sim2X k^{-1/2}\) with \(X\ne0\), \(o=4\), and \(i\tau\to0\). At \(r=1\), write \(X=\lim kx,\ L=\lim k\ell,\ Z=\lim kz\). Then \(Z=X(X-L)\); both \(X=0\) and \(L=0\) can be tested in the equations below. These are necessary conditions, before the separate analyses of the two cases.

## Limits and face calculations

Put \(E=k\,d/dk\), so \(D=\ell E\). Use the intrinsic variables and rows of [X73's pole theorem](../X73/curvature_ends.md). In particular
\[
 z=k(x^2+\ell E x),\qquad 2i\tau=1/k-z .
\]
At the present end \(x,\ell\to0\), by X73. On the normalization the data have Puiseux expansions in \(1/k\), and \(r\) is rational. Put \(X=\lim k^r x,\ L=\lim k^r\ell\), with \((X,L)\ne(0,0)\). Then
\[
 z=O(k^{1-2r}),\qquad V=\lim z/k^{1-2r}=X(X-rL).
\]
This follows even when \(X=0\) or \(L=0\), since \(k^r Ex\to-rX\) by Puiseux differentiation.

For \(z\not\equiv0\) let \(z\sim Zk^q\), \(Z\ne0\). The logarithmic derivatives \(r_0=E\log\ell,\ t_0=E\log z\) converge to their actual exponents; their positive Euler derivatives tend to zero. Inserting \(\ell\) at nominal order \(k^{-r}\) permits \(r_0=-r\) in the leading formulas even when \(L=0\). In that case every monomial depending on \(r_0\) contains a positive power of \(\ell\), so its normalized limit is zero. Likewise, if \(z=o(k^{q_*})\), one can use the upper order \(q_*\) with \(Z=0\); all terms sensitive to \(t_0\) carry a positive power of \(z\). For \(z\equiv0\) the terms with positive \(z\) power simply vanish. These properties follow from \(D\ell=r_0\ell^2,\ Dz=t_0\ell z\) and the polynomial construction of the jets. No logarithmic derivative is taken of an identically zero function.

In the pointwise section \(K=1\) write \(C=\mathcal C_3/k^2,\ W=W_{11}/i,\ P=(W_{12}+W_{21}/k)/i,\ N=(W_{12}-W_{21}/k)/i\). Expressions with \(W/k,P/k\) below refer to these section rows divided by \(k\). The X73 rational export, with the Bishop differentiation factors restored, collects each full row into monomials \(k^a x^b\ell^c z^e\) with coefficients in the profiles and logarithmic derivatives. Its upper exponent is affine, \(a-(b+c)r+eq\). The [face checker](alt1_zero_faces.py) verifies strict dominance on relative interiors using all vertices and recession rays of each convex region. The [slow-face checker](alt1_zero_slow_cert.py) does the same on the ray \(q=1-2r\); a zero normalized \(V\) includes all smaller \(q\). This ray suffices for the pure \(H\) equations.

## Fast spin and the lower bound on decay

First \(q\le1/2\). If \(q>1/2\), then \(0<r<1/4\) and \(q\le1-2r\). On the upper edge \(q=1-2r\), \(V=Z\ne0\). Write \(R=X/L\). The case \(L=0\) gives \(X^2=0\) from the leading trace, after \(V=X^2\). For \(L\ne0\) divide out the known powers of \(L,Z\) and insert \(V/L^2=R(R-r)\). The first two of the three \(W,P,N\) equations become
\[
 R^2+(8r-2)R+4(1-2r)(1-5r)=0,\qquad
 R^2+(15r-3)R+142r^2-90r+12=0 .
\]
The resultants of \((W,P)\) and \((W,N)\) in \(R\) have constant gcd \(4\). In the interior \(V=0\), hence \(L\ne0\) and \(X/L=0\) or \(r\). Eliminating \(q\) from those same two pairs of equations gives gcds
\[
 16(r-1)(r+2)(3r+1),\qquad 2(3r-2)(3r-1)
\]
respectively. Both are nonzero in \(0<r<1/4\). Thus \(z=O(\sqrt k)\) in all cases. On \(q<1/2+r\) together with \(q\le1-2r\), the sole top of \(C\) is \(-h_{FF}\). This includes every surviving point and gives \(h_{FF}=0\).

Suppose \(r<1/4\). The upper bound \(q\le1/2<1-2r\) again gives the two ratios above. When \(q<1/2\), after division by \(L^3\), the top of \(N\) is \(-(2r^2-r-2)/2\) at zero ratio and \(-(r-2)(2r-1)^2/2\) at ratio \(r\). Neither can vanish. This calculation still applies at \(r=1/4,\ q<1/2\). At \(q=1/2,\ r<1/4\), the three leading rows \(W/Z,P/Z,N\) are polynomials in \(Z^2\) after \(L\) is normalized in their homogeneous slope factors. Their two pairwise resultants in \(Z^2\) have gcds \((2r-1)/2,\ (4r-3)(4r-1)/16\) at the two ratios, again excluding the interval. This proves \(r\ge1/4\), with \(q=1/2\) if equality holds. The [transcript](alt1_zero_faces.txt) gives the complete leading polynomials and resultant checks.

## The pure profile and the middle interval

Use the common upper weights \((1,-1/4,-1/4,1/2)\) on \((k,x,\ell,z)\). The constant terms of the section \(H_{03},H_{04}\) after setting \(h_F=h_{FF}=0\) are respectively \(-h_{FFF}/6,\ ((3 Z^2-9)h_{FFF}-h_{FFFF})/24\). Every other term has smaller order. Therefore \(h_{FFF}=h_{FFFF}=0\) even at the corner. For \(r>1/4\) the constant terms of \(W/k,P/k\) determine \(\ell_{FF},m_{FFF}\) as in the theorem, each with coefficient four. For \(r>1/3\), that of \(N\) gives the stated \(m_{FFG}\).

Now use \(q_*=1-2r\) as the upper order for \(z\), with \(V=X(X-rL)\), and specialize the already determined constants before taking another leading face. For \(1/4<r<1\), the terms of \(C,H_{03},H_{04}\) at order \(k^{-2r}\) are quadratics in the normalized \(X,L\). If \(X=0\), then \(V=0\) and the first row is \(-rL^2/2\ne0\). Set \(R=L/X\). After division by \(X^2\) and numerical factors the three equations are
\[
\begin{aligned}
0={}&rR^2-4rRo+16rR-3R+6o-20,\\
0={}&19rR^2-3R^2-60rRo+6Ro+240rR-67R-12o^2+174o-444,\\
0={}&6R^2o+279rR^2-94R^2-48Ro^2-732rRo+476Ro+2928rR-1641R\\
 &+96o^3-1272o^2+6450o-10860 .
\end{aligned}
\]
A lexicographic elimination over \(\mathbb Q\), eliminating \(R,o\), gives the following univariate generator up to a numerical unit:
\[
(2r-1)(10368r^5-25568r^4+27624r^3-16494r^2+5346r-729).
\]
Its only rational root is \(1/2\). At this root the reduced basis is \(R-2,\ o-4\). Thus \(V=0\), which here means \(z=o(1)\). The smaller-order cases \(r>1\) are impossible: the first face at \(k^{-2}\) of \(C\) forces \(o=5\), where the corresponding \(H_{03}\) coefficient is \(1/3\). The [exact transcript](alt1_zero_slow_cert.txt) gives the polynomials and the rational-root check.

## The corner \(r=1/4,\ q=1/2\)

Here \(Z=X(X-L/4)\ne0\). In particular \(X\ne0\); put \(R=L/X,\ U=X^4\), so \(R\ne4,\ U\ne0\). Keep \(\omega_F,\ell_{FF},m_{FFF}\) free initially at this corner: the strict-interval profile relations were not applied. The leading trace and sum determine \(\ell_{FF},m_{FFF}\) with constant nonzero coefficients after substitution of \(Z=X^2(1-R/4)\).

To see the remaining obstructions one must take the contractions before selecting the largest terms. For each binary form \(H_n\), \(n=3,4\), use the row combination
\[
 \sum_{j=0}^n [u^{n-b}v^b](u+v)^j(u-v)^{n-j}\ k^{-j}(H_n)_{j,n-j},\qquad 0\le b\le n .
\]
The factor \(k^{-j}\) makes every term have the same pointwise Frenet weight. Each combination vanishes identically along a solution. The [corner checker](alt1_zero_corner.py) forms these as exact polynomials in all intrinsic jets, before taking the initial face at this vertex. It inserts \(L=RX,\ Z=X^2(1-R/4)\); each resulting equation is a single power of \(X\) times a polynomial in \(U,R,o\) and the profiles. After substituting the two profile solves, keep only equations involving \(U,R,o\). With the guard \(i_bU(R-4)=1\) these equations have Gröbner basis \([1]\) over \(\mathbb Q\). This excludes the last corner. The [transcript](alt1_zero_corner.txt) gives the contracted equations. Thus every surviving parabolic end is one of the two individual charts stated above. \(\square\)

At the corner the checker also asks Singular for an ideal representation of \(1\) and multiplies it back, verifying the exact equality \(I A=1\). Across all three programs it verifies in the source polynomials that every logarithmic speed or spin derivative has its corresponding amplitude as a factor. This covers the nominal zero limits and the cases with identically zero \(x\) or \(z\).

Reproduce the three checks from the repository root with:

    swarm/sw run X75 swarm/X75/alt1_zero_faces.py
    swarm/sw run X75 swarm/X75/alt1_zero_slow_cert.py
    swarm/sw run X75 swarm/X75/alt1_zero_corner.py
