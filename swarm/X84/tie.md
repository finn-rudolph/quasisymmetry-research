# The full forced supercritical face

**CLAIM with exact support and transverse calculations, internally checked.** At a generic position prime let \(p>1,\ m=p-1/2,\ \omega_F\ne4\). Normalize \(v(t)=1\) and put \(\partial=\overline{t^pD},\ X=\overline{t^m x}\). Then \(F_0=(4-\omega_F)X^2\) is a nonzero differential constant. The only leading configurations are two affine positions or one stationary position with a quadratic partner. In the two-affine case the transverse equations further require \(p=3/2,\ m=1\). The stationary-quadratic case is still open.

## Classification directly in the full Frenet rows

An ordinary position monomial with power \(t^i x^a\) and total jet index \(j\) has lower weight \(i+a/2-p(a+j)\). For each of the thirteen rows, select the largest \(a+j\), then the least \(i+a/2\) among those monomials. The check at \(p=1\) against every input term proves that the selected face holds throughout the open half-line \(p>1\). Here \(t^pDt/t\) vanishes in residue, so each weighted position jet reduces to its ordinary \(\partial\)-jet. [Complete faces](super_faces.txt), [support check](super_faces.py).

Write \(q=cd,\ J=dc'-cd',\ M=c'd',\ K=c''d'-c'd''\), with primes denoting \(\partial\). The \(C_3,W_{11},H_{30}\) faces give
\[
 q''=-F_0/8,\qquad J''=0,\qquad q^{(4)}-2M''=0 .
\]
In particular \(q=g\ell^2+a,\ \ell'=1,\ g=-F_0/16\ne0\), by completing the square in the additive coordinate obtained from \(q'\). Also \(J=b\ell+b_0\) with constant \(a,b,b_0\). Then \(M=((q')^2-J^2)/(4q)\) is a rational function of \(\ell\) bounded at infinity. As \(M''=0\), it is constant. The \(W_{30}\) face gives \((dc^{(4)}-cd^{(4)})'=0\). Since \(J^{(4)}=(dc^{(4)}-cd^{(4)})'+2K''\), it follows that \(K''=0\).

If \(M=0\), one position is stationary; \(q''=-F_0/8\) forces the other to be quadratic. If \(M\ne0\), both \(c''d,cd''\) are constants, by \(q'',M,J'\). Write \(A_0=c''d\). Since \(M'=0\),
\[
 K=2c''d'=A_0(q'-J)/q .
\]
The right side is a proper rational function, so \(K''=0\) forces \(K=0\). Both positions are affine and their nonzero rates \(U,V\) satisfy \(16UV=-F_0\). Direct substitution verifies that each of the three resulting shapes satisfies all thirteen initial rows and the listed differential combinations. This upgrades the forced model of X78 to a classification from the unmodified rows. [All substitutions](tie_models.py), [output](tie_models.txt), [prior model](../X78/irregular_position.md).

## First and second transverse orders of the affine family

Use a scale \(e\) held constant through every differentiation, subsequently evaluated at \(t^p\). Set \(T=t,L=e/t,A=ex,\ U=eDc,V=eDd,\ z=e^2D^2c\). Put
\[
 F=(4-\omega_F)A^2/T,\qquad n=F-L(U+V)+16UV .
\]
On the proposed affine branch \(n,z,A,L,T\) have positive valuation, \(U,V\) are units, and \(v(T)=2v(A)=1\). Treat \(L\) as a coefficient for the Taylor expansion in \((n,z,A,T)\); in the differential field do still differentiate \(L=e/t\). The exact derivatives of \(T,L,A,F\) are those given in [fast.md](fast.md). The raw \(C_3,W_{11}\) solve successively for \(e^2D^2d,e^3D^3c\) with unit position pivots. The zeroth coefficients in all the rows used below vanish identically for every \(L\) upon \(n=z=A=T=0\).

The \(W_{30},W_{31}\) normal minor in \(n,z\), up to position units and a nonzero constant, is
\[
 [192UV-16L(U+V)+L^2][512UV-24L(U+V)+L^2].
\]
It is a unit at \(L=0\). Taylor expansion first yields \(n,z=O(A)\). Solve these two equations for the linear corrections \(n=A n_1+O(A^2)\), \(z=A z_1+O(A^2)\) with the actual bounded \(c,d,U,V,L\) in \(n_1,z_1\). Those rational functions are regular at \(L=0\). The regular part of \(H_{30}\) then vanishes to first order in \(A\) for every \(L\), identically in the bounded coordinates; this identity is the zero three-column determinant for \(H_{30},W_{30},W_{31}\). Its only omitted Laurent term is
\[
 -\tfrac43 (2\ell_{FG}+\omega_F\omega_G)\,L A^3/T .
\]
[Exact normalization](fast_chart.py), [Laurent terms](fast_chart.txt), [first-order determinant](affine_chart.txt), [first normal solution](affine_lift.txt).

Remove the two remaining normal displacements of order \(A^2\) using the same two rows. At \(L=0\) the effective coefficient of \(T\) in \(H_{30}\) is zero; its effective coefficient of \(A^2\) is a unit. After multiplying by the normal minor, the common first-solution denominator squared, and position monomials, the latter polynomial is \(1503238553600\,U^4V^4\). The calculation differentiates in the full chart before reducing \(L\) to zero. Regular coefficients can then be specialized for this lowest nonzero order because all preceding cancellations are identities in \(L\). The only singular term is independent of the normal displacements, so the normalization leaves its relative coefficient nonzero. [Second-order checker](affine_second.py), [fast output](affine_second_fast.txt).

The order of the omitted term relative to \(A^2\) is \(v(L)-v(A)=p-3/2\). If \(p>3/2\), the nonzero \(A^2\) coefficient cannot be cancelled. If \(p<3/2\), the singular coefficient must vanish as a fixed-profile equation, after which the same \(A^2\) contradiction applies. Thus only \(p=3/2\) can survive for the two-affine configuration, and there \(2\ell_{FG}+\omega_F\omega_G\ne0\) is necessary.

Reproduce the calculations with the lane runner and the files super_faces.py, tie_models.py, affine_chart.py, affine_lift.py, and affine_second.py fast.
