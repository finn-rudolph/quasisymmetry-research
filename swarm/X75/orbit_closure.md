# The cubic differential identities and transverse boundary divisors

Work on the complexified moving-orbit chart of [X73's fiber argument](../X73/fibers.md). Fix the seven lower constants, use the eight-dimensional frame quotient, and restrict to the cubic guard \(K\bar K Q\bar Q w_0(Da)(Db)\ne0\). All ranks below are state ranks at fixed lower constants. The arguments are internally checked and unrefereed.

## A uniform height-three bound and a two-dimensional set of upper profiles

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

In particular, for real elliptic lower constants outside the explicit exceptional loci of X73, every such transverse divisor over infinity must be of alternative 2. If a subsequent Laurent-series obstruction excludes that alternative for a given set of profiles, every prime over infinity in every such smooth model of a surviving closure must be invariant under the saturated foliation. For curves the prime is a point and the saturated foliation is transverse there. In higher dimensions invariant polar divisors are possible for a general rational foliation. For example \(D=x\partial_x+\lambda y\partial_y\) on the two-dimensional torus has Zariski-dense leaves for irrational \(\lambda\) and preserves the generic divisor \(x=\infty\) of \(\mathbb P^1\times\mathbb P^1\). The descent therefore imposes a boundary condition without proving algebraicity of every orbit.
