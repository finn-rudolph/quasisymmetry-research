# The bounded-centre critical level curves

**CLAIM.** At a generic position prime in the bounded-centre critical case of [the leading classification](critical_faces.md), no level curve with both moving velocities survives the first transverse equations. This includes the explicit residue family with both velocities equal to \(1/8\). The undifferentiated level-five rows and the differentiated level-six tensor give independent obstructions on that family. The two axial crossings have a separate first-order alignment condition.

Use the valuation normalization \(v(t)=1\), \(E=tD\), \(U=Ec, V=Ed, Z=EU\). In residue \(c,d\) are algebraically independent over the complex ground field and \(x,g\) belong to the constant field of the induced derivation. On the remaining leading component,
\[
 U=(c+g)/(8d),\qquad V=(d-g)/(8c),\qquad
 J=(c+g)(d-g)/(cd),\qquad EJ=0.
\]
Unadorned variables in residue identities denote their residues.

## Curves off the intersections

Use the actual normal coordinates \(L,n\) of the leading classification. The \(H_{30},W_{30}\) rows have a unit minor in \(L,n^2\) away from \(g=d-c,-c,d\). The valuation estimate there gives \(L,n^2\in t\mathcal O\), including when \(n\) has fractional order. For the \(W_{31},H_{40}\) first compatibility determinants remove the factors that are units on this stratum. The remaining two polynomials both have degree five in \(c\), with leading coefficients \(4d+x+2g\) and \(68d+19x+46g\). They are ordinary polynomials in \(c,d\) and the constants, so all lower coefficients stay bounded at any finite value of \(d\). [Exact coefficient and factor checks](critical_curve_certificate.txt), [generator](critical_curve_certificate.py).

For \(g\ne0\), the assumed stratum has \(J\ne0,1\). Solve its level curve over the residue constants:
\[
 d=\frac{g(c+g)}{(1-J)c+g}.
\]
Since \(Ec\ne0\), \(c\) is transcendental over that constant field. The determinants vanish identically as rational functions of \(c\). Divide each by \(c^5\) and evaluate at infinity, where \(d_\infty=g/(1-J)\). Subtracting nineteen times the first equation from the second gives \(8(g-d_\infty)=0\), which forces \(J=0\). For \(g=0\) use \(K=1/c-1/d\). It is a nonzero residue constant because \(c,d\) are algebraically independent. Here \(d=c/(1-Kc)\) has nonzero limit \(-1/K\). The same subtraction would force that limit to vanish. These cases exhaust the regular normal minor, including the \(g=0\) part of \(J=1\).

## The diagonal crossing

For \(g=d-c\), \(U=V=1/8, Z=0\). The minor from the preceding argument vanishes. Instead write all eleven level-five-or-lower equations as \(R_i=p_i+tq_i+O(t^2)\) in the actual bounded variables. Put \(r=d/c, z=cZ\), and write \(p_i=c^{w_i}\bar p_i(r,U,V,z)\) with weights in row order
\[
 (-2,0,0,0,-3,-3,-4,-4,-4,-4,-4).
\]
The row order is \(H_{30},\ldots,H_{33},W_{30},W_{31},H_{40},\ldots,H_{44}\). Compute polynomial syzygies of the eleven zeroth polynomials over the rational function field of \(r\). The script introduces a dummy independent parameter \(f\); it can be specialized at any rational value avoiding the finitely many coefficient poles, since the inputs and displayed vector are independent of \(f\). Each syzygy is checked by direct multiplication before evaluating at \((1/8,1/8,0)\). The evaluated syzygy space has rank nine and contains the vector with three nonzero entries
\[
 H_{30}:1,\quad H_{43}:16r^2-16,\quad
 H_{44}:-32r^2/3+64r/9-32/3 .
\]
The variable \(r\) is transcendental, so coefficients in its rational function field lift as regular elements at the prime. Take the corresponding polynomial syzygy, multiply its entries by \(c^{-w_i}R_i\) and sum. The zeroth terms cancel as a polynomial identity in the actual coordinates. Division by \(t\) followed by reduction gives the pairing of this vector with \(c^{-w_i}q_i\) in residue. Its value is \(-c^2/6\). This excludes the diagonal at every profile for every ramification index. [Exact evaluated vector and pairing](critical_diagonal.txt), [product and rank checks](critical_syzygy.py), [short coefficient replay](critical_diagonal.py).

For the independently normalized tensor obstruction \(\Psi\), its zeroth layer is in the zeroth level-five ideal. Subtract its two exact polynomial lifts before dividing by \(t\). The first necessary equation on this same curve is
\[
 \beta(r-1)(r^2-16r+12)+24g(x^2-h_F)r(25r^2+2r+58)=0 .
\]
Here \(Er=(1-r)/(8c)\ne0\); \(r\) is transcendental over the residue constants. The constant coefficient is \(-12\beta\ne0\). On the two axial strata the same test forces \(x=-6d\) if \(g=d\), or \(x=-6c\) if \(g=-c\). The tensor expansions keep the motion of the quartic basis and freeze recovered lower profiles on their constancy locus. [Tensor derivation and first defects](critical_psi.md), [explicit lift matrix](critical_psi_multipliers.txt).

Reproduce after regenerating the Bishop level-six export. Run `swarm/sw run X78 swarm/X78/critical_curve_certificate.py` and `swarm/sw run X78 swarm/X78/critical_diagonal.py`. The tensor commands are given in [the tensor calculation](critical_psi.md).

## The two axial crossings at second order

After the first layer the remaining alignments are \(g=d,\ x=-6d\) and \(g=-c,\ x=-6c\). Write the actual six normalized level-five rows \(H_{30},W_{30},W_{31},H_{40},H_{41},H_{42}\) through \(t^2\). A stored vector of six polynomials cancels their constant layers. Its product with each of the five distinct profile contributions to the first layer belongs to the ideal of the constant layers. Lifting each such product gives an explicit first correction to the stored vector. Its pairing with the actual equations is therefore divisible by \(t^2\) by polynomial identities *before* passing to residue. The proof permits displacements of arbitrary fractional order from either axial crossing.

On either residue, collecting powers of the two algebraically independent positions gives, with \(Y=h_F(\ell_{GG}+\omega_G^2)+\ell_{FF}\),
\[
 8\omega_F-37=0,\qquad 96Y+168\omega_F-313=0,\qquad
 384Y+728\omega_F-1473=0 .
\]
Subtract four times the middle equation and seven times the first from the last to obtain \(38=0\). The reflected evaluation gives the same coefficients in reversed position order. [Divided-syzygy proof](critical_axis_obstruction.md), [explicit polynomial vector](critical_axis_vector.txt), [raw-row verification](critical_axis_certificate.py), [both evaluations](critical_axis_certificate.txt).

**Conclusion (CLAIM).** Under the preceding critical leading classification, \(p=1\) is impossible at a generic position prime of a dominant threefold whenever \(x\) is bounded. This concerns every fixed profile on the guarded chart and every ramification index. It leaves the \(p=1\) cases with polar centre and the supercritical scales open.
