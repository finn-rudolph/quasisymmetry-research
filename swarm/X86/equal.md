# Equal rates at and above the half-wall

Work at the prime and with the normalizations of [X84's intermediate chart](../X84/intermediate.md). Put \(E=tD\), \(A=tx\), \(T=t\), \(z=t^2D^2c\), and \(U=tDc,\ V=tDd\) for the full functions. Here \(\bar U=\bar V=1/8,\ F=0,\ \omega_F=4\). The coefficients below are regular at the generic independent positions. Throughout this section the radial equation reads \(H_{30}^{\rm reg}=(4/3)K_0A^3/T\).

## The radial term at \(K_0\ne0\)

Use \(k=(U-1/8)/c,\ b_0=z-kU,\ n=V-1/8+kd\). At \(A=T=0\) ordinary differentiation of the two solving rows \(C_3,W_{11}\) gives
\[
 c'=U,\quad d'=V,\quad U'=z,\quad V'=w=((U+V)/8-2UV-dz)/c,\qquad
 z'=((1/8-2V)z-Uw)/d .
\]
These equations give \(k'=b_0/c,\ n'=w+dk'+kV,\ b_0'=z'-k'U-kz\). Both \(n,b_0\) vanish on the exponential base. The \(W_{30}\) derivative in \(n\) at the origin is \(-(c-d)(c+d)/(128c^3d^2)\). Solve \(W_{30}=0\) for \(n\) as a formal function of \(k,b_0,A,T\), with both position variables retained. All uses of this graph need only finitely many terms in the completed valuation ring.

On its static restriction \(A=T=0\), both \(W_{31}\) and \(H_{30}^{\rm reg}\) are divisible by \(z b_0^2\). Indeed, at \(z=0\) the affine solution \(V=U/(16U-1)\) belongs to the graph and every static row vanishes. At \(b_0=0\) the exponential base \(n=0\) gives the same vanishing, and the two-by-two minors in \(n,b_0\) with \(W_{30}\) vanish identically in \(k\) there. This gives the second power of \(b_0\). The factors \(z=b_0+k(1/8+kc)\) and \(b_0\) are relatively prime in the formal power series ring. The homogeneous cubic term of \(W_{31}\) is
\[
 -96c^2 b_0^2(8b_0+k)/((c-d)(c+d)).
\]
Thus \(W_{31}/(zb_0^2)\) is a unit even at the crossing. The identical static divisibility, including its multiplicity along the full exponential base, is checked in [the lane rows](static_equal_lane.txt) and [the review rows](static_equal_review.txt) by [this script](static_equal.py).

It follows that on the \(W_{30}\) graph there exists a regular \(Q(k,b_0)\) such that \(H_{30}^{\rm reg}-QW_{31}\) is zero at \(A=T=0\) for **all** small displacements. On that graph both rows also have zero linear coefficient in \(A\) at \(k=b_0=0\) for arbitrary profiles. This follows directly from [the unrestricted first-row calculation](../X84/critical_equal_review.txt), since the change from fixed \(F\) to a displacement of \(V\) has unit Jacobian there. Therefore on any solution
\[
 H_{30}^{\rm reg}\in A(k,b_0,A,T)+T\mathcal O .
\]
As \(T=o(A)\), this is \(o(A)\). For \(1/2\le m<2/3\), \(v(A^3/T)=2-3m\le v(A)=1-m\), in contradiction with \(K_0\ne0\). The argument includes unbounded \((r-1)/A,z/A\) and \(m=1/2\).

## The double direction at \(K_0=0\)

The same static field gives a shorter way to retain the first centre term. In raw ordinary jets, including unconstrained accelerations, set \(M=c'd'\). The identities
\[
 3H_{30}+2 C_3''=32M'',\qquad W_{31}-C_3'''=-32M'''
\]
hold for the static rows. In particular \(3H_{30}'+W_{31}+C_3'''=0\) is a polynomial identity, checked in [both](static_moments_lane.txt) [row tables](static_moments_review.txt) from [the raw jet terms](static_moments.py). Since \(C_3\) vanishes identically on the solving field, the physical \(J=E H_{30}+W_{31}/3\) has **no pure static term at any order**, before or after solving \(W_{30}\).

Put \(v=16U-2\). X84 computed the entire fourth weighted term of \(J\) after the \(W_{30}\) solve with weights \(w(v,z,A,T)=(1,1,2,4)\). It is \(-64Az^2/3\), and every lower term vanishes. The physical field was used in [both](../X84/critical_equal_project_review.txt) [row tables](../X84/critical_equal_project_lane.txt). On the prospective double direction \(v=O(z),\ A=o(z^2),\ T=O(A^2)\). All remaining terms of \(J\) contain either \(A\) or \(T\) by the static identity. Terms linear in \(A\) after the displayed one are \(O(Az^3)\). The other terms are \(O(A^2+T)=o(Az^2)\). Hence \(J/(Az^2)\) has residue \(-64/3\), a contradiction. This excludes the entire double direction under the stated bounds, including X84's deeper \(A=o(z^4)\) locus. Combined with X84's bounded and simple-direction exclusions (accepted in outline), this settles the equal-rate case at \(K_0=0\), \(m\ge1/2\). Both new deductions are internally checked local claims.
