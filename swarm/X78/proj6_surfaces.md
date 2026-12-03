# Which position surfaces can carry a three-dimensional closure?

Fix all profiles and nonzero \(\delta=w_0/(2i)\). Write \(B\) for the Zariski closure of the projection of a threefold \(S\) to \((t,c,d)\). Assume throughout that \(D\) preserves \(S\), that its levels through five hold, that \(tcd\ne0\), and that \(t\) varies. These results use the complexified equations and X75's [velocity boundary](../X75/velocity_ends.md). Grade **CLAIM**, internally checked.

**Proposition.** Suppose \(\dim B=2\) and put \(q=cd\), \(C=(\omega_F-4)/24\). Then \(q\) is transcendental over \(\mathbb C(t)\). When \(\omega_F=4\), a relation between \(c,d\) with both nonconstant is impossible. Over the reals there is no such threefold. Over the complex numbers the only possible position surfaces left by this argument either have \(c\) or \(d\) algebraic over \(\mathbb C(t)\), or have \(C\ne0\) with \(q-C/t\) algebraically dependent with one of \(c,d\).

## The velocity divisor induces a field on the position surface

At the generic point of \(B\) the velocity fiber of \(S\) is a curve. The velocity variables are \(a,u,v,\eta\) with weights \(1,1,1,2\). Its projective compactification has at least one point at infinity over an algebraic closure of \(\mathbb C(B)\), since a positive-dimensional affine curve is not proper. Each such point gives, by closure in the compactified total space, a boundary component dominant and generically finite over \(B\). Use one of \(a,u,v\) as the chart coordinate \(r\) of weight one nonzero in the direction. Every possible direction has one by X75's classification. In this chart put \(h=1/r\) and divide the original velocities by the appropriate power of \(r\). The derivation \(hD\) is regular in the compactified coordinates and preserves \((h)\). Indeed the field increases velocity weight by at most one and \((hD)h=-h^3Dr\in(h)\). It preserves the ideal of the closure of \(S\) by density. In characteristic zero radicals of differential ideals and their minimal primes are differential, so this yields a derivation on the boundary component, given by the velocity-principal field with the chart rescaling. Its restriction on positions is nonzero in each of X75's listed directions.

On the first conic \(a=0,\ \eta=u(u+v)\) the principal field has \(Dt=0,\ Dc=cu,\ Dd=dv,\ Du=0,\ Dv=-(u+v)^2\). Here and in this paragraph these capital derivatives are the homogeneous field before projectivizing. Suppose the boundary component has \(u(u+v)\ne0\). In the \(r=u\) chart with induced derivation \(\partial\), one has \(\partial\log c=1\) and \(\partial(u/(u+v))=1\). Work on the algebraic curve over \(\overline{\mathbb C(t)}\) given by this boundary component. The two equations make the differentials \(dc/c\) and \(d(u/(u+v))\) equal, since evaluation on a nonzero derivation is injective for the one-dimensional space of relative differentials. The former has a nonzero residue at a zero or pole of the nonconstant rational function \(c\); the latter has only zero residues. Thus \(u=0\) or \(u+v=0\). On the second conic exchange the components, giving \(v=0\) or \(u+v=0\). The induced field preserves \(t\) and also respectively \(c,d,q\). Its constants on this relative curve are algebraic over \(\mathbb C(t)\). These conics can occur only when respectively \(c,d,q\) is algebraic in \(t\).

On an isolated direction with \(a\ne0\) the field \(\partial=D_{\rm pr}/a\) has \(\partial t=-2t\), \(\partial q=2C/t\) and \(\partial d=0\) or \(\partial c=0\). Thus the induced derivation on the two-variable boundary field has two first integrals \(q-C/t\) and one of \(c,d\); they are algebraically dependent. When \(C=0\), both \(c,d\) are invariant.

There is a useful first-order estimate in the isolated chart. X75 certifies that the normalized velocity-principal polynomials there generate an ideal containing \(3(u+v)/a-4G\), with \(G=(\omega_F-4)/(16qt)\), by polynomial identities over \(\mathbb Q[G]\). Replacing the nominal velocity leading polynomials by the full normalized polynomials changes each by a multiple of \(h=1/a\). Therefore \((u+v)/a-4G/3\) has order at least the order of \(h\) at every such place. This is a scheme statement, stronger than knowing only its boundary value.

