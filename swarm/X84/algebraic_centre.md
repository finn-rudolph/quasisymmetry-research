# The finite-curvature pole of the position sum on the algebraic-centre surface

Assume the conclusion of [the slope projection](slope_projection.md). Let \(L=\mathbb C(t,x)\), \(y=f s+g\), \(f=x_t/\beta\), \(g=(x^2-h_F+\beta^2t^2-2t x x_t)/(2\beta t)\). The irreducible surface is finite over \(L(s)\). Choose a prime over \(s=\infty\) with \(L\) in its residue field. This prime lies over generic finite curvature. Its use does not presume saturation or any boundary theorem there. All computations below are exact, internally checked.

## The limiting field

If \(f=1\) or \(f=-1\) in \(L\), one of the two metric slopes \(x\pm\beta t\) is constant identically. X73's stationary metric slope theorem excludes a moving orbit on this guard at level four. Hence assume \(1-f^2\ne0\) in \(L\). [One-slope theorem](../X73/one_slope.md).

Then \(Ds=O(s^2)\) at the prime. Otherwise let \(Ds\sim A s^d\) with \(d>2\) and \(A\ne0\) in a finite residue extension of \(L\). In the tame expansion over \(s^{-1}\) the term \(Ds\,\partial_s\) dominates \(2t(s-x)\partial_t\). Indeed differentiation of algebraic residue coefficients with respect to \(t\) preserves their \(s\)-order. As \(q=cd=((1-f^2)s^2-2fgs-g^2)/4\), \(D^2q\) has leading term \((1-f^2)(1+d)A^2s^{2d}/2\). The only quadratic highest-derivative part of \(C_3\) is \(8tD^2q\); the other terms have degree in \(s\) at most \(\max(2+d,3)\), strictly smaller. This contradiction bounds the speed.

Put \(E=D/s,\ u=\overline{Ds/s^2},\ v=\overline{Dy/s^2},\ z=\overline{D^2y/s^3},\ r=\overline{y/s}=f\). The field \(E\) preserves the valuation and its ideal, by the bound and the formula for \(Dt\). Its induced derivation \(\delta\) equals \(2t\,d/dt\) on \(L\), and \(\delta r=v-ru\). For \(S_j=\overline{D^j s/s^{j+1}}\), \(Y_j=\overline{D^j y/s^{j+1}}\) use the recursions
\[
 S_0=1,\quad Y_0=r,\quad S_{j+1}=(\delta+(j+1)u)S_j,\quad
 Y_{j+1}=(\delta+(j+1)u)Y_j .
\]
The highest forms of all the rows have one common power of \(t\) per row and no profiles. \(C_3\) gives \(S_2=r z-2u+2rv-u^2+v^2\). Differentiating it and using \(W_{11}\) solves for \(Y_3\) with coefficient \(8(1-r^2)\). This constructs the full leading field on \(r,u,v,z\). The checker verifies both solving rows by substitution. [Field and raw orbit rows](position_infinity.py).

## Constant ratio

If \(r\in\mathbb C\), then \(v=ru,\ Y_j=r S_j\). The first equation gives \(\delta u=-3u^2-2u\). After removing nonzero units the \(W_{31}\) row is \(u(12u^4+31u^3+30u^2+4u+8)=0\), whence \(u\) is constant. Of the two equilibria only \(u=0\) obeys the row. At \(u=0\), \(H_{30}\) requires \(r^2+1=0\). Thus \(x=k+\beta r t,\ r=\pm i\); its slope intercept \(k\) is complex constant. [Coefficient check](position_constant.py), [factorizations](position_constant.txt).

## Varying ratio

For transcendental \(r\), the complete intersection needed from the mixed and harmonic rows is the simple conic
\[
 u=rv,\qquad z=(4r^2+2)v-2r(r^2+1),\qquad v^2-4rv+2(r^2+1)=0.                 \tag{1}
\]
*Round 18's merge: the census argument that stood here (integer fibres \(2\le r\le2199\) against the Bézout bound \(13^3=2197\), [position_samples.txt](position_samples.txt), now historical) is replaced by M164's elimination (`swarm/M164/G_proof.md`; M164 REVIEW verdict 1, ACCEPTED, three engines).*

Clear \(1-r^2\) in the eight raw limiting polynomials and divide out common powers of that guard. Their degrees in
affine \((r,u,v,z)\) are \(7,10,8,13,13,13,13,11\). Substitution of (1) gives zero in all eight over \(\mathbb Q\).
Only \(H_{30},W_{30},W_{31},H_{41}\) are used below. So the argument also holds for the rows without \(H_{40}\).

