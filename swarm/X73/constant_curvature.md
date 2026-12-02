# Constant curvature suffices for level-five rigidity

**Theorem.** Every solution of levels through five at \(w_0\ne0\) with constant nonzero squared curvature \(k=K\bar K\) is Killing. This holds over \(\mathbb C\), with independent barred variables, and on every real arc in the brief. The result uses all choices of the profile constants and also covers a vanishing quadrupole component.

Let \(a=g/K,\ b=\bar g/\bar K,\ x=(a+b)/2,\ y=(a-b)/2\). Level two conserves \(\beta=ky\ne0\). Here \(y\) is constant. A spatial dilation multiplies both slopes by \(\lambda\), so take \(y=1\), allowing complex units in this polynomial argument. Write \(c=\bar K Q/K,\ d=K\bar Q/\bar K\) for the Frenet quadrupoles and \(u=c-d\). From level two,
\[
 c+d=x,\qquad Dx=h_F-1-x^2+2u,\qquad i\tau=1-u.
\]
Thus constant \(x\) gives a Killing germ. If \(u\equiv0\), the axis is helical and M132's helical mixed-cubic identity applies directly. [M132 review, addendum](../M132/REVIEW.md)

## Algebraicity follows at level four

Suppose that \(x\) moves and work on a subarc where \(u\ne0\). Set \(v=Du\). In the section \(K=1\), use
\[
 \bar K=k,\quad g=x+1,\quad\bar g=k(x-1),\quad
 Q=(x+u)/(2k),\quad\bar Q=k(x-u)/2.
\]
The covariant derivatives giving the Bishop jets on this section are \(D\pm2(1-u)\). The coefficient of \(Dv\) in \(\mathcal C_3\) is \(-4ku\), so this equation supplies \(Dv=P(x,u,v)\), a Laurent polynomial in \(u\). Let \(F=W_{11}/i\) and \(G=H_{03}\) at level four after this substitution. Their degrees in \(v\) are at most three and four. At \((x,u,v)=(T,2T,T^2 V)\), their respective \(T^5,T^6\) coefficients are
\[
 2(3V^3+26V^2+8V+152),\qquad
 -(V^4-57V^3-1362V^2-52V+552)/(24k^2).
\]
The resultant of the first and \(k^2\) times the second is \(398856092112\). These polynomials have full degree. Scaling the Sylvester determinant therefore proves that \(\operatorname{Res}_v(F,G)\) is nonzero for every specialization of \(k\ne0\) and the profiles. It vanishes on the orbit. Since \(x\) moves, \(u\) is algebraic over \(\mathbb C(x)\). So is \(v=(Dx)\,du/dx\). In particular the argument also covers a component on which a top \(v\)-coefficient of \(F\) vanishes. The resulting function field has a place over \(x=\infty\).

## The pole is impossible

At this place write \(u\sim Ux^p\). The derivation on the algebraic field is \((Dx)d/dx\). If \(1<p<2\), then \(Dx\sim-x^2,\ v\sim-pxu,\ Dv\sim p(p+1)x^2u\). The coefficient obtained by dividing \(P\) by \(x^2u\) is \((1+5p-2p^2)/2\), giving \((4p+1)(p-1)=0\). For \(p>2\), \(Dx\sim2u,\ v\sim2pu^2/x\). Comparison at order \(u^3/x^2\) gives \(4p(2p-1)=-4p^2\). For \(p=2\) put \(C=2U-1\). Then \(v/x^3\to C(C+1)\) and \(Dv/x^4\to3(C+1)C^2\), including \(C=0\) by Puiseux differentiation. The acceleration and the trace require
\[
 40C^2+23C+1=0,\qquad C(C+1)^3=0.
\]
This excludes every \(p>1\).

For \(u=O(x)\), let \(z_0=\lim i\tau/x\) and \(k_0^2=k\). Here \(Dx\sim-x^2\). The coefficient of \(W_{11}\) at order \(x^5\) is \(-18i z_0(2z_0+2)(2z_0-2)\). At \(z_0=0\) the coefficient of \(W_{12}\) at order \(x^7\) is \(2880i/k_0\). For \(z_0=\pm1\) one Frenet quadrupole is \(o(x)\). By exchanging the two normal coordinates take this component to be \(d\). The exchange conjugates the coefficient formulas, with \(i\mapsto-i\), and permits the opposite nonzero value of \(\beta\).

Use \(b\sim x,\ Db\sim-b^2\) and put \(d\sim V b^t,\ t<1\). In the Frenet frame the other component is asymptotic to \(b\), and the two twists divided by \(b\) tend to \(-2,2\). Thus the nominal top coefficients of the Bishop jets \(Q_j,\bar Q_j\) are respectively \(\prod_{h<j}[-(1+h)-2]\) and \(V\prod_{h<j}[-(t+h)+2]\), with exponents \(1+j,t+j\). These limits remain valid when a product vanishes. The following three largest-order tests exhaust \(t<1\).

* For \(t>-1\), the \(\mathcal C_3\) coefficient is \(4Vk_0^2(t-1)(2t+3)\ne0\).
* For \(t<-1\), the two trace and mixed-cubic equations require \(8B+1=1112B+55=0\), where \(B=\beta\omega_G/k_0^2\). The same terms apply to \(d\equiv0\).
* At \(t=-1\), the three rows \(W_{11},W_{12},W_{21}\), divided by nonzero factors, give \(256v-40B-5=20120v-1112B-55=40v+8B+5=0\) with \(v=V/k_0^2\). The augmented matrix is nonsingular.

This excludes the place forced by algebraicity and proves the theorem. The exact script checks the leading faces on the full weight intervals, then their coefficients, keeping the profiles symbolic. [Computational certificate](constant_curvature_certificate.py) and [transcript](constant_curvature_certificate.txt)
