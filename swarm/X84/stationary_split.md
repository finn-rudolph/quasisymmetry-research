# Two finite transverse jets of the same stationary conic

**Correction, 5 December.** Both roots at \(p=2,m=7/5\) fail tangency at \(q^6=A^2/X^2\). The finite jets below are valid through \(q^5\). Counting them as surviving descendants and stopping at that precision was premature. The referee proved the exclusion at every \(\omega_F\ne4\) in both stationary orientations. [Second review, verdict 2](REVIEW_2.md).

Fix \(h_F=-1\), all other profile coefficients zero, and \(\beta=1\). At the generic position divisor normalize \(v(t)=1\). Take \(p=2,\ m=7/5,\ t=q^5\), and the unforced conic whose stationary position is \(c\). Both position residues are algebraically independent. Write
\[
 E=q^{10}D,\qquad X=q^7x,\qquad V=q^{10}Dd,\qquad
 P=q^{10}Dc,\qquad z=q^{20}D^2c .
\]
Here \(X,V,c,d\) are units, and \(P,z\) have positive valuation. The parameters of the fast chart are \(L=q^5,\ A=q^3X,\ F=4qX^2\). In particular the forcing vanishes on the original conic, since \(p-m=3/5>1/2\). A finite extension adjoining \(q\) is harmless. All the bounds below also apply if the actual ramification is greater.

**At this one profile, with this same \(p,m\) and the same two leading velocities, the second normal equation splits.** The two simple components require different pole orders of \(Dc\). Each admits full rational differential jets in two independent residue positions through degree five in \(q\).

## The divided equation

The complete normalized \(C_3,W_{11}\) give the field components \(EV,Ez\), using the pivots \(8c,32d\). The scaled ordinary jets are obtained from \(J_{k+1}=EJ_k-k(E\log q^{10})J_k\). On the stationary configuration the \(W_{31}\) coefficient of \(z\) is \(-192V^3/d^2\), a unit. Its formal implicit solution will be denoted \(z=Z(q,P)\). The coefficients are rational functions of the actual units \(c,d,V,X\), regular on this unit chart. The field and equations can be formed before substituting their actual values.