Write \(H_{30}=\alpha z^2+\beta z+\gamma\). Here \(\alpha=-\tfrac{16}3(r^2-1)^2\) is a unit, and \(\beta,\gamma\in\mathbb Q[r,u,v]\).
Division in \(z\) gives
\[
 \alpha W_{30}\equiv A_{30}z+B_{30},\qquad \alpha W_{31}\equiv A_{31}z+B_{31},\qquad \alpha^2H_{41}\equiv A_{41}z+B_{41}
 \pmod{H_{30}},
\]
with all \(A,B\in\mathbb Q[r,u,v]\). The remainder of \(W_{31}\) factors as
\[
 A_{31}z+B_{31}=(r^2-1)^3(rv-u)\,(A'z+B'),\qquad A'=1024\bigl(5ru-(3r^2+2)v-7r(r^2-1)\bigr).
\]
For \(\Lambda=Az+B\) put \(N(A,B)=\alpha B^2-\beta AB+\gamma A^2\). Then
\(N(A,B)=A^2H_{30}-\Lambda(\alpha\Lambda-2\alpha B+\beta A)\), so \(N(A,B)\) vanishes wherever \(H_{30}\) and \(\Lambda\) vanish. Put
\(w=v^2-4rv+2(r^2+1)\). It is irreducible over \(\mathbb C(r)\), since its discriminant \(8(r^2-1)\) is not a square.

Let \(p\) be a common zero over an algebraic closure of \(\mathbb C(r)\). The three remainders vanish at \(p\), and
either \(u=rv\) or \(A'z+B'=0\).

- **\(u=rv\).** Here \(N(A_{30},B_{30})\) and \(N(A_{41},B_{41})\) become polynomials in \(v\). Both are divisible by \(w\), and
  their quotients by \(w\) are coprime over \(\mathbb Q(r)\). So \(w(v)=0\). Moreover \(w\) does not divide \(A_{30}(rv,v)\),
  so \(A_{30}(p)\ne0\) and \(z=-B_{30}/A_{30}\) is unique. Thus \(p\) is a point of (1).
