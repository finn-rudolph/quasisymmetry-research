# Which position surfaces can carry a three-dimensional closure?

Fix all profiles and nonzero \(\delta=w_0/(2i)\). Write \(B\) for the Zariski closure of the projection of a threefold \(S\) to \((t,c,d)\). Assume throughout that \(D\) preserves \(S\), that its levels through five hold, that \(tcd\ne0\), and that \(t\) varies. These results use the complexified equations and X75's [velocity boundary](../X75/velocity_ends.md). Grade **CLAIM**, internally checked.

**Proposition.** At every choice of the complex profiles, a threefold satisfying the hypotheses must dominate all three positions \((t,c,d)\). In particular the degree bound in X75's [mixed velocity proposition](../X75/mixed_velocity.md) applies to every surviving threefold. The arguments below exclude every two-dimensional position image. The lower-dimensional position images were already excluded by X75. The proof uses the original rows through level five.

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

## Real corollary of the complex result proved below

A Zariski closure containing a dense real orbit is stable under conjugation, which fixes \(t,q,C\) and exchanges \(c,d\). If one of \(c,d\) were algebraic over \(\mathbb C(t)\), both would be, contradicting \(\dim B=2\). For \(C\ne0\), let \(z=q-C/t\). An isolated boundary point forces algebraic dependence of \(z,d\) or \(z,c\). If \(z\) is constant then \(q\) is algebraic over \(\mathbb C(t)\), already excluded. If \(z\) varies then conjugation makes both \(c,d\) algebraic over \(\mathbb C(z)\) (a constant component is already excluded). The identity \(t=C/(q-z)\) would make \(t\) algebraic there as well, contradicting \(\dim B=2\). For \(C=0\) the only remaining possibility was the stationary position curve just excluded. Thus a real threefold, if present, must dominate all three positions.

All deductions concern orbit closures. They place no new restriction on a surface projecting generically finitely to a position surface.

## All the moving isolated directions when neither quadrupole position is algebraic over t

Take \(C\ne0\), and suppose none of \(c,d,q\) is algebraic over \(\mathbb C(t)\). This excludes every conic direction. One of the remaining directions forces \(R=q-C/t\) and \(d\) to be dependent, after exchanging the components if necessary. Here \(R\) is nonconstant since the product case was excluded. If the opposite direction also occurred at some place it would force \(c\) algebraic over \(\mathbb C(R)\) as well as \(d\), hence \(t=C/(cd-R)\) algebraic there too, contrary to \(\dim B=2\). Thus all infinite places of the generic velocity curve have \(a\ne0,\ v/a=0\) in residue.

In addition to \(Y-4G/3\), the velocity-principal ideal on this chart contains \(Z^2-Y^2\) for \(Y=(u+v)/a, Z=(u-v)/a\), by X75's exact polynomial identities. The full normalized equations differ by a multiple of \(1/a\), so \(Z^2-Y^2=O(1/a)\). Since \(Z+Y\) has nonzero residue when \(G\ne0, v/a=0\), the function \(v\) is bounded. Therefore \(W=D\log d=v-\delta t-2(c-d)\) is regular on the complete generic velocity curve and algebraic over \(\mathbb C(t,d)\). As before, \(y\) is then transcendental. Write \(\rho=d\,dR/dd\ne0\), \(e=-C/t\). In the coefficient field \(D=y E_t+W E_d\), with \(R\) algebraic in \(d\), \(q=R+C/t\) and \(c=q/d\).

The coefficient of \(y\) in \(\mathcal C_3/k\) is
\[
 \rho(8E_t-2)W+B_d=0,
\]
where \(B_d\) is the earlier displayed \(B\) with \(c\leftrightarrow d,\ \delta\mapsto-\delta\) and current \(e,q\). To see this, first set \(W=0\), which fixes \(d\) and realizes precisely that barred coefficient. In the general case \(Dq=e y+\rho W\); the only new \(yW\) terms are \(8\rho y E_tW\) from \(8D^2q\) and \(-2\rho yW\) from \(4q(bu+av)\). Level two gives the same coefficient \(2e/d-2(c+d)\) of \(y\) in \(Dy\) in both cases. The powers of \(t\) in \(B_d\) belong to \(\{0,-1,-2\}\), hence
\[
 W=W_0+W_{-1}t^{-1}+W_{-2}t^{-2}+W_*t^{1/4}
\]
over \(\overline{\mathbb C(d)}\).

Use \(x=t^{1/4}\) and the Bishop recurrence \(Q_{n+1}=(D+2(a-2c))Q_n\) on the \(K=1\) section, with the negative twist on the barred sequence. Taking its two highest velocity coefficients suffices. If \(Q_n=A_n y^n+B_n y^{n-1}+\dots\) and \(\epsilon=1\) on \(Q\), \(-1\) on \(\bar Q\), then
\[
 A_{n+1}=(E_t+n/2-\epsilon)A_n,\quad
 B_{n+1}=(E_t+(n-1)/2-\epsilon)B_n+W E_d A_n+
  [n(2e/d-2(c+d))+\epsilon(2(d-c)-\delta t)]A_n.
\]
These formulas start from \(A_0=tc\) or \(d/t\), \(B_0=0\). The coefficient \([y^2 x^4]W_{11}/i\) is \(-108R\delta\ne0\), for arbitrary \(W_*,W_0,W_{-1},W_{-2}\). A control is \([y^3 x^{12}]H_{03}=9R\delta\). [Euler check and exact coefficient extraction](proj6_active.py), [transcript](proj6_active.txt). This excludes the remaining isolated directions under these hypotheses.

