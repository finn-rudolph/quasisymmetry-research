# Equal rates below the half-wall

Put \(B=T/A=1/x\). In \(0<m<1/2\), \(A=o(B)\), \(T=AB\), and \(F=(4-o)A/B\). Set \(S=(4/3)K_0 A^3/T\). We use absolute-value notation for orders in a nonarchimedean valuation, with \(|Y|\le O(|Z|)\) meaning \(v(Y)\ge v(Z)\).

## A uniform acceleration bound

Use the unrestricted frozen chart with full physical rates \(U,V\) after setting \(L=1\). Its two velocity normals are \(n=F-(U+V)+16UV\) and \(z=t^2D^2c\). Write \(W=W_{30}, W'=W_{31}, H=H_{30}^{\rm reg}, J=3D_e H+W'\), where \(D_e=eD\) differentiates with \(e\) frozen before setting \(e=t\). The degree-zero part of \(J\) at \(A=T=0\) vanishes identically for all velocity data by [the moment identity](static_moments_review.txt). This applies also at unrestricted \(F\), since the frozen \(D_eF\) vanishes on the static locus. In particular \(J/A\) is regular after \(T=AB\). On an actual solution
\[
 J/A=3[1-4B(c+d)+3B^2(h_F+2\beta T(c-d)-\beta^2T^2)]S .
\]
This follows by differentiating the full frozen radial right side \((4/3)K_0 L A^3/T\).

The following coefficient facts are verified from the rows. The linear \((n,z)\) covectors of \(H\) and of \(J_A\) at the unrestricted affine base are combinations of the two \(W\) covectors with coefficients regular at equal rates. Subtract these combinations of the full \(W\) rows, using \(J/A\) for the second row. Both corrected rows have zero coefficient of \(A\) at \(n=z=T=B=0\), identically in the rates. The \(W\) equation has a unit \(n\)-pivot. On its graph, at the equal rate, the static \(z^2\) coefficient of corrected \(H\) is zero and its \(T\) coefficient is \(-1/6\). For corrected \(J/A\) at \(A=B=0\) the \(z^2\) coefficient is \(-64\). The \(B\) coefficient of \(J/A\) at \(A=0\) is \(J_T\), with zero constant on every affine base and zero \(z\)-linear coefficient on the \(W\) graph at the equal rate. All rates in the linear cancellations here are the actual un-specialized rates. [Coefficient check](lower_bound.py) [Review rows](lower_bound_review.txt)

Let \(k=(U-1/8)/c\). On the \(W\) graph \(n=O(z,A,T)\), and \(V-1/8=O(k,F,z,A,T)\) by the exact equation for \(n\). Hence the Taylor remainders in corrected \(J/A\), besides its unit times \(z^2\), are bounded by sums of terms of orders
\[
 o(z^2),\quad O(Az),\quad O(A^2+AB),\quad O(B(|k|+|F|)|z|).
\]
Indeed, at \(A=0\) its dependence on \(B\) is affine linear, and the \(Bz\) coefficient vanishes at equal rates. The coefficient of \(A\) with \(z=B=0\) vanishes identically. Terms containing \(AB\) have bounded coefficients.

To bound the last remainder, return to \(k,z,F\) as coordinates on this same \(W\) graph. At \(A=T=0\) the residual \(W'\) has a factor \(z\) for every \(k,F\), because \(z=0,\ V=(U-F)/(16U-1)\) is the exact static affine solution. At \(F=0\) the quotient is a unit times \((z-kU)^2\) by [static division](equal.md). Thus for general \(F\) the static residual is \(z[u(k,z)(z-kU)^2+O(F)]\) with \(u\) a unit. The perturbation from \(A,T\) is \(O((|A|+|T|)(|k|+|z|+|F|+|A|+|T|))\), since both linear coefficients of \(W'\) on the graph vanish at the equal origin. If \(|k|\) strictly dominates \(|z|,\sqrt{|F|},|A|\), this equation gives \(kz=O(A)\). Otherwise \(B k z\) is bounded by the maximum of \(O(Bz^2),O(\sqrt{|T|}|z|),O(T|z|)\), since \(B^2F=(4-o)T\). Also \(BF=(4-o)A\). It follows by comparing the leading \(z^2\) term that
\[
 |z|^2 \le O\!\left(\max(|T|,|S|)\right).
\]
The bound also applies at \(F=0\) or \(S=0\).

Corrected \(H\) now gives \(S=-T/6+o(\max(|T|,|S|))\). All static errors are \(o(z^2)\), since their quadratic coefficient at equal rates vanishes, and \(A^2=o(T)\) makes mixed terms \(Az=o(\max(|T|,|S|))\). Thus \(K_0\ne0\), \(v(S)=v(T)\), and inevitably
\[
 m=1/3,\qquad \overline{t x^3}=-1/(8K_0).
\]
This excludes every other lower valuation at all profiles and \(K_0=0\) throughout the lower interval. It gives a fixed residue, with a further transverse test required at the tie.