- **\(A'z+B'=0\).** Then \(N(A',B')\), \(N(A_{30},B_{30})\) and
  \(A'B_{41}-A_{41}B'=A'(A_{41}z+B_{41})-A_{41}(A'z+B')\) vanish at \(p\). In the coordinates \(a=u-rv\) and \(v\), take
  \[
   R_A=\operatorname{Res}_v\bigl(N(A',B'),N(A_{30},B_{30})\bigr),\qquad R_B=\operatorname{Res}_v\bigl(N(A',B'),A'B_{41}-A_{41}B'\bigr).
  \]
  Both lie in \(\mathbb Q[r][a]\), with \(a\)-degrees \(46\) and \(34\), and both vanish at \(a(p)\). They are coprime
  over \(\mathbb Q(r)\). Indeed, the leading coefficient of \(R_A\) in \(a\) does not vanish at \(r=5\), and \(R_A(5,a)\),
  \(R_B(5,a)\) are coprime over \(\mathbb Q\). A common factor of positive \(a\)-degree would keep its degree at
  \(r=5\), since its leading coefficient divides that of \(R_A\). So this case has no point.

Hence the common zeros are exactly the two points of (1). The same specialization argument at \(r=5\) gives the
coprimality in the first case. [Certificate](../M164/cert/G_cert.py), [transcript](../M164/cert/G_cert.txt);
recomputed from the rows by sympy and, for the generic resultants, by Singular. The points are simple: already
\(H_{30},W_{30},W_{31},H_{41}\) have Jacobian rank three on (1) (M164 REVIEW, [`review/own_jac4.txt`](../M164/review/own_jac4.txt)). The argument holds over any field
of characteristic zero that contains \(r\) as a transcendental. So it also holds over the complex constants when the
profiles are arbitrary.

The residue field of this divisor is algebraic over \(L\). Its \(\delta\)-constants are \(\mathbb C\). With \(j=(v-2r)/(r-1)\), (1) gives
\[
 r=\frac{j^2+2}{j^2-2},\quad v=\frac{2(j^2+2j+2)}{j^2-2},\quad
 \delta j=jv .
\]
The rational function \(T_0=j+2+2/j\) satisfies \(\delta T_0=2T_0\). Hence \(t=C T_0\) with \(C\in\mathbb C^*\). Since \(dx=\beta r\,dt\) and \(r\,dT_0=d(j-2/j)\), \(x=k+\beta C(j-2/j)\). In particular
\[
 (x-k)^2=\beta^2(t^2-4Ct-4C^2).
\]
These are identities for the actual algebraic functions \(x,t\), since \(L\) embeds in this residue field. The limiting positions on the divisor and the position functions on the original surface have distinct roles in this step.

## First transverse layer excludes both families

Set \(\sigma=1/s\), \(U=\sigma^2 Ds\) as an actual coordinate, \(Y_0=\sigma y=r+\sigma g\), and use \(E=\sigma D\). For the moving family put \(T_0=j+2+2/j,\ Z_0=j-2/j,\ b_C=\beta C,\ G=(k^2-h_F-4b_C^2)/(2b_C)\). Then
\[
 x=k+b_C Z_0,\quad \beta t=b_C T_0,\quad
 g=G/T_0-2k(T_0+2)/(T_0 Z_0).
\]
In the constant family use \(j=t,\ r=i,\ T_0=j,\ b_C=\beta,\ G=(k^2-h_F)/(2\beta)\), so \(x=k+b_C rj,\ g=G/j+b_Cj\). Conjugating the rational coefficient calculation includes \(r=-i\).

In either family set \(n=U-u_0(j)\) where \(u_0=rv\) in the moving case and \(u_0=0\) in the constant case. Let \(\delta_0 j=jv\), respectively \(2j\). The exact field has \(Ej=(1-\sigma x)\delta_0 j,\ E\sigma=-U\sigma\). Normalize each row by its top power of \(s\) and its leading power of \(t\). The raw input at the next weight has only the factors \(x,\beta t\) in its coefficients. Solve \(C_3\) for \(En\) with coefficient \(4(1-rY_0)\), a unit. This chart gives the full first-order Taylor polynomials in \((n,\sigma)\) of the remaining equations. The field preserves this ideal. The \(n\) coefficient of \(H_{30}\) is nonzero as a rational function of \(j\), by the evaluations below, so \(n=O(\sigma)\) at every ramification index. Eliminate \(n/\sigma\) from the trace, \(W_{30}\), and \(W_{31}\) by taking their cross-products with \(H_{30}\). The resulting three equations are linear homogeneous in \(k,b_C,G\) and hold identically in the transcendental \(j\). At \(j=1\) their matrices have the following values.

| Family | \(H_{30}\) normal pivot | Determinant in \(k,b_C,G\) |
|---|---:|---:|
| Varying \(r\) | \(-144896/3\) | \(-12271867653150167126618669056/27\) |
| \(r=i\) | \(-256/3\) | \(1565704557953024/27\) |

Thus \(b_C=0\) is required in each family. This contradicts \(C\beta\ne0\) and \(\beta\ne0\), respectively. The calculation expands rational coefficients at the regular point \(j=1\) through degree twelve in \(j-1\). Only two derivatives are needed to determine the pivot field and at most six to evaluate the rows, so discarded terms cannot affect the reported values. These evaluations test necessary identities of the actual algebraic centre functions over the whole parameter curve. [First-order solver and exact rank assertions](position_transverse.py), [determinants](position_transverse.txt).

**Conclusion (CLAIM).** There is no fixed-profile invariant surface on the guarded chart at \(h_F\ne0\), subject to the root and stationary-slope inputs stated above. The argument begins with an arbitrary such surface, including one lying in a larger invariant component. The separate coarse degree bound for a maximal surface is unnecessary here.

## A separate threefold consequence at the same finite-curvature divisor

On a dominant threefold select the generic \(s=\infty\) divisor over \(\mathbb C(t,r)\), now with \(r=y/s\) and with those two residues independent. Suppose \(x/s\) vanishes there and \(E=D/s\) preserves the valuation ring and its ideal. These assumptions also include bounded \(x\). The homogeneous conic computation still applies, since the inputs have centre power at most the gap below their maximal position weight, verified over all monomials. Thus the leading \(u_0,v_0,z_0\) obey (1) as functions of \(j\). It is unnecessary to integrate \(t,x\) or assume their first integrals are scalar on this divisor.

In actual coordinates set \(U=Ds/s^2,\ V=Dy/s^2,\ Z=D^2y/s^3,\ A=x/s,\ B=\beta t/s\). Lift \(j\) from the actual \(r\) using its algebraic parametrization on an étale local branch. The five small quantities are \(U-u_0(j),V-v_0(j),Z-z_0(j),A,B\). The ordinary chart equations include \(Ej=(V-rU)/r_j\), \(EV=Z-2UV,\ EA=-UA+2rB+O((A,B)^2),\ EB=(2-U)B+O((A,B)^2)\). The full \(C_3,W_{11}\) determine the two remaining field components by the same unit pivots. The three normal coefficients and the two forcing coefficients of \(H_{30},EH_{30},E^2H_{30},W_{30},EW_{30}\) have determinant \(16306921761159243628544/27\) at \(j=1\). Hence it is nonzero at transcendental \(j\). The smallest valuation of the five quantities then gives a contradiction, since \(B\) cannot vanish identically. This rules out the stated finite-curvature divisor on any threefold. The cases where \(x/s\) has a nonzero limit or a pole, or \(D/s\) fails to preserve the valuation and its maximal ideal, remain to be decided. [Exact first-order matrix](threefold_position.py), [determinant](threefold_position.txt).