## The product cannot be algebraic in t

Assume \(q\) is algebraic over \(\mathbb C(t)\). Then \(c\) is transcendental over \(\mathbb C(t,q)\). Put \(E=t\,d/dt\), \(y=D\log t\), \(w=D\log c\), \(e=Eq\), \(j=E^2q\), \(o=\omega_F\), \(g=\omega_G\), \(H=h_F\) and \(d=q/c\). By level two
\[
 a=c+d-\delta t/2-y/2,\quad b=a+\delta t,\quad
 u=w-\delta t-2(c-d),\quad v=ey/q-w+\delta t+2(c-d),
\]
\[
 Dy=2[(c-d)w+d e y/q-\delta t y/2-H+a^2+2\delta t c].
\]
The level-three scalar divided by \(k\) equals \(Lw+Ay^2+By+C_0\), where
\[
 L=(c-d)(16e-1/t)+4\delta tq,\qquad
 A=8j+2e+(4-o)/(4t),
\]
\[
 B=c(-\delta g+4e+o/t+4q-5/(2t))-2\delta e t+Hg/t+
 [\delta gq+16e^2+4eq-e/t+oq/t+4q^2-5q/(2t)]/c .
\]
The full constant coefficient is in the script. These formulas are checked against the raw level-three row including arbitrary \(Dw\). [Exact check](proj6_cylinder.py), [transcript](proj6_cylinder.txt).

The coefficient \(L\) is nonzero since \(c\) is free and \(4\delta tq\ne0\). Hence \(w=P y^2+Qy+R\) with coefficients in \(\mathbb C(t,q)^{\rm alg}(c)\) and \(P=-A/L,\ Q=-B/L\). The variable \(y\) must be transcendental over the position field, because all position velocities are otherwise algebraic there and the last velocity \(\eta\) is algebraic by the monic-up-to-a-unit fixed \(\Xi_4\) equation.

If \(P=0\), the direction at \(y=\infty\) has \(a\ne0\). Indeed \(a\sim-y/2,\ u,v=O(y)\), and \(\eta=O(y^2)\) follows either from the quadratic \(\Xi_4\) equation with velocity weight four and nonzero constant leading \(\eta^2\) coefficient, or from the velocity equation for \(Du\). X75's two isolated directions give \(e=-C/t\), \(q=q_0+C/t\), and, after exchanging barred components, \(Q=0\). The exchange also negates \(\delta\) and leaves its nonvanishing intact. The constant-in-\(c\) coefficient of \(B=0\) becomes \(\delta(o-4)/12+Hg/t=0\), forcing \(o=4\). Its \(c^1\) coefficient is \(-\delta g+4q_0+(o-5/2)/t\), forcing \(o=5/2\). This excludes \(P=0\).

Suppose \(P\ne0\). Then \(u\sim Py^2,\ v\sim-Py^2,\ a=O(y)\) and \(\eta=O(y^4)\) by the same velocity bound. At this intersection of the two conics the homogeneous field has \(Du/u^2=0\) in the limit by X75's displayed field and \(\eta/u^2=0\). Computing the very same ratio using the expression for \(w\) gives \(c\partial_cP/P\): the term \(D\log c\) is of order two in \(y\) while \(D\log t\) is order one and \(Dy=O(y^2)\). This forces \(P\) independent of \(c\). Since \(A\ne0\) is already independent of \(c\), we obtain
\[
 16e=1/t,\qquad q=q_0-1/(16t),\quad
 P=(2o-5)/(32\delta t^2q)\ne0 .
\]
Use these substitutions to extract the largest coefficients of the raw \(W_{11}/i\) equation as a polynomial in \(y\). The \(y^6\) coefficient vanishes. The \(y^5\) coefficient, after removing units, is
\[
 c^2(-4\delta gt+16qt+1)+q(4\delta gt+16qt+1).
\]
Thus \(g=0,\ q=-1/(16t)\). At this remaining specialization, the coefficient of \(y^4\), after removing units, is
\[
 16c^2t(-8o^2+54o-85)+c\delta t^2(8o-22)-8o^2+54o-85.
\]
Its middle coefficient requires \(o=11/4\), at which the last coefficient equals \(3\). This excludes the product case at every choice of constants, including complex constants.

