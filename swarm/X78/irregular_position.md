# Tangential poles over the generic position divisor

**Proposition (exact calculation and argument, internally checked).** Let a fixed-profile level-five threefold dominate the positions. At a prime over the generic point of \(t=1/k=0\), write \(v(t)=1\), \(s=c+d\), \(y=c-d\), \(x=(a+b)/2\) and
\[
p=\max(0,-v(x),-v(Ds),-v(Dy)).
\]
Then \(p\ge1\). If \(m=-v(x)>0\) and \(m=p\), then \(m=p=1\), \(\omega_F=4\), and \(\ell_{FG}=-2\omega_G\). The constants are arbitrary, subject to the stated chart guard. The inputs on the degree of the threefold are [X75's uniform bound of 23](../X75/mixed_velocity.md) and, in the last low-center tie check, [this lane's bound of 17](proj6_projective.md). [Completion of the subcritical tie exclusions](irregular_ties.md)

The field at the prime has residues \(\bar s,\bar y\) algebraically independent and residue field finite algebraic over \(\mathbb C(\bar s,\bar y)\). Thus \(\bar y\) is transcendental over any subfield algebraic over \(\mathbb C(\bar s)\). A logarithmic derivation of order \(-p\) lowers values by at most \(p\). In this application one checks this in smooth local coordinates \(t^{1/e},s,y\) at a general point of the prime, taking a local root of the unit if necessary. The coefficient of the first coordinate divided by that coordinate is \(Dt/(et)=2(s-x)/e\). Equivalently use the tame completed extension of the generic position DVR.

