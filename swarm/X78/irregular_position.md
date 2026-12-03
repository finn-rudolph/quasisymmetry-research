# Tangential poles over the generic position divisor

**Proposition (exact calculation and argument, internally checked).** Let a fixed-profile level-five threefold dominate the positions. At a prime over the generic point of \(t=1/k=0\), write \(v(t)=1\), \(s=c+d\), \(y=c-d\), \(x=(a+b)/2\) and
\[
p=\max(0,-v(x),-v(Ds),-v(Dy)).
\]
If \(x\) is bounded, then \(p\ge1\). The constants are arbitrary, subject to the stated chart guard. The input on the degree of the threefold is [X75's uniform bound of 23](../X75/mixed_velocity.md).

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