[Face generator](proj6_cylinder_faces.py), [initial faces](proj6_cylinder_faces.txt), [remaining face](proj6_cylinder_remaining.txt). The generator evaluates Bishop jets using \(Q_{n+1}/Q=(D+u)(Q_n/Q)\), the barred recurrence, and the exact \(Dy,w\). It computes coefficients of Laurent polynomials over the rationals with explicit inverse pairs and truncates by descending degree in \(y\).

## The stationary position curve at omega_F=4

Assume \(o=4\) and the nonconstant \(c,d\) are algebraically dependent. Since the product case was excluded, \(q\) is nonconstant on their algebraic curve and \(t,q\) are algebraically independent. Thus \(c,d\) are algebraic over \(\mathbb C(q)\), and none of \(c,d,q\) is algebraic over \(\mathbb C(t)\). The conic alternatives are impossible at every place of the complete generic velocity curve. Its other boundary points have \(a\ne0,G=0\). The first-order estimate above shows that \(W=u+v=D\log q\) is bounded at every such point. At all affine points of the closure it is regular by its coordinate expression. A global regular function on a proper integral curve over the position field is algebraic over that field. Therefore \(W\) is algebraic over \(\mathbb C(t,q)\). Again \(y\) is transcendental over this algebraic extension by the velocity reconstruction.

Let \(r=d\log c/d\log q\), with \(r,c,d\) in the algebraic closure of \(\mathbb C(q)\). Then \(u=rW-\delta t-2(c-d)\) and \(v=(1-r)W+\delta t+2(c-d)\) are independent of \(y\). On this algebraic coefficient field \(D=y E_t+ W E_q\) with \(E_t=t\partial_t,E_q=q\partial_q\), each lifting its derivation from \(\mathbb C(t,q)\). The \(y\) coefficient of \(\mathcal C_3/k\) gives
\[
 (8E_t-2)W=-4(c+d)+\delta g(c-d)/q-[3(c+d)/2+Hg]/(qt).
\]
Indeed \(D^2q=q(yE_tW+W E_qW+W^2)\), and the other terms follow from the displayed M126 scalar. Consequently with \(x=t^{1/4}\) one has
\[
 W=2(c+d)-\delta g(c-d)/(2q)+(3(c+d)+2Hg)/(20q t)+C_*x,
\]
where \(C_*\) is algebraic over \(\mathbb C(q)\). This follows by solving the Euler equation and applying the constant-field property of an algebraic one-variable extension.

Here \(Dy=y^2/2+O(y)\). For \(j\ge1\) the \(y^{j-1}\) coefficient of \(Q_j/Q\) is obtained from that of \(Q_{j-1}/Q\) by \(E_t+(j-2)/2\) for \(j\ge2\), starting at \(u\). The barred jets use \(v\). Keeping the slopes \(a,b\) through their constant terms, the coefficient of \(y^2x^4\) in \(W_{11}/i\) is \(-108cd\delta\ne0\). The distinct powers of \(x\) have coefficients algebraic over \(\mathbb C(q)\), so cannot cancel. As a control, \([y^3x^{12}]H_{03}=9cd\delta\). [Exact extraction](proj6_stationary.py), [transcript](proj6_stationary.txt).

## The real conclusion

A Zariski closure containing a dense real orbit is stable under conjugation, which fixes \(t,q,C\) and exchanges \(c,d\). If one of \(c,d\) were algebraic over \(\mathbb C(t)\), both would be, contradicting \(\dim B=2\). For \(C\ne0\), let \(z=q-C/t\). An isolated boundary point forces algebraic dependence of \(z,d\) or \(z,c\). If \(z\) is constant then \(q\) is algebraic over \(\mathbb C(t)\), already excluded. If \(z\) varies then conjugation makes both \(c,d\) algebraic over \(\mathbb C(z)\) (a constant component is already excluded). The identity \(t=C/(q-z)\) would make \(t\) algebraic there as well, contradicting \(\dim B=2\). For \(C=0\) the only remaining possibility was the stationary position curve just excluded. Thus a real threefold, if present, must dominate all three positions.

All deductions concern orbit closures. They place no new restriction on a surface projecting generically finitely to a position surface.