## A position component algebraic over t is also impossible

Use the exchange to take \(c\) algebraic over \(\mathbb C(t)\), allowing a constant; then \(d\) is transcendental over this field. Write \(c_j=E^j c\), \(y=D\log t,\ w=Dd\). If \(y\) were algebraic over the position field then \(w\) would be transcendental there by velocity reconstruction and \(\dim S=3\). Comparing the coefficient of \(w\) in the level-two identity
\[
 Dy=2(c_1 y+w-\delta t y/2-h_F+a^2+2\delta tc)
\]
with \(Dy=t y\partial_t y+w\partial_d y\) gives \(\partial_d y=2\), so \(y=2d+y_0(t)\) with \(y_0\) algebraic over \(\mathbb C(t)\). Thus \(a=c-\delta t/2-y_0/2\) is algebraic there too. The identity \((Ea)y=h_F-a^2-2\delta tc\) forces \(Ea=0\) by independence of \(d\), violating \(Da\ne0\). Hence \(y\) is transcendental. The positions \(t,d\) and \(y\) are independent.

Let \(K\) be the algebraic closure of \(\mathbb C(t)\). All \(c_j\) belong to \(K\). In \(K[d,y,w]\), eliminating \(Dw\) using \(\mathcal C_3/k\) divides by the nonzero scalar \(8c\) and produces all the needed Bishop jets as polynomials. To see polynomiality, one may differentiate \(tc,d/t\) in the \(K=1\) section as above, with the indicated twists. The only acceleration in \(\mathcal C_3/k\) comes from \(8D^2(cd)=8(cDw+2c_1 y w+d c_1Dy+d c_2y^2)\). The residuals are identically zero on the algebraic generic solution over \(K(d,y)\). We will specialize first \(y=0\) and then \(d=\infty\); these steps require boundedness of \(w\) and \(w/d^2\), respectively.

X75's exact [cylinder computation](../X75/position_cylinder.txt) gives \(W_{11}/i\) of degree at most two in \(w\) with quadratic coefficient \(64(c+2c_1)\). If this vanishes, its linear coefficient at \(y=0\) has highest term \(-392c\,d^2\). In either case \(w\) is algebraic over \(K(d,y)\) and integral at \(y=0\) with \(d\) still generic. Thus the residual polynomials have a common zero \(w\) over \(\overline{K(d)}\) at \(y=0\).

Assign degrees \(1,1,2\) to \(d,y,w\), respectively, holding \(K\) fixed. The derivation raises degree by at most one: this follows from the displayed \(Dy\), and from \(\mathcal C_3/k\) after eliminating \(Dw\), of degree at most three. In the section, \(g,\bar g\) have degree one; \(Q_j,\bar Q_j\) have degree at most \(j,j+1\), respectively. The maximum raw degree of \(W_{11}\) with these weights is four, checked by its support in the certificate. At \(y=0\) its linear and constant coefficients therefore grow at most as \(d^2,d^4\), respectively. The same quadratic or linear leading-coefficient argument bounds \(w/d^2\) at every place above \(d=\infty\). Write \(z\in K\) for a value of this ratio in residue.

Set \(r=y/d,\ H_j=c_j/c\). The degree-principal equations, before setting \(r=0\), have
\[
 A=1-r/2,\quad Y=2(A^2+z),\quad
 P=-2H_1rz-H_1Y-H_2r^2-(20-2r)(z+H_1r)/8+A,
\]
where \(Dy/d^2\) and \(Dw/d^3\) have principal values \(Y,P\). For the second equation the principal \(\mathcal C_3/k\) is
\[
 8cDw+16c_1yw+8dc_1Dy+8dc_2y^2+
 (20d-2y)(cw+dc_1y)-8cd^2(d-y/2).
\]
The normalized derivative \(\partial=D_{\rm pr}/d\) acts by
\[
 \partial r=Y-rz,\quad \partial z=P-2z^2,\quad
 \partial H_j=r(H_{j+1}-H_1 H_j).
\]
The normalized jets \(Q_j/(Q_0d^j),\bar Q_j/(\bar Q_0d^j)\) start at one and are obtained by iterating \(\partial+2+H_1r+jz\) and \(\partial+z-2+jz\), respectively. This recurrence and the entire raw monomial support are used to compute the principal polynomial of each residual, over the rationals. All positions factor out as units. This calculation does not differentiate the specialized solution with \(y=0\); it first forms the full residual polynomial and only then specializes its value.

Setting \(r=0\) gives five polynomials in \(H_1,H_2,z\) from \(W_{11},H_{03},H_{30},W_{12},W_{21}\). For example the normalized \(W_{11}\) polynomial after dividing by \(8\) is
\[
 -16H_1^2(z+1)+H_1(16z^2-40z-44)+8z^2-65z+26.
\]
The ideal of the five has a verified lift of 1 in \(\mathbb Q[H_1,H_2,z]\). Thus they admit no residue, including the specialization \(c+2c_1=0\). [Face generator](proj6_one_position.py), [all five polynomials](proj6_one_position.txt), [exact lift and product](proj6_one_certificate.py), [transcript](proj6_one_certificate.txt).

Together the velocity-divisor classification and the three exclusions exhaust complex position surfaces. No hypothesis of reality is needed for the proposition.

To reproduce the certificates, run each linked Python generator from the repository root via the assigned lane runner. For the two irregular-product transcripts use `proj6_cylinder_faces.py` and `proj6_cylinder_faces.py --remaining --depth 3`. The upper bound at infinity uses the unaltered X75 input and exact velocity-principal ideal identities in its linked source.