Suppose first \(x\) is bounded and \(0<p<1\). The case \(p=0\) is [X75's regular-prime exclusion](../X75/regular_position_prime.md). In the following displays \(h=h_F\), \(f=h_{FF}\), \(o=\omega_F\), \(g=\omega_G\), \(\beta=k(a-b)/2\). The exact kinematics are
\[
Dt=2t(s-x),\qquad Dx=h-x^2+2\beta ty-\beta^2t^2.
\]
Use the polarized Frenet rows of [X75](../X75/alt1_faces.py), dividing each row by its highest pure curvature power \(\kappa^{d}\), with \(\kappa=\sqrt k\), and stripping its common \(i\) in a \(W\) row. Call the normalized rows \(C,W,W_{30},W_{31}\), with \(C\) from \(\mathcal C_3\) and \(W\) the level-four trace. Let
\[
F=(4-o)x^2-3xs-2hgx+5h-f .
\]
Their ordinary \(t^0\) parts in the differential polynomial ring on \(x,s,y\) have \(C_0=F-Ds\). The remaining terms of \(C\) have value at least \(1-2p\). Hence \(v(Ds)>-p\) and \(v(Dy)=-p\).

### Two small parameters

Take \(\mu=1/Dy,\ \lambda=tDy,\ E=\mu D,\ A=Es,\ B=-E\log\mu\), writing log derivatives as quotients. Both parameters vanish. The derivation \(E\) preserves the valuation and the maximal ideal, \(Ey=1\), and
\[
E\log\mu=-B,\quad E\log\lambda=B+2\mu(s-x),\quad
Ex=\mu(h-x^2+2\beta\mu\lambda y-\beta^2\mu^2\lambda^2).
\]
In particular \(B\) is bounded and \(E\) preserves every power of \((\mu,\lambda)\). To evaluate a monomial containing \(D^jz\), \(z=s,y\), use \(\mu^{-j}Z_j\), with \(Z_1=A,1\) respectively and \(Z_{j+1}=(E+jB)Z_j\). With \(t=\mu\lambda\), the rows \(\mu C,\mu^2 W\) become polynomials in the two parameters, the bounded variables and \(E\)-derivatives of \(A,B\). Their terms at \(\mu=\lambda=0\) are exactly \(-A,-2B\). These statements follow by the monomial substitution in the checker. In particular \(\bar A=\bar B=0\), \(\bar E\bar x=\bar E\bar s=0,\ \bar E\bar y=1\). The constants of \(\bar E\) in the residue field are algebraic over \(\mathbb C(\bar s)\): a second independent constant there would make this nonzero derivation vanish on a finite separable extension of a two-dimensional constant field.

The two equations therefore solve \(A,B\) as formal series in \(\mu,\lambda\) whose coefficients are polynomials in \(x,s,y,\beta\) and the fixed profiles. At each total degree, insert the previously found coefficients; add the residual of \(\mu C\) to \(A\), and half the residual of \(\mu^2W\) to \(B\). Each unevaluated correction to the two diagonal terms has an extra factor in \((\mu,\lambda)\), even after any \(E\)-derivative. This proves by induction that coefficients computed through degree \(n\) give equality with the actual \(A,B\) modulo \((\mu,\lambda)^{n+1}\) in the valuation ring. The same induction works in rectangular quotients by \((\mu^{i+1},\lambda^{j+1})\). Passing to the valuation completion is valid since both parameters have positive value. Algebraic dependence of their actual values over the residue field does not change any congruence.

Use the exact linear combinations
\[
P=W_{31}-DC+2(s+x)C,\qquad M=W_{30}-35W/4 .
\]
After the substitution the monomials of \(\mu^3P,\mu^3M\) have nonnegative parameter powers. Write \(P_{ij},M_{ij}\) for their coefficients at \(\mu^i\lambda^j\). The [coefficient checker](irregular_cone.py) uses exact rational arithmetic on the complete normalized rows produced by [the Frenet generator](irregular_jets.py). It verifies the following two portions of the series:

* For \(i=0,1\) and \(0\le j\le47\), both coefficient sets vanish. [Thin rectangle](irregular_thin.txt)
* At \(i=2\) the first \(P\)-coefficient is \(P_{21}=-4x-8s\), the first \(M\)-coefficient is \(M_{22}=-176x-640s\). The coefficient \(M_{30}=M_*(x,s,y)\) is affine in \(y\) with derivative \(8s(x-3s)\). Further diagonal coefficients used below are checked in the [small rectangle](irregular_cone.txt).

The proof uses only the stated finite rectangles and valuation bounds.

### Speeds at most \(k^{1/2}\)

For \(0<p\le1/2\), \(r=\lambda/\mu=t(Dy)^2\) is bounded. Use the expansion at \(\lambda=\mu r\), collecting in \(\mu\), which gives
\[
\begin{aligned}
Ds&=F-4r+O(\mu), & Dr&=-2sr+O(\mu),\\
P&=P^{(0)}(x,s,r)+\mu P^{(1)}(x,s,y,r)+O(\mu^2),\\
M&=M_*(x,s,y)+\mu M^{(1)}(x,s,y,r)+O(\mu^2).
\end{aligned}
\]
Here \(Dr\) follows from the logarithmic formulas and \(B=\mu(x-2s)+O(\mu^2)\). We use \(O(\mu^j)\) for an element of \(\mu^j\) times the valuation ring. For every such remainder \(D=\mu^{-1}E\) lowers this power by at most one. The polynomial \(P^{(0)}\) is X75's [mixed cubic](../X75/regular_position_prime.md) minus \(4(x+2s)r\), with variables \(x,s\). The residues \(\bar x,\bar s,\bar r\) are constants for \(\bar E\). Because \(M_*\) is affine and \(\bar y\) is transcendental over those constants, \(\bar x=3\bar s\) and \(M_*(3s,s,y)=0\) identically as a polynomial for the given profiles. Thus \(M_*=(x-3s)J(x,s,y)\), where \(J(3s,s,y)\) is affine in \(y\) with coefficient \(8s\).

From \(P^{(0)}=0\) on the residue, \(\bar r=R(\bar s)\), where
\[
R(s)=\frac{h^2g+3hos-33hgs^2+9hs-4fs-63os^3+205s^3}{10s}.
\]
The checker gives \([y^2]M^{(1)}(3s,s,y,r)=96sr\), with no higher \(y\) power. The residue of \((x-3s)/\mu\) is consequently \(-M^{(1)}(3s,s,\bar y,r)/J(3s,s,\bar y)\) with \(s,r\) replaced by their residues. Its affine growth as a rational function of \(\bar y\) has linear coefficient \(-12\bar r\). Applying \(\bar E\) to this rational function differentiates with respect to \(\bar y\). Also \(D\mu=-B\) has positive valuation. Thus the residue of \(D(x-3s)\), already independent of \(\bar y\) by the two position equations, equals the constant term at \(\bar y=\infty\) of that derivative, namely \(-12\bar r\).

One now has two necessary identities in the transcendental variable \(\bar s\). The first is \(h-x^2-3(F-4r)+12r=0\) after \(x=3s,r=R(s)\). The second is the residue of \(DP=0\). Its formula before that substitution is
\[
(h-x^2)P^{(0)}_x+(F-4r)P^{(0)}_s-2srP^{(0)}_r+P^{(1)}_y .
\]
The coefficients of \(s^2\) in the first and \(s^4\) in the second, in their Laurent expansions, are
\[
-3(207o-670)/5,\qquad 18(8919o^2-56310o+88700)/25.
\]
At \(o=670/207\) the second is \(-46120/529\). This excludes the whole range, including \(\bar r=0\).

### Speeds between \(k^{1/2}\) and \(k\)

For \(1/2<p<1\), \(\lambda/\mu\) has a pole. The possible contribution \(\lambda^{48}/\mu^3\) from the thin rectangle is \(o(\lambda^2/\mu)\): indeed \(p\le22/23\) by ramification, and \(46(1-p)>2p\). Terms with \(i\ge3\) are bounded. Consequently the leading \(P\) gives \(\bar x=-2\bar s\). For \(p<2/3\), the term \(\lambda^2/\mu\) of \(M\) tends to zero, so \(M_*=0\) would require \(\bar x=3\bar s\). For \(p>2/3\) the same term is polar, demanding \(176\bar x+640\bar s=0\). Both contradict \(\bar x=-2\bar s\).

When \(p=2/3\), the residue of \(\lambda^2/\mu\) is a nonzero constant for \(\bar E\) by the two log derivative identities. The \(M\)-residue is \(M_*(\bar x,\bar s,\bar y)+(-176\bar x-640\bar s)\operatorname{res}(\lambda^2/\mu)\). Its \(\bar y\) coefficient again demands \(\bar x=3\bar s\). This completes the proposition.

Reproduce the two coefficient rectangles from the repository root:

~~~sh
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_cone.py --mu 4 --lam 4
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_cone.py --mu 1 --lam 47
~~~

### An unbounded center with maximal pole order

Suppose \(m=-v(x)=p>0\). In \(C\), the only term at order \(t^{-2p}\) is \((4-o)x^2\): \(Ds\) is \(O(t^{-p})\), and every positive-\(t\) term has slope-plus-jet order at most two. Hence \(o=4\). Put \(n=1/x,\ L=tx,\ E=nD,\ z=Ey\). The derivation \(E\) is logarithmically regular and \(Dn=1-hn^2-2\beta n^2ty+\beta^2n^2t^2\). In particular \(E\log n\to1,\ E\log t\to-2\).

**For \(0<p<1\)**, both \(n,L\) tend to zero. Use the same coefficient induction, now with unknowns \(A=Es,\ B=Ez\), and \(E\log L=2ns-2-Dn\). The successive scaled jets \(Z_j=n^jD^j s,n^jD^j y\) obey \(Z_{j+1}=(E-jDn)Z_j\), starting from \(A,z\). After \(o=4\), the exact rows \(nC,n^2 W,n^3 P\) have no negative powers in \(n,L\). At \(n=L=0\) the first two are
\[
-A-3s-2hg,\qquad -2B+4z+4\beta(\ell_{GG}+g^2).
\]
The [symbolic calculation](irregular_axial.py) determines from these and their next corrections
\[
n^3 P=(-8s-6hg)n+(-720s-480hg)L+O((n,L)^2).
\]
The linear coefficients here are polynomials in the full state, so an unknown first correction to the state does not enter the constant term. [Exact transcript](irregular_axial.txt)

If \(p\ne1/2\) one of the linear terms is strictly larger in pole order, forcing the varying residue of \(s\) to be constant. For \(p=1/2\) let \(R=\operatorname{res}(L/n)\). Then \(R=-(8\bar s+6hg)/(720\bar s+480hg)\). The residue equations give \(\bar E\log R=-4\) and \(\bar E\bar s=-3\bar s-2hg\). At \(\bar s=\infty\) this rational \(R(\bar s)\) tends to a nonzero constant while \((-3\bar s-2hg)R'(\bar s)\) tends to zero. This contradicts \(\bar E R=-4R\).

**For \(p>1\)** use the exact velocity-leading field from [X75](../X75/velocity_ends.md), specializing \(o=4\). In this argument \(a=g/K=x+\beta t\) and \(u,v,\eta\) denote X64's velocity coordinates. They have pole orders at most \(p,p,2p\), respectively: the quadrupoles have unit Frenet positions and \(J\) is the alternating contraction of their second jets. The normalized derivation \(D/a\) is logarithmically regular. Introduce \(U=(u+v)/a,\ Z=(u-v)/a,\ H=\eta/a^2\). Their residues obey X75's displayed normalized field with \(G=0\).

Here is the additional support test needed because the positions now vary with \(t\). In the section \(K=1,\bar K=1/t\), expand the barred slope factor as \(a/t+\delta\) and keep \(c,d\) as units. Use formal \(Q_j/(tc),\bar Q_j/(d/t)\) of velocity degree \(j\) and \(\eta\) of degree two. For each row let \(d_*\) be its highest velocity degree and \(q_*\) its unique \(t\)-exponent at that degree. For each monomial of degree \(d\) and \(t\)-exponent \(q\) the exact input supports satisfy
\[
q-q_*\ \ge\ d-d_*
\]
in \(Q_2,\bar Q_2,\operatorname{Im}(\bar Q Q_3)\) (the three flow exports) and both mixed \(W\) rows of level five. Thus, after normalization by \(t^{q_*}a^{d_*}\), every lower-degree term vanishes at this prime since \(p>1\). The lower-degree terms in the other kinematic equations vanish directly. The exact quotient flow therefore induces X75's principal flow in these normalized variables; differentiating the Bishop jets with \(D/a\) gives the same scaled higher-jet recurrence, since that derivation preserves the maximal ideal and \(Da/a^2\to-1\). This verifies the two mixed residue rows without assuming that the velocity-leading field applies automatically near the position boundary.

In \(\mathbb Q[U,Z,H]\) the two mixed rows at \(G=0\) and their first derivatives by their residue field give the reduced basis \(Z-2H,U,H^2\). The [support and basis checker](irregular_fast_axial.py) computes it from X75's exact principal-row generator. [Transcript](irregular_fast_axial.txt) Consequently \(u/a\) and \(v/a\) both tend to zero, so the induced derivation kills \(\bar c,\bar d\) and hence their entire finite separable residue extension. Yet \(t^p a\) is a unit with \((D/a)\log(t^p a)\to-2p-1\), a contradiction. If a rational root in \(t^p\) is needed, pass to a finite tame extension; its residue extension remains algebraic. This proves the asserted restriction \(p=m=1\).

The two center-pole checks are reproduced by

~~~sh
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_axial.py
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_fast_axial.py
~~~

### Complete list of possible slopes below one

Suppose \(0<m<p<1\). For \(o\ne4\) a necessary condition is
\[
p=m+\tfrac12,\qquad 0<m<\tfrac12.
\]
For \(o=4\) a necessary condition is either \(m=\tfrac12\) or \(p=(1+m)/2\). The four-term equation below gives the residue restriction on every tie, including their intersection. These conclusions hold at every generic-position prime in the proposition.

Here is a finite proof, using the degree bound only to limit the ramification denominators. Take \(\xi^e=t\), where \(e\le23\), put \(j=ep,\ i=em\) and set \(E=\xi^jD\), \(X=\xi^i x\), \(Z=Ey\). Both \(X\) and the positions are units; \(Z\) is bounded. The coefficient of \(x^2\) in the top of \(C\) forces \(o=4\) if \(2i>j\): the only competing orders are at most \(j\) and \(2j-e<j\) in units of \(\xi^{-1}\). With \(A=Es,B=EZ\), the identities for the substitution are
\[
\frac{E\xi}{\xi}=\tfrac2e(\xi^j s-\xi^{j-i}X),\quad
EX=\tfrac{2i}{e}\xi^j sX-(1+\tfrac{2i}{e})\xi^{j-i}X^2+
\xi^{j+i}(h+2\beta\xi^e y-\beta^2\xi^{2e}).
\]
Use \(Z_1=A,Z\) for the scaled derivatives of \(s,y\), then \(Z_{n+1}=(E-nj(E\xi/\xi))Z_n\). Since \(i<j<e\), the terms of \(\xi^j C,\xi^{2j}W\) of order zero have unknown-variable parts exactly \(-A,-2B\), with forcing \( (4-o)X^2\) in the former when \(2i=j\). When \(o=4\) or \(2i<j\), \(\bar A=\bar B=0\) and \(\bar Z\ne0\) by the maximality of \(p\). The same positive-order coefficient induction as above solves \(A,B\) in powers of \(\xi\). It is enough to compute to the first eligible order in \(\xi^{3j}P\). No \(X,Z\) or position coefficient is specialized.

The following table is shorthand for an initial equation: retain all terms in the applicable column with **smallest** \(t\)-order in the middle column, and require their sum to vanish. Here \(X,Z,s\) now denote residues, and \(g=\omega_G\). For \(o\ne4\) use rows 1 and 2. For \(o=4\) use rows 2 through 5.

| Row | \(t\)-order in the unscaled \(P\) | Reduced coefficient |
|---|---|---|
| 1 | \(-3m\) | \(4(4-o)X^3\) |
| 2 | \(1-m-2p\) | \(-4XZ^2\) |
| 3 | \(-2m\) | \(-(8s+6hg)X^2\) |
| 4 | \(1-4m\) | \(-(720s+480hg)X^4\) |
| 5 | \(2-3m-2p\) | \(-302X^3Z^2\) |

The [directional checker](irregular_weight.py) asserts equality of the whole first coefficient with the selected sum, checking vanishing at every preceding integer order. It enumerates all triples \(0<i<j<e\le23\) up to their common factor. Scaling a triple by an integer simply substitutes a power for \(\xi\), leaving the recurrence unchanged. For \(2i\le j\) it does the calculation both with symbolic \(o\) and after \(o=4\). The [first block](irregular_rays_low.txt) and [second block](irregular_rays_high.txt) check 305 and 2088 coefficient identities.

For \(o\ne4\) feasibility with \(2i=j\) is already inconsistent with the sole first row, since \(m<1/2\). Thus \(\bar Z\ne0\) whenever that case can survive. Rows 1 and 2 must tie, giving \(Z^2=(4-o)X^2\). For \(o=4\) all of rows 2–5 have individually nonzero coefficients because \(s\) is transcendental and \(X,Z\ne0\). Rows 4 and 5 shift the orders of rows 3 and 2 respectively by \(1-2m\). If \(m\ne1/2\), the smaller pair must tie, giving \(2p=1+m\). At \(m=1/2,\ p>3/4\), for example, rows 2 and 5 require \(X^2=-2/151\).

Reproduce the two blocks with

~~~sh
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_weight.py --all 3 12
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_weight.py --all 13 23
~~~

### Explicit boundary configurations at larger speeds

At \(m=p=1\), \(o=4\), set \(r=\operatorname{res}(ta)\), \(U=\operatorname{res}(u/a)\), \(V=\operatorname{res}(v/a)\), \(H=\operatorname{res}(\eta/a^2)\), with the same center notation as in the maximal-center case. The \(t^{-3}\) coefficient of the exact quotient output \(\Xi\) is \(-2r^3(\ell_{FG}+2g)\). Thus this wall requires \(\ell_{FG}=-2g\). The induced derivation \(E\) from \(D/a\) satisfies \(E\log r=-3,\ Ec=cU,\ Ed=dV\). In the residue field the function
\[
E(cd)-cd/2-(c+d+2hg/3)/(8r)
\]
is an \(E\)-constant. The [wall checker](irregular_wall_one.py) extracts all three remaining rational right sides \(EU,EV,EH\) by exact Laurent substitution and verifies the derivative of this expression is zero. The [transcript](irregular_wall_one.txt) gives the field at arbitrary lower profiles satisfying \(o=4\). This only imposes a field and a first integral; the complete fixed-profile system can impose additional conditions.

For \(p>1\), \(m<p\) (also allowing bounded \(x\)), write \(m_+=\max(0,-v(x))\). If \(p-m_+<1/2\), then \(2m_+>2p-1\ge p\); only \((4-o)x^2\) in \(C\) attains order \(-2m_+\), forcing \(o=4\). When \(o=4\) **or** \(p-m_+>1/2\), the residue of \(t^pD\) obeys X75's plane field at the two conics. Thus the only supercritical case outside this conclusion has \(p-m_+=1/2,\ o\ne4\). For the support check, a monomial of velocity degree \(d\), center exponent \(a_0\) and \(t\)-exponent \(q\), divided by \(t^{q_*-pd_*}\), has valuation at least
\[
(q-q_*)+(d_*-d)p+a_0(p-m_+).
\]
For general \(o\) the full input supports verify \(2(q-q_*+d_*-d)+a_0\ge0\) in the same two mixed \(W\) rows and three flow exports as in the maximal-center proof. For \(o=4\) the stronger bound without \(a_0\) was already verified. Every term of smaller velocity degree, and every term of principal degree having a center factor, vanishes on the stated strict regimes. The remaining principal terms, with \(a_0=0\), are independent of \(o\); this follows either by setting \(a=0\) in the explicit rows and field, or directly from the two [plane identities](irregular_fast_plane.txt). Put \(\mathcal U=\operatorname{res}(t^p u),\mathcal V=\operatorname{res}(t^p v), J=\operatorname{res}(t^{2p}\eta)\). The two mixed rows, after position units, are proportional to \((\mathcal U+3\mathcal V)C_1 C_2,(3\mathcal U+\mathcal V)C_1 C_2\), where
\[
C_1=-J+\mathcal U(\mathcal U+\mathcal V),\qquad C_2=J+\mathcal V(\mathcal U+\mathcal V).
\]
As \((\mathcal U,\mathcal V)\ne(0,0)\), one of these factors vanishes. For the first, writing \(\partial=\operatorname{res}(t^pD)\), \(Q=cd\), we have
\[
\partial \mathcal U=0,\quad \partial^2Q=0,\quad \partial c=\mathcal U c .
\]
The second exchanges the two positions. In particular, if both \(\mathcal U\) and \(\partial Q\) are nonzero, they are complex constants. In fact the field of \(\partial\)-constants could otherwise have transcendence degree one. Then \(Q\) would be an independent variable over that constant field, and \(c\) algebraic over the resulting rational function field. The derivation \(\partial/(\partial Q)\) would give \(d\log c/dQ=\mathcal U/(\partial Q)\), a nonzero constant; on the normalized curve the logarithmic differential has only simple poles whereas \(dQ\) has a multiple pole above infinity. Thus in the nonzero case the residue dynamics on \(c,Q\) are exactly translation in \(Q\) and exponential in \(c\), with constant coefficients. The two other possibilities have \(c\) or \(Q\) as first integral. These are necessary level-five leading configurations.

The [mixed rows on the conics](irregular_fast_plane.py) and the common-speed wall are reproduced by

~~~sh
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_fast_plane.py
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/irregular_wall_one.py
~~~

The same plane program with the option \(\texttt{--tie}\) also tests the **forced leading system** at the supercritical tie. In this test the displayed acceleration equations of X75's plane are supplemented by the common term \(\Gamma\) in \(\partial\mathcal U,\partial\mathcal V\), with \(\Gamma Q\) a nonzero constant. After rescaling the residue derivation by a constant in its field of constants, take \(\Gamma Q=1\). Then \(Q=L^2+A,\ \partial L=1\), \(\mathcal U=((1+C)L+B)/Q,\ \mathcal V=((1-C)L-B)/Q,\ J=C/Q\). The checker verifies these kinematic equations and substitutes them into the two velocity-principal mixed rows. Their coefficients in \(L\) give the basis \(B^2-C^2 A+A,BC,C^3-C\). This permits \(C=\pm1,B=0\), with one position stationary, or \(C=0,B^2=-A\), with both positions affine in \(L\). This [forced model computation](irregular_fast_tie.txt) gives no exclusion of the full forced branch. The subcritical theorem and the unforced conic proof do not use it.
