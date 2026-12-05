# No affine pair on the forced tie

On a generic position divisor take \(v(t)=1,\ p>1,\ m=p-\tfrac12,\ o=\omega_F\ne4\). The accepted leading classification permits an affine pair or a stationary position with a quadratic partner. The affine pair is impossible for every \(p\) and every complex profile. The proof needs the two affine rates to be nonzero, as follows from \(16UV=-F_0\ne0\). [Leading classification](REVIEW.md), [its equations](tie.md).

## Why the two terms must balance

Put \(q=\sqrt t\), and freeze an auxiliary scale \(e\) during ordinary-jet differentiation. Substitute \(e=t^p\) afterwards. Write
\[
 L=e/t,\quad X=ex/q,\quad U=eDc,\quad V=eDd,\quad
 n=(4-o)X^2-L(U+V)+16UV,\quad z=e^2D^2c .
\]
Here \(q,L,n,z\) have positive valuation, and \(c,d,U,V,X\) are units. For the frozen derivation \(E=eD\), write \(s=c+d,\ H_{\rm s}=h_F+2\beta q^2(c-d)-\beta^2q^4\). Then
\[
 Eq=q(q^2Ls-qX),\quad EL=-2L(q^2Ls-qX),\quad EX=-q^2LsX+q^3L^2H_{\rm s} .
\]
In the calculation \(o=4-(n+L(U+V)-16UV)/X^2\). Differentiating this identity determines \(En\) once \(EV\) is known. The normalized original \(C_3,W_{11}\) determine \(EV,Ez\) successively, with pivots \(8c,32d\); inserting the results gives zero in both solving rows and in \(Eo\). All Taylor coefficients below are computed in \(q,n,z\) with \(L\) retained as an indeterminate. The raw normalization is that of the pure highest ordinary-jet term in each row. [Frozen-speed normalization](fast.md).

Define \(K=2\ell_{FG}+o\omega_G\) and remove the one Laurent term from the normalized \(H_{30}\) by setting
\[
 H=H_{30}+\tfrac43 KqLX^3 .
\]
The constant terms of \(W_{30},W_{31},H\) at \(q=n=z=0\) vanish identically in \(L\). The first two have normal determinant in \(n,z\)
\[
 -\frac{UV}{32c^3d^2}
 (192UV-16L(U+V)+L^2)(512UV-24L(U+V)+L^2).
\]
It is a unit as \(L\to0\). The augmented three-row determinant in \(n,z,q\) vanishes identically in \(L\). The two normal equations consequently give \(n,z=O(q)\) and determine their first and second corrections with coefficients regular at \(L=0\). To see the bound at arbitrary ramification, any smallest normal order below \(v(q)\) would give a nonzero kernel vector of the residue matrix. Subtract the solved corrections and repeat this argument for each subsequent order. The regular row \(H\) has no term of degree one after substitution, for every \(L\). Its effective coefficient of \(q^2\), evaluated at \(L=0\), is
\[
 -\frac{1400}{27}UVX^2 .
\]
It is a unit. The regular row therefore has valuation exactly \(2v(q)\), whereas \(H_{30}=0\) gives \(H=\tfrac43KqLX^3\). This requires \(K\ne0\) and \(v(L)=v(q)\), which is \(p=3/2\). The two raw engines give identical symbolic determinants and the same reduced coefficient. [Uniform checker](affine_uniform.py), [lane output](affine_uniform_lane.txt), [referee-engine output](affine_uniform_review.txt).

## The balanced value

Now use the actual derivation \(E=q^3D\). Set
\[
 X=tx,\qquad U=q^3Dc,\qquad B=\frac{(o-4)X^2}{16U},\qquad
 n=q^3Dd-B,\qquad z=q^6D^2c .
\]
Both \(U\) and \(B\) are units and \(q,n,z\) have positive valuation. With \(b=q^3(c+d)-qX\), the physical field is
\[
 Eq=qb,\quad EX=-3qX^2+2q^3(c+d)X+q^5H_{\rm s},\quad
 EU=z+3bU,\quad EB=B(2EX/X-EU/U),
\]
where \(H_{\rm s}=h_F+2\beta q^2(c-d)-\beta^2q^4\), \(Ec=U\) and \(Ed=B+n\). The scaled ordinary jets \(J_j=q^{3j}D^j f\) obey \(J_{j+1}=EJ_j-3jbJ_j\). In a raw monomial \(t^i x^a\) with total jet order \(j\), the power of \(q\) is \(2i-2a-3j\). Divide each complete row by its minimum such power. The normalized \(C_3,W_{11}\) solve for \(En,Ez\) with the same pivots. The resulting field preserves \((q,n,z)\).

The \(W_{30},W_{31}\) determinant in the new normals is \(-49152c^{-3}d^{-2}U^4B^3\). As above, one solves on the actual units through degree three modulo \(q^4\). The effective \(q^2\) coefficient of \(H_{30}\) is
\[
 -\frac8{27}X\big[175UBX+72UB\omega_G+18X^2\omega_G+9X^2\ell_{FG}\big].
\]
This allows the two contributions of the same order to cancel. Two further rows exclude even that possibility. Each vanishes through degree two as an identity, and their order-three coefficients are
\[
 [q^3]H_{41}=-\frac{805}{18}UBX^3(U/c-B/d),\qquad
 [q^3]H_{42}=-\frac{805}{18}UBX^3(U/c+B/d).
\]
Their sum forces the residue of \(U/c\) to vanish, a contradiction. The last computation uses no specialization of a profile or unit position.

**Evidence.** Exact calculations and a valuation deduction, internally checked. X78's ordinary sum/difference generator and the referee's independently constructed ordinary \(c,d\) generator are read separately. The normalized outputs agree throughout. The deduction awaits referee review. From the repository root use `swarm/sw run X84 swarm/X84/affine_uniform.py lane` and `swarm/sw run X84 swarm/X84/tie_balance.py lane 3`, each again with `review` in place of `lane`. The balanced checker calls the auxiliary rate \(B\) by the name `V`. [Balanced checker](tie_balance.py), [lane output](tie_balance_lane.txt), [referee-engine output](tie_balance_review.txt).
