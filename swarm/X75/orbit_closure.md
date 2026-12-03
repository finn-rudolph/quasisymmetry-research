# Dimensions of invariant orbit closures and their upper profiles

Work on the complexified moving-orbit chart of [X73's fiber argument](../X73/fibers.md). Fix the seven lower constants, use the eight-dimensional frame quotient, and restrict to the cubic guard \(K\bar K Q\bar Q w_0(Da)(Db)\ne0\). All ranks below are state ranks at fixed lower constants. The arguments are internally checked and unrefereed.

At each fixed \(w_0\ne0\), the invariant level-four locus has dimension at most three. Nonalgebraic level-five orbits can occur only over a set of upper profiles of dimension at most one, and their projections to \((1/k,c,d)\) must have dimension at least two. The proof first bounds the first three prolongations, then treats the possible position projections of any remaining four-dimensional component. The seven-derivative projective calculation also bounds the degree of the generic velocity fiber over the three positions.

## A uniform height-three bound for the first three prolongations

**Theorem.** Fix arbitrary complex lower constants and \(w_0\ne0\). In the seven-dimensional fixed-\(w_0\) frame quotient, every nonempty component of

\[
 Y_3=\{D\Xi_4=D^2\Xi_4=D^3\Xi_4=0\}
\]

has dimension four on \(K\bar K Q\bar Q\ne0\). Consequently the closure in six-dimensional upper-profile space of values supporting a moving level-five orbit has dimension at most three. For orbits of closure dimension at least two, the bound is two. More generally, for closure dimension at least \(r\ge1\) the bound is \(4-r\). In particular closure dimension greater than four is impossible.

Use X64's quotient coordinates \(t=1/k,a,c,d,u,v,\eta=iJ/(Q\bar Q)\), with \(tcd\) inverted, and \(\delta=w_0/(2i)\). The constant spatial dilation of [X73's proof](../X73/curvature_ends.md) scales \(\delta\) by the cube of the dilation factor and acts invertibly on the profiles, so it suffices to prove the result at \(\delta=1\) for **all** lower profiles. X64's [universal generator](../X64/lane/universal_r4.py) constructs the three primitive numerators \(P_1,P_2,P_3\), of respective \(\eta\)-degrees \(2,2,3\), removing only units. Write \(R_{ij}=\operatorname{Res}_\eta(P_i,P_j)\) with the specified degrees. The normalized top coefficient in \(P_3\) is denoted \(H\) below. The proof treats finite and infinite fibers of the projection dropping \(\eta\).

**Finite fibers.** A simultaneous root of the three polynomials implies the vanishing of all three resultants. We show that these have no common nonunit factor in \(\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v]\). First consider a possible common factor \(F\) of positive total degree in \((a,u,v)\). Use polynomial representatives for the factors after clearing torus monomials. Their degree in these three variables is unaffected by that clearing.

In universal characteristic-zero arithmetic, the three resultants have \((a,u,v)\)-total degrees at most \(14,17,20\) in the order \(12,13,23\). On the following two-parameter family one obtains these exact degrees in \(s\) already in their highest \(T\)-parts, and those three univariate top parts have gcd one over \(\mathbb Q\):

\[
 (t,a,c,d,u,v)=T(1,2+3s,3,5,7+11s,11+s).
\]

Indeed the ordinary highest state parts of each \(P_i\) with \(\eta\) of weight two are lower-profile-free. The degree in \(\eta\) is retained on this family, and the resultants of these parts are nonzero. Thus the resultant top parts are obtained by taking the indicated three Sylvester determinants. The three universal partial degrees are computed separately, expanding only their highest nonzero \((a,u,v)\)-degree layers. The counts and gcds throughout this proof are exact rational calculations. [Certificate](height_projections.py) and [transcript](height_projections.txt)

For any specialization of lower profiles, \(R_{12}\) therefore retains its full partial degree 14 on this family, both before and after taking its \(T\)-highest part. In a factorization every factor must retain its own partial degree under restriction, by additivity of degrees. In particular \(F\) would restrict to positive \(s\)-degree. Furthermore, since the \(T\)-highest part of this restricted product retains the same \(s\)-degree, its individual factors' highest \(T\)-parts again retain all their \(s\)-degree. Taking the highest \(T\)-parts of all three factorizations now gives a common positive-degree factor of the three top parts, contradicting the line gcd. The same proof applies to geometric factors, since the base constants are already complex.