At \(q=0\) there is an identity for arbitrary \(P\). Give \(c,d,P,V\) the derivatives
\[
 P,\qquad V,\qquad P^2/c,\qquad -2PV/c-dP^2/c^2 ,
\]
respectively. Then \((P/c)'=0,\ (cd)''=0\). All thirteen \(q=0\) rows vanish identically under this field, as the checker verifies with no truncation in \(P\). Uniqueness in \(W_{31}\) therefore gives \(Z(0,P)=P^2/c\). In particular the effective row \(R=H_{30}(q,P,Z(q,P))\) is divisible by \(q\) as a formal series in \(q,P\). This division also holds in the valuation completion at positive \(v(P),v(q)\).

The quadratic part is the first nonzero homogeneous term of \(R/q\) in the two remaining small quantities. It is
\[
 (R/q)_{[2]}=-\frac{4X^2}{3c^2}\,P\left(4P+\frac{qX^2}{V}\right).
\]
It follows first that \(P=O(q)\). If \(v(P)<v(q)\), the coefficient of \(P^2\) is a unit and all remaining terms have higher valuation. Consequently \(z=O(q^2)\). On writing \(P=qw\), the same computation gives
\[
 \frac{Z(q,qw)}{q^2}=\frac{w}{c}\left(w+\frac{X^2}{4V}\right)+O(q),\qquad
 \frac{R(q,qw)}{q^3}=-\frac{4X^2}{3c^2}w\left(4w+\frac{X^2}{V}\right)+O(q).
\]
The two residues of \(w\) are \(0\) and \(-X^2/(4V)\), with units understood in residue. In the columns \(z/q^2,w\), the corresponding normal determinants of \(W_{31}/q^2,H_{30}/q^3\) are \(+256V^2X^4/(c^2d^2)\) and its negative. Each root therefore has a unique further normal solution at fixed actual units to any prescribed finite precision. Compatibility with the differential equations must still be tested. On the zero root, the solved \(P\) starts with \(-3cXq^3/2\); on the other root it starts with \(-X^2q/(4V)\). [Raw normal calculation](conic_split.py), [lane trace](conic_witness_lane.txt), [referee-engine trace](conic_witness_review.txt).

## Full differential jets on both components

Work in \(\mathbb Q(c,d)[q]/(q^6)\), with \(c,d\) independent. Set the leading coefficients of \(X,V\) equal to one in both examples. Use the derivation
\[
 E=P\partial_c+V\partial_d+
       \tfrac25q\big(q^{10}(c+d)-q^3X\big)\partial_q .
\]
It preserves every power of \(q\) and induces \(\partial_d\) on the residue field. Thus \(c\) is a transcendental differential constant. The coefficient construction integrates in the varying position \(d\) over \(\mathbb Q(c)\). The \(q^k\) coefficient of \(EX\) or \(EV\) determines \(\partial_dX_k\) or \(\partial_dV_k\) from earlier coefficients. Every primitive used here is rational; the checker tests the primitive by differentiating it.

| Residue of \(P/q\) | Explicit \(P\) modulo \(q^6\) | Pole order of \(Dc=q^{-10}P\), in units \(v(t)=1\) |
|---|---|---|
| \(0\) | \(-3cq^3/2+35c^2q^5/2\) | \(7/5\) |
| \(-1/4\) | \(-q/4-cq^3/6+9dq^4/10+(1/16-77c^2/6)q^5\) | \(9/5\) |

The displayed leading rates also differ in their effect on \(V\). On the first component \([q]EV=-1/(2c)\), and on the second \([q]EV=0\). The full \(X,V\) polynomials for both branches are in the transcripts. These jets include the centre term \(A=q^3X\) and the speed term \(L=q^5\).

For a direct check, compute all derivatives of \(c,d\) from this derivation on the two-variable residue field. For each complete raw row divide by its smallest monomial power \(5i-7a-10j\), where \(t^ix^a\) is the scalar monomial and \(j\) is its total ordinary-jet order. This final check uses the individual raw monomials independently of the normal-graph calculation. All thirteen resulting residuals vanish modulo \(q^6\). So does the scaled centre-slope equation
\[
 EX=-\tfrac{19}{5}q^3X^2+\tfrac{14}{5}q^{10}(c+d)X
      +q^{17}\big(-1+2\beta q^5(c-d)-\beta^2q^{10}\big).
\]
Deriving a checked residual by \(E\) preserves this congruence. The direct check also verifies that \(\beta\) drops out of these orders, so the same finite jets work for any nonzero \(\beta\), including \(\beta=i/4\) for real \(w_0=1\). The field \(\mathbb Q(c,d)(q)\) used for the witnesses has ramification five over the base \(t\) divisor.

**Interpretation after review.** A fixed stationary orientation gives two simple roots with the same \(p,m,\bar X,\bar V,h_F\). Their different \(Dc\) pole orders satisfy the displayed finite equations. The next determined tangency coefficient excludes both, so this valuation has zero surviving descendants. [Tangency calculation](REVIEW_2.md), [original conic](fast.md).

**Evidence.** Exact, internally checked. Run `swarm/sw run X84 swarm/X84/conic_witness.py lane` and again with `review`. Both runs generate the two normal determinants, integrate the coefficient field, and check the full raw rows with their own Frenet generator. Their outputs agree byte for byte. [Finite-jet checker](conic_witness.py), [lane output](conic_witness_lane.txt), [referee-engine output](conic_witness_review.txt).

## A nearby valuation fails

At the same fixed profile take \(p=2,\ m=4/3,\ t=q^3,\ X=q^4x\). Now \(A=q^2X,\ L=q^3,\ F=4qX^2\). The same pure-conic identity, \(W_{31}\) pivot, and divided quadratic give the same two residue rates and \(P=O(q)\). Solve \(W_{31}\) through degree seven in \(q,P\), and solve \(H_{30}/q^3\) at the two simple roots through degree four in \(q\). This fixes \(P\) modulo \(q^6\). Use the resulting \(P,z\) in the field for \(c,d,X,V\), and recompute the ordinary jets directly. The first nonzero \(C_3\) coefficient is at degree four. It is \(-112cdX^2\) on the zero root and \(700cdX^2/9\) on the other. Both are units. The known precision of the normals suffices because \(E\) preserves \(q^6\) and their lower coefficients vanish identically in the units. This excludes the stationary-\(c\) configuration at this fixed profile and these orders. Reproduce with `swarm/sw run X84 swarm/X84/conic_split.py review 7 3` and again with `lane`. [Lane calculation](conic_near_lane.txt), [referee-engine calculation](conic_near_review.txt).