It remains to rule out a common \(F\) depending only on \((t,c,d)\). The partial-degree-14 layer of \(R_{12}\) contains eleven \((a,u,v)\) coefficients that are independent of the lower profiles. Their gcd is precisely \(t^{14}c^{14}d^{14}\) up to scalar. This is a unit throughout the chart. Consequently no divisor of the base sixfold lies in the common zero set of the three resultants, which has dimension at most four. This proves the bound for the finite-\(\eta\)-fiber part, including degree drops of the individual \(P_i\).

**Infinite fibers.** Here all \(\eta\)-coefficients vanish. Write \(A=[\eta^2]P_1\) and \(B=[\eta^2]P_2\). X64 checked \(\partial A/\partial u=48t^3c^3d^3\), so \(A=0\) determines \(u\). The top \(\eta\)-coefficient of \(P_3\) is a torus monomial times

\[
 H=-184t^2cd+400tcd(d-c)+5(c-d).
\]

This is irreducible. As a quadratic in \(t\), its discriminant has a simple zero on \(c=d\) at a general point of the torus. It is therefore nonsquare in \(\mathbb C(c,d)\), and its leading coefficient is a unit in \(\mathbb C[c^{\pm1},d^{\pm1}]\). Gauss's lemma and localization give the claim. This removes one dimension from the fivefold remaining after \(A=0\).

The specialization \(B|_{A=0}\) is nonzero on the irreducible \(H=0\) divisor for every choice of the lower constants. To see this, use the ordinary total state scaling by \(T\). The highest part of \(H\) vanishes at \((t,c,d)=(1,3,173/50)\), and the leading parts of \(A,B\) are independent of the lower constants. At \((a,v)=(2,7)\), the leading equation \(A_{\rm top}=0\) has \(u=2107/150\). There \(B_{\rm top}=-1113379402565154789/1953125000\ne0\). Since \(\partial A/\partial u\) is exactly the monomial given above, the substitution of \(u\) in \(B\) commutes with taking highest parts at this point; its denominators are torus units. Divisibility by \(H\) would force the highest part to vanish there as well. Hence \(B=0\) lowers the dimension once more. The infinite-fiber base has dimension at most three, and restoring \(\eta\) gives dimension at most four.

The height theorem gives the reverse dimension bound for every nonempty component of the three-equation locus on the smooth sevenfold. Finally restrict to the cubic guard and map \(Y_3\) to \((\Xi_4,M,L)\). Every level-five orbit of closure dimension \(r\) gives a fiber of dimension at least \(r\). Stratification by fiber dimension gives the upper-value bounds. The proof neither requires that such fibers exist nor asserts that every positive-dimensional fiber carries a solution.

## How many independent Frenet positions must vary

**Theorem.** Let \(S\) be the closure of a level-five orbit of nonconstant curvature on the chart, and \(B\) the closure of its projection to the three positions \((t,c,d)\). If \(\dim S\ge2\), then \(\dim B\ge2\). If \(\dim S=4\), then \(B\) is the full three-dimensional position torus. The exclusions in this argument already hold on a level-four orbit with nonconstant curvature. The computations use the unreduced C3 and level-four rows. [Velocity-face certificate](position_curve.py)

Indeed \(y=Dt/t\) and the position velocities obey

\[
 a=c+d-\delta t/2-y/2,\quad u=Dc/c-\delta t-2(c-d),\quad v=Dd/d+\delta t+2(c-d).
\]

Thus \((a,u,v)\) and the three position velocities are invertible affine functions of each other over the position field. On \(S\), \(\Xi_4=h_{FFF}\) is quadratic in \(\eta\) with nowhere-vanishing top coefficient by [M126, Prop. 7.1](../M126/lane/result.md). So \(\eta\) is algebraic over the positions and velocities. At a general point of \(B\) the velocities belong to its tangent space because \(D\) preserves the ideal of \(S\). Hence \(\dim S\le2\dim B\), with equality implying a Zariski-dense set of velocities in the full tangent bundle of \(B\). We work over the function field of the smooth locus, so ramification or singular fibers of the position projection do not affect these conclusions.

### A position curve cannot carry a surface of orbits

Suppose \(\dim B=1,\ \dim S=2\). Its function field \(K\) is algebraic over \(\mathbb C(t)\) because \(t\) varies. Set \(E=t\,d/dt\) on \(K\). Then \(y\) is transcendental over \(K\) and \(Df=yEf\) for \(f\in K\). Level two gives \(Da=h_F-a^2-2\delta t c\). Substituting the expression for \(a\) above gives \(Dy=y^2/2+O(y)\) as a polynomial in \(y\). In the section \(K_0=1,\bar K_0=1/t\) the top terms of the Bishop quadrupole jets are \(t y^j C_j,\ t^{-1}y^j D_j\), where \(C_0=c,D_0=d\) and \(C_{j+1}=(E+j/2)C_j\), and likewise for \(D_j\). Indeed the frame twists \(\pm 2(a-2c)\) cancel the derivatives of \(t^{\pm1}\) at top degree.

Every coefficient of every residual polynomial in \(y\) vanishes. Put \(q=cd,\ L=cEd-dEc\). The highest coefficients of \(\mathcal C_3,W_{11}/i\) respectively give

\[
 (8E^2+2E)q=(\omega_F-4)/(4t),\qquad(4E^2+11E+7)L=0.
\]

For the \(H_{03}\) coefficient of \(y^4\), omit the nonzero factor \(-t^2/6\) and use \(c_j=E^j c,d_j=E^j d\). It gives

\[
 P=21c_1d+26c_1d_1+8c_1d_2+47c_2d+42c_2d_1+8c_2d_2+34c_3d+16c_3d_1+8c_4d=0.
\]

The barred equation exchanges \(c,d\). The full coefficients are in the [position-curve transcript](position_curve.txt). Solving the two elementary Euler equations gives, on a common finite cover,

\[
 q=A+B t^{-1/4}+C t^{-1},\quad C=(\omega_F-4)/24,\qquad L=H t^{-1}+J_0 t^{-7/4}.
\]

Since \(Ec/c=(Eq-L)/(2q)\) is an algebraic logarithmic derivative, it is bounded at every place over \(t=0\). Thus \(J_0=0\) and \(H=0\) when \(C=0\).

We first show \(B=0\). If \(A\ne0\) and \(B\ne0\), at \(t=\infty\) the limits of \(c,d\) are nonzero and their first corrections are both of order \(t^{-1/4}\), by the logarithmic derivative formula. In \(P\) the coefficient of the first correction in \(c\) contains the polynomial \(p(p+1)(2p+3)(4p+7)\) at \(p=-1/4\), nonzero. If \(A=0\) and \(B\ne0\), the limiting logarithmic slopes of \(c,d\) are both \(-1/8\). On equal leading exponents \(p\) the coefficient in \(P/(cd)\) is \(p(p+1)(4p+3)(8p+7)\), again nonzero. Both cases contradict \(P=0\).

If \(C=0\), then \(q\ne0\) is constant and \(L=0\), so both \(c,d\) are constant. If \(AC\ne0\), the log-derivative equation gives \(c=c_0 q^p,\ d=d_0 q^{1-p}\) for constant \(p\) (and nonzero proportionality constants). At the simple finite zero \(t=-C/A\) of \(q\), the most singular terms of \(P\) have total differentiation order four and are the highest part of \(8E^2(dE^2c)\). In an ordinary coordinate at this nonzero \(t\), their coefficient is a nonzero unit times \(p(p-1)(1-2)(1-3)\). Thus \(p=0\) or \(p=1\). If \(A=0,C\ne0\), then \(c,d\) are monomials in \(t\) with exponents \(p,r\) satisfying \(p+r=-1\). Direct substitution in \(P/(cd)\) gives \(3p(p+1)=0\). In every case, after a possible exchange, \(c\) is a nonzero constant and \(d=d_0+d_R/t\).

Now both \(t,y\) are independent. Determine \(Dy\) from the exact level-two equation for \(a\), differentiate the quadrupoles, and evaluate the raw equations. Two coefficients suffice:

\[
 [t^{-2}y^2](W_{11}/i)=72c d_R^2,\qquad [t^1y^0]\mathcal C_3=-4c d_0\delta^2.
\]

They force \(d\equiv0\), outside the chart. [Exact coefficients](position_affine.txt)

### A position surface cannot carry a four-dimensional closure

Suppose \(\dim B=2,\ \dim S=4\). All tangent velocities are then available over its generic position point. Set \(q=cd\). If \(q\) is algebraic over \(\mathbb C(t)\), vary the spin velocity by adding \(c\lambda,-d\lambda\) to \(Dc,Dd\) while keeping \(Dt,Dq\) fixed. Level two changes \(Dy\) by \(2(c-d)\lambda\), through the term \(2D(c+d)\). As \(D^2q=(Dy)Eq+y^2E^2q\), the coefficient of \(\lambda\) in the displayed M126 equation \(\mathcal C_3/k\) is

\[
 (c-d)(16Eq-1/t)+4\delta t q.
\]

Since \(\delta t q\ne0\), vanishing determines \(c-d\) algebraically over \(\mathbb C(t)\). Together with \(cd=q\) this contradicts \(\dim B=2\).

If \(t,q\) are algebraically independent, the position field is algebraic over \(\mathbb C(t,q)\). The variables \(Dt,Dq\) are independent velocity coordinates. Take the velocity direction \(Dt=0\) in the highest homogeneous parts. Level two shows the quadratic part of \(D^2t\) is a multiple of \((Dt)^2\): in differentiating \(a=c+d-\delta t/2-y/2\), the derivatives of \(c+d\) are only linear in the velocities. In the displayed \(\mathcal C_3\) of M126, the only term involving a second derivative of positions is \(8kD^2q\), and every other homogeneous quadratic term is divisible by \(Dt\), since the degree-one parts of the two slopes in \(g,\bar g\) are \(-y/2\). Thus the homogeneous part of the position-velocity field preserves the ray \(Dt=0\) with constant \(Dq\). On it the leading Bishop jets equal \(t(Dq)^j\partial_q^j c, t^{-1}(Dq)^j\partial_q^j d\), respectively; the frame twist is lower on this ray.

Write \(h=q\partial_q\log c\), and \(h_i=(q\partial_q)^i h\). The raw level-four rows give \(h_2=h_1\) from \(W_{11}\) and then \((h-h_1)(h-h_1-1)=0\) from \(H_{03}\), using \(h_3=h_1\). [Velocity-surface transcript](position_surface.txt) Therefore \(h=A+Bq\) with \(A\in\{0,1\}\), where \(B\) is constant for \(\partial_q\). Algebraicity of \(c\) over \(\overline{\mathbb C(t)}(q)\) forces \(B=0\), since its Euler logarithmic derivative stays bounded at infinity on an algebraic curve. Consequently either \(c\) or \(d\) is algebraic over \(\mathbb C(t)\) alone. Exchange the components if necessary so \(c=c(t)\).

The remaining position \(d\), and the velocities \(y=Dt/t,w=Dd\), are algebraically independent over \(\mathbb C(t,c)\). Use \(Da=h_F-a^2-2\delta t c\) to determine \(Dy\), then \(\mathcal C_3=0\) to determine \(Dw\) (coefficient \(8c/t\)). This latter acceleration is affine in \(w\). The coefficient of \(w^2\) in the remaining equation \(W_{11}/i\) is \(64(c+2Ec)\). The coefficient of \(w d^2\) is \(-(520c^2+320cEc+128(Ec)^2)/c\). After the first is imposed, the second equals \(-392c\ne0\). [Exact cylinder coefficients](position_cylinder.txt)

## The invariant locus has dimension at most three, uniformly

**Theorem.** For arbitrary complex lower constants and any fixed \(w_0\ne0\), let \(V=V(D^n\Xi_4:n\ge1)\) on the seven-dimensional frame quotient with \(tcd\ne0\). Then every component of \(V\) has dimension at most three. On the cubic guard, the closures of the sets of six upper profile values supporting moving orbits, nonalgebraic orbits and orbits of closure dimension three have respective dimensions at most **two, one and zero**. In particular the last set of upper values is finite. All these assertions are upper bounds including the empty set. They do not establish existence.

The infinite ideal is finitely generated by Noetherianity and preserved by \(D\). In characteristic zero its radical and minimal primes are preserved as well. For the radical this follows by differentiating \(f^m\) \(m\) times modulo the prime radical containing \(f\), where only \(m!(Df)^m\) can survive. Equivalently apply this argument locally at each minimal prime of the differential ideal; the localization preserves the derivation and its radical is that prime. Thus the field is tangent to every component. By the uniform height-three theorem each has dimension at most four. Suppose some component \(S\) has dimension four. Unlike an individual orbit closure it need not have constant \(\Xi_4\).

**Finiteness of the acceleration variable.** On every such invariant component \(\eta\) is algebraic over the positions and velocities. Otherwise \([\eta^3]P_3\) has to vanish, so \(H=(400tq-5)(d-c)-184\delta t^2q=0\) with \(q=cd\). In \(D^2H\) the \(\eta\)-coefficient is \((c\partial_c-d\partial_d)H\): the \(\eta\)-coefficients of \(Du,Dv\) are \(+1,-1\) and the remaining position-velocity equations are free of \(\eta\). Transcendence forces that coefficient to vanish. It is \(-(400tq-5)(c+d)\). Since \(H=0\) and \(\delta t q\ne0\), this forces \(c+d=0\). But the \(\eta\)-coefficient of \(D^2(c+d)\) is now \(c-d=2c\ne0\), a contradiction.

The proof in the previous section therefore gives \(\dim S\le2\dim B\), even with \(\Xi_4\) varying on \(S\). For \(\dim B=2\) the same argument excludes \(\dim S=4\) with one modification. On the independent \((t,q)\) surface the leading \(W_{11}\) still gives \(h=A+Bq\). Algebraicity of \(c\) forces \(B=0\); \(A\) is constant with respect to \(q\). In the section \(K_0=1\), \(\Xi_4\) is six times \(H_{03}|_{h_{FFF}=0}\) on the flow. On the ray \(Dt=0\) its velocity-degree-four part is a nonzero constant times \(t^2 A(A-1)(Dq)^4/q^3\). The homogeneous velocity field on this ray is \((Dq)\partial_q\), with \(Dq\) constant at this order. Thus \(D\Xi_4=0\) forces \(A(A-1)=0\). All subsequent cylinder tests use only \(W_{11},\mathcal C_3\). The dependent \((t,q)\) case used only \(\mathcal C_3\) from the outset. This excludes every four-dimensional invariant component projecting to dimension at most two. If \(t\) is constant on \(S\) but \(\dim B=2\), the positions \(c,d\) are independent. Set \(y=0\) identically; from \(Da\) the sum \(Dc+Dd\) is then determined by positions. This excludes a full two-dimensional velocity fiber in that case as well.

**Components dominating the three positions.** We bound the generic affine velocity fiber of \(D\Xi_4,\ldots,D^7\Xi_4\) by dimension zero through a projective hyperplane section. Normalize \(\delta=1\). Use \(j=J/(cd)\), so \(\eta=ij\), and the finite cover \(j=z^2\). At fixed position the four remaining coordinates are now \((a,u,v,z)\); homogenize with the fifth coordinate \(h\) in ordinary \(\mathbb P^4\). In the following argument \(h\) means the homogenizing variable only.

The universal velocity degrees of \(D^n\Xi_4\) are at most \(4+n\) when \(a,u,v,z\) have weight one. Indeed direct support maxima in the input \(Q'',\bar Q'',\operatorname{Im}(\bar Q Q'''),\Xi_4\) give bounds \(2,2,3,4\), with \(g,\bar g,Q',\bar Q'\) of velocity weight one and \(J\) of weight two. The position equations have degree at most one, the equations for \(a,u,v\) degree at most two, and the equation for \(j\) degree at most three. The Lie derivative thus raises the weight by at most one in the original \(j\) coordinates. Clear only position monomial denominators and homogenize to degree \(4+n\) *before* making any specialization. Let \(\mathcal I\) be the resulting ideal for \(1\le n\le7\).

**Universal boundary subschemes.** At \(h=0\) these equations are exactly the velocity-leading equations. With \(s=u+v\), the velocity-leading field and output satisfy, modulo \(a^2\),

\[
 Dt=-2ta,\quad Da=0,\quad Dc=cu,\quad Dd=dv,
\]
\[
 Du=\eta-us-as/4,\quad Dv=-\eta-vs-as/4,\quad D\eta=-s\eta+5a\eta/2,
\]
\[
 \frac{\Xi_{\rm lead}}{4cdt^2}=4(us-\eta)(\eta+vs)+a\{-2\eta u+2\eta v+u^3+7u^2v+7uv^2+v^3\}.
\]

Here the highest-velocity derivation preserves \((a^2)\), since its exact \(Da=-a^2\). The formulas follow from the rational flow export with every lower parameter retained before restriction. In particular they hold at arbitrary positions and all lower profiles. Modulo \(a^2\), the first derivative of the displayed output (including its prefactor) vanishes on each of the three subschemes

\[
 \eta=us+a(7u+v)/4,\qquad \eta=-vs-a(u+7v)/4,\qquad v=-u+2a/3.
\]

Each defining relation is also preserved by the displayed derivation modulo its own ideal together with \(a^2\); differentiating its left side minus its right side verifies this directly. Thus *all* the positive derivatives vanish on each subscheme. This is the source of the doubled structure on the boundary. [Exact formulas and three tangency checks](position_boundary.txt)

After \(\eta=iz^2\) these are two doubled conics and one doubled line in the boundary plane \(h=a=0\), with the doubles extending in the \(a\)-direction inside \(h=0\). A generic hyperplane meets their smooth and disjoint parts transversely, giving schemes of respective lengths \(4,4,2\). Hence on a dense open of hyperplane space there is a subscheme of length ten at infinity in every projective section, independent of the lower profiles and of the positions. Each double length follows in local coordinates by solving its smooth equation and the transverse hyperplane equation over \(\mathbb C[a]/(a^2)\).

**An upper bound of ten for a generic projective section.** Use the positions \((t,c,d)=T(1,3,5)\) and scale \((a,u,v,z)\) also by \(T\); this scales \(j\) by \(T^2\). Divide each homogenized row by its nominal highest \(T\)-power before specializing at \(T^{-1}=0\). By X73's [ordinary scaling](../X73/fibers.md), \(\Xi_4\) has ordinary weight eight and \(D\) increases it by one in these quotient coordinates. Its top field and top output are independent of the lower profiles. Clearing position monomials contributes only known powers of \(T\). Thus the specialization equals the independently homogenized positive derivatives of that constant-free top model, each to its universal velocity degree \(4+n\). The equality follows from the Lie derivative product rule; no initial ideal commutation is assumed. These seven polynomial generators define a closed projective family across \(T^{-1}=0\).

Intersect this model with \(a+2u+v+3z=7h\). At each of the primes \(65537,65521\), the projective slice has length exactly ten. The homogeneous cone intersected also with \(u=0\) has dimension zero, so that its projective subscheme there is empty; all points of the slice are in the \(u=1\) chart. The affine standard basis there has quotient vector-space dimension ten, unchanged after adjoining \(h=0\). The equality with ten is used here as an upper bound only. The calculation uses the checked-input Singular wrapper. [First prime](position_projective_positive.txt), [second prime](position_projective_second.txt), and [generator](height_projections.py)

For completeness, projectivity is essential to both transfers. For a projective family, a finite fiber has an open neighborhood in the base on which the morphism is finite: apply upper semicontinuity of fiber dimension followed by proper quasi-finite implies finite. On this open the fiber length is upper semicontinuous, by a finite-module presentation. Apply these statements first to the constant-free homogeneous equations over the localized Gaussian integers, whose special fiber is computed above, to obtain a characteristic-zero slice of length at most ten. Then apply them to the projective \(T^{-1}\)-family for **each fixed** lower vector. This gives, for some finite nonzero \(T\), a projective slice of length at most ten. In unscaled coordinates its hyperplane constant is \(7T\). One more application over the base of all positions and hyperplane coefficients gives length at most ten on a nonempty open of that base. It intersects the dense open of the ten universal doubled boundary points counted with multiplicity. Consequently the generic hyperplane slice at generic positions contains no affine points.

If a component dominating the positions had a positive-dimensional affine fiber there, a generic linear function on its affine velocity coordinates would vary. Its generic value is attained on that fiber, since the image is constructible and dominant in the affine line. Equivalently this follows over the position function field after adjoining algebraically independent hyperplane coefficients. The resulting generic hyperplane slice would have an affine point. The finite cover \(z^2=j\) does not change the dimension. This contradiction proves that no four-dimensional component dominates the positions, completing the bound \(\dim V\le3\). Mapping \(V\) to the six upper profile values on the cubic guard and stratifying by fiber dimension gives the claimed bounds.

**An explicit finite truncation.** The zero set of the first \(5547\) positive derivatives already has dimension at most three. Indeed the three universal polynomial numerators defining \(Y_3\) have state degrees at most \(14,18,22\) respectively. At a generic point of any four-dimensional component the localized \(Y_3\) has length at most \(14\cdot18\cdot22=5544\) by affine Bézout for isolated components of the expected codimension (equivalently intersect by four general hyperplanes first). In that local ring let \(I_n=(D\Xi_4,\ldots,D^n\Xi_4)\). Any equality \(I_n=I_{n+1}\) makes the localized ideal closed under \(D\), by the product rule and extension of the derivation to the localization. All later ideals then agree there as well. Since no four-dimensional component survives all derivatives, the chain following \(I_3\) strictly increases up to the unit ideal, reducing length by at least one each time. This removes every four-dimensional component by derivative 5547. The bound does not claim this many derivatives are necessary.

**What the finite generic-position fibers can still contain.** The full Hilbert polynomial of the seven-equation limiting projective scheme at \(65537\) is \(10n+173\); its section \(h=0\) has polynomial \(10n+55\). The universal subscheme given by the union of the three doubled components has polynomial \(10n-15\). Its equations have position-independent rational coefficients after adjoining \(i\); the same polynomial in characteristic zero follows either by these three complete intersections and their finite overlaps, or by the direct rational homogeneous ideal computation in the certificate. The constant gap 188 permits isolated points. For every fixed lower vector, at generic positions the affine fiber of these seven equations has scheme length at most 94 in the original velocity coordinates. Indeed in each homogeneous degree the rank of the coefficient matrix can only decrease under the two specializations used above, so the Hilbert function of the generic ideal is bounded above by that of the limiting finite-prime ideal. For all sufficiently large degrees, the known boundary curve contributes its polynomial and the disjoint affine points contribute their lengths. This bounds the affine length in the cover by 188. The cover \(z^2=j\) is finite flat of rank two on the affine chart. If one also fixes \(h_{FFF}\), the corresponding three polynomials (whole, boundary, universal union of the two *reduced* conics) are \(4n+124,4n+58,4n-2\), giving the sharper affine length bound 63. These numerical constants are bounds on degrees, independent of the characteristic-zero lower constants. [Full Hilbert comparison](position_hilbert.txt) and [fixed upper value](position_hilbert_fixed.txt)

In the same finite-prime limiting model, the residual support beyond the respective universal union consists only of the points with direction the \(a\)-axis, \(u\)-axis, \(v\)-axis, or \([0:1:-1:0:0]\). The \(a=1\) chart contributes length 20, of which 6 lies scheme-theoretically in \(h=0\). For the other points the program parametrizes each conic on \(u=1\) or \(v=1\), and the line on \(u=1\), using \(z\) as parameter. At a general smooth point the ideal of its doubled component has three generators \(h,w,a^2\), with \(w\) the transverse coordinate corrected to first order in \(a\). Their coefficients in each defining equation modulo the maximal ideal times \((h,w,a^2)\) are \(\partial_h f,\partial_w f,[a^2]f|_{h=w=0}\). Full rank generates the local ideal by Nakayama. The gcds of the rank minors on those three normalized charts are \(z^{10},z^{10},z^8\). The second chart at the omitted point has rank three on the line and smaller rank on both conics. With the zeroth equation included the corresponding conic gcds are both \(z^8\), using \(a\) instead of \(a^2\) in the local generators. These support locations refer to the reported finite-prime limit. Neither these local multiplicities nor the empty affine part in this particular limit prove emptiness of the generic affine fibers.

Adding derivatives eight and nine leaves the positive-order gap at 188 in the limiting test. The attempt to locate its finite residual support by the radical of an ideal quotient timed out after 240 seconds; the local normal-generator calculations above replaced it. At X64's full finite-field lower sample, the fixed-\(h_{FFF}=13\) computation gives \(4n+100\) in place of the limiting \(4n+124\), and the \(a\ne0\) chart has length four. Thus the entire limiting excess cannot be accounted for by one subscheme of the same Hilbert polynomial in every full fiber. [Ninth derivative](position_hilbert9.txt) and [full sample](position_hilbert_sample.txt)

## The equations defining the first-derivative locus

Write \(A=(1,a), B=(1,b)\). X73 recovers the binary cubic \(M\) by requiring that it reproduce the two mixed components \(P,T\) and their first derivatives evaluated with the profile cubic held constant. In particular the rational identity \(P=M(A,A,B)\) holds throughout the guard. Its derivative with \(M\) allowed to vary equals the frozen derivative plus \((DM)(A,A,B)\). The frozen derivative already equals \(DP\) by construction. Applying the same argument to \(T=M(A,B,B)\) gives the rational identities

\[
 (DM)(A,A,B)=(DM)(A,B,B)=0.
\]

Let \(A^*,B^*\) be the dual basis, \(U=(DM)(A,A,A)\) and \(V=(DM)(B,B,B)\). Since \(a-b\ne0\),

\[
 DM=U(A^*)^{\otimes3}+V(B^*)^{\otimes3}.
\]

Thus the first derivative locus \(Z=\{D\Phi=0\}\) is cut out *as a scheme* by the four scalar equations

\[
 G=(D\Xi_4,U,V,DL)=0.
\]

The two lists of equations generate the same ideal in the guarded coordinate ring. At fixed \(w_0\ne0\), the chart is a smooth sevenfold. By the height theorem every nonempty irreducible component of \(Z\) has dimension at least three. This lower bound by itself gives no moving orbit, since the field may be transverse to \(Z\).

For \(q\ge1\), the ideal generated by \(D\Phi,\ldots,D^q\Phi\) equals the one generated by \(G,DG,\ldots,D^{q-1}G\). This follows by differentiating the displayed tensor decomposition and by differentiating the contractions defining \(U,V\) for the reverse inclusion. At a zero of the ideals, the differentials of either list span the same subspace. Consequently the augmented rank on that locus can be evaluated using the seven \(d\Phi\) rows and four additional rows per prolongation.

## What a determinantal count measures

For \(q=1\) this gives a matrix with 11 rows and 8 columns at candidates, and for \(q=2\) it gives 15 rows. An unconstrained space of matrices of those sizes has rank-\(\le6\) strata of codimension 10 and 18, respectively. Equivalently fix \(w_0\), remove its row, restrict the domain to its tangent hyperplane, and ask for rank \(\le5\). These are dimensions of abstract determinantal varieties, with no claim of transversality in the state or parameter space. Away from \(DM=0\), differentiating the dual basis produces extra rows, so this correction need not apply at arbitrary points of \(E_6\) off the candidate locus.

On a moving solution one can further remove the known orbit direction. Where \(Dk\ne0\), the tangent space at fixed \(w_0\) splits into the span of \(D\) and a six-dimensional complement \(T\{w_0,k\text{ fixed}\}\). At a common zero through derivative order \(q+1\), all augmented rows through order \(q\) annihilate \(D\). Thus the full rank there equals one plus the rank of the rows of the six remaining upper profiles and \(G,DG,\ldots,D^{q-1}G\) restricted to that complement. If an orbit closure has dimension at least two, the latter matrix has rank at most five. This is a \((6+4q)\)-by-6 matrix, whose abstract rank-\(\le5\) condition has codimension \(1+4q\), equal to 5 and 9 for \(q=1,2\). This last count is *conditional* on the vanishing constraints through order \(q+1\). None of the counts establishes actual codimensions or an emptiness assertion. A point with a nonzero restricted six-row minor excludes a higher-dimensional orbit closure through it.

## Transverse divisors give ordinary Puiseux ends, in all dimensions

Let \(S\) be the irreducible Zariski closure of a moving orbit, of any dimension. The orbit derivation induces a nonzero rational vector field on \(S\). All the level-five identities hold in \(\mathbb C(S)\), since they hold on a Zariski-dense set. Suppose \(k\) varies. Choose a smooth proper model on which the rational map \(k\) to \(\mathbb P^1\) extends to a morphism. Let \(H\) be a prime divisor over \(k=\infty\). Saturate the line generated by \(D\) in the tangent sheaf. At a general smooth point of \(H\) this gives a nonvanishing regular local generator \(v\); explicitly one can clear coefficient poles and divide by the common local uniformizer power.

If \(H\) is transverse to \(v\) at its general point, choose a smooth point where this holds, away from all additional polar or indeterminacy loci of the finitely many state functions, residuals and guards. Its local complex analytic leaf is a smooth disc with parameter \(t\). The divisor uniformizer restricts to a simple zero, so every state function is meromorphic on the disc and \(k=t^{-N}\) times a holomorphic unit for some \(N>0\). After a holomorphic coordinate change \(t=k^{-1/N}\), all these functions have convergent Puiseux series in \(1/k\). The pullback of \(D\) is a meromorphic multiple of \(d/dt\), and where \(k\) varies it equals \((Dk)\,d/dk\). The disc therefore satisfies the hypotheses actually used in [X73's curvature-pole proof](../X73/curvature_ends.md). Its pole has one of the same three types; every restriction obtained in that proof for the relevant type holds at a general point of \(H\). A transverse divisor over \(k=0\) gives the [zero restrictions](../X73/small_curvature.md) by the same argument.

The [three local exclusions](result.md) now hold at every choice of constants. Thus every prime over infinity in every such smooth model of a surviving closure must be invariant under the saturated foliation. For curves the prime is a point and the saturated foliation is transverse there. In higher dimensions invariant polar divisors are possible for a general rational foliation. For example \(D=x\partial_x+\lambda y\partial_y\) on the two-dimensional torus has Zariski-dense leaves for irrational \(\lambda\) and preserves the generic divisor \(x=\infty\) of \(\mathbb P^1\times\mathbb P^1\). The descent therefore imposes a boundary condition without proving algebraicity of every orbit.
