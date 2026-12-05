# A bounded-centre surface prime at critical speed

**CLAIM, internally checked.** Let a polar prime on a fixed-profile surface have \(v(t)=1\), bounded \(x\), and units \(c,d\) of which at least one has nonconstant residue. Assume \(E=tD\) preserves the valuation ring and its maximal ideal and induces a nonzero derivation \(\partial\) on the residue field. This prime is impossible for every nonzero \(\beta\) and every ramification index. These hypotheses include the distinguished critical surface prime in [projection.md](projection.md) when both positions are units and the centre is bounded. The argument uses X78's C7 calculations. It needs only one varying residue. The proof below also explains the specialization of those computations.

Let \(K\) denote the residue function field of the surface divisor. It has transcendence degree one over \(\mathbb C\). The constants of \(\partial\) in \(K\) are exactly \(\mathbb C\), by separability, and \(\bar x=x_0\) is constant since \(Ex=t(h_F-x^2)+O(t^2)\). In residue let capitals \(U,V,Z\) denote \(Ec,Ed,E^2c\). Write \(r=d/c\). Throughout, barred coefficients are actual residues. All quoted eliminations in actual coordinates may be used before taking a residue.

## When the position ratio varies

The critical ideal of C7 is calculated over the generic position field. Its rows and their successive critical derivatives are homogeneous under rescaling the positions together, assigning weights \(1,0,-1\) respectively to \(c,d\) (both of weight one), \(U,V\) (both zero), and \(Z\) (weight minus one). The critical derivation lowers position weight by one. With \(d=rc,\ z=cZ\), divide each row by its power of \(c\). The resulting polynomials and the similarly normalized branch equations lie over \(\mathbb Q(r)\). Membership giving the radical containment there follows from its scalar extension to \(\mathbb Q(r,c)\) by faithful flatness. A nonconstant \(r\) is transcendental over \(\mathbb C\), so the resulting four-branch classification applies. [C7 critical ideal and branches](../X78/critical_faces.md).

On the affine branch set \(a=16U-1\). The full determinant of the two normal columns and the first forcing column of \(H_{30},W_{30},W_{31}\) is a nonzero Laurent position monomial times \((a-1)^2(a+1)^6\). The equations have errors of order strictly higher than the minimum order of the two normals and \(t\). Invertibility contradicts that minimum when \(a\ne\pm1\), including loci where an individually selected two-column minor vanishes. At \(a=-1\) both velocities vanish, contradicting the varying residue on a curve with nonzero derivation. At \(a=1\) the diagonal calculation applies. [Affine determinant](../X78/critical_affine.txt).

On the fourth branch \(c'=(c+g)/(8d),\ d'=(d-g)/(8c)\) with \(g\) constant, as is \(J=(c+g)(d-g)/(cd)\). For \(g\ne0\) and \(J\ne0,1\), the two normal minors in C7 are units wherever used: \(c+d\ne0\) since \(r\) varies, \(g=d-c\) would give \(J=1\), and stationary crossings give \(J=0\). Substituting \(d=g(c+g)/((1-J)c+g)\) into the two fifth-degree determinant relations works over the complex constants since \(c'\ne0\). The values at \(c=\infty\) require \(g/(1-J)=g\), a contradiction. When \(g=0\), the constant \(K_1=1/c-1/d\) is nonzero since \(r\) varies. The same two determinant relations at infinity require \(-1/K_1=0\). When \(g\ne0,J=1\), \(g=d-c\) and the velocities are both \(1/8\). On this diagonal and on the corresponding affine case, C7's polynomial syzygy over \(\mathbb Q(r)\) gives \(-c^2/6=0\). All its denominators in \(r\) are units. [Level-curve and diagonal certificates](../X78/critical_continuation.md).

The remaining first branch has \(V=0\), \(U\ne0\), \(d=d_0\in\mathbb C^*\) in residue. Its reflection interchanges the positions. Away from \(8dU=c+d\), the exact first normal solution gives \(32d_0U=4c+10d_0+x_0\). The second-order normal elimination is valid: its other nonunits to check are \(6d_0+x_0\) and \(4c+10d_0+x_0\), exactly the excluded crossing and zero velocity. The resulting equations are polynomials in the variable \(c\) with constant coefficients. The same coefficient extraction as in C7 gives \(18d_0+5x_0=0,\ h_F=1818d_0^2/25\). At the crossing \(g=d_0\), C7's first divided equation instead gives \(x_0=-6d_0\), and \(U=(c+d_0)/(8d_0)\). These deductions use no independence of two positions. The obstruction in the next section replaces C7's last step, which did require that independence. [First and second normal calculation](../X78/critical_faces.md), [first divided equation at the crossing](../X78/critical_continuation.md).

## When the position ratio is constant

Write \(d=kc\) in residue with \(k\in\mathbb C^*\) and \(c\) nonconstant. The first two critical rows give
\[
 8k(c^2)''=(1+k)c',\qquad (1-k)c''=0 .
\]
Indeed the trace is \(8(dc'-cd')''=(c-d)''\). If \(k\ne1\), \(c''=0\) and \(16kU=1+k\). At \(k=-1\) this would mean \(c'=0\). Otherwise the affine determinant above applies directly: \(16U-1=1/k\ne\pm1\). Its polynomial computation at arbitrary unit positions requires no generic ratio.

If \(k=1\), the first equation gives \(cc'=c/8+g\) for \(g\in\mathbb C\). Write \(s=c+d,\ q=cd,\ M=c'd'\). The critical row is \(H_{30}=2s'''/3-(16/3)(q^{(4)}-2M'')\). Since \(8q^{(4)}=s'''\), this gives \(((c')^2)''=0\). If \(g\ne0\), inserting \(c'=1/8+g/c\) in the left side produces a pole of order six at \(c=0\), with leading coefficient \(8g^4\). Hence \(g=0,\ U=V=1/8,\ Z=0\).

At this point the original diagonal syzygy over \(\mathbb Q(r)\) could have a pole at \(r=1\). Use global polynomial syzygies in \(r,U,V,z\) instead. Multiply every normalized zero-layer polynomial by \(r^{10}\) to clear negative powers of \(r\). The exact product of the generator row with its syzygy matrix is zero. At \(r=1,U=V=1/8,z=0\), the evaluated vectors span rank nine; one has \(H_{30}=1,H_{44}=-128/9\) as its only nonzero entries. Applying its polynomial lift to the full rows cancels the zeroth layer identically in the actual coordinates. After division by \(t\), the residue of the first-layer pairing is \(-c^2/6\), impossible. This permits arbitrary ramification and arbitrary approach of the actual ratio to one. [Global polynomial computation](surface_diagonal.py), [exact result](surface_diagonal.txt).

## The slope obstructs both stationary-position cases

In the two stationary cases \(c'=(c-c_*)/(8d_0)\) with constant \(c_*\). The differential equation \(\partial f=H(c)\) on the residue curve requires the differential \(8d_0 H(c)\,dc/(c-c_*)\) to be exact. If \(H\) is regular and nonzero at \(c_*\), this is impossible: the residue of that differential is nonzero there and stays nonzero at every place above it in the finite extension \(K/\mathbb C(c)\). An exact differential has zero residue.

On a finite tame extension write \(t=\pi^e\). The value group is discrete and
\[
 E(t^a)=2a\,t^{a+1}(c+d-x)
\]
for \(a\in e^{-1}\mathbb Z\). For a bounded residual unknown with derivative prescribed modulo a given power, successive division by a power of \(t\) and passage to residue therefore makes all coefficients below the first prescribed order differential constants whenever the previous scalar terms have had their derivatives accounted for. Only finitely many subtractions are needed at any of the cutoffs below. One does not need a differential section of \(K\).

First \(Ex=t(h_F-x_0^2)+o(t)\). Each coefficient of \(x-x_0\) below order one is a scalar; its derivative after multiplying by its positive power of \(t\) has order greater than one. At order one there must be a primitive of \(h_F-x_0^2\). Thus \(h_F=x_0^2\). Away from the crossing this contradicts \(1818d_0^2/25\ne324d_0^2/25\).

At the crossing \(c_*=-d_0,\ x_0=-6d_0\). Suppose \(x-x_0\) first has order \(\gamma\) strictly between zero and one, with scalar leading coefficient \(a_\gamma\ne0\). In the exact equation
\[
 Ex=t(h_F-x^2)+2\beta t^2(c-d)-\beta^2t^3 ,
\]
remove that scalar term and continue subtracting lower scalar coefficients up to order \(1+\gamma\). All subsequent scalar subtractions have derivative of order greater than \(1+\gamma\). At this order the required primitive has right-hand side
\[
 -2a_\gamma\{x_0+\gamma(c+d_0-x_0)\}.
\]
Its value at \(-d_0\) is \(-2a_\gamma(1-\gamma)x_0\ne0\). It follows that \(x=x_0+a t+o(t)\) for a scalar \(a\), including \(a=0\); scalarity follows from \(Ex=o(t)\). After subtracting \(a t\), the derivative at order two requires a primitive of \(2\{\beta(c-d_0)-a(c+d_0)\}\). All scalar terms of order strictly between one and two have derivative of order greater than two. At \(-d_0\) the right-hand side is \(-4\beta d_0\ne0\). For the reflected case exchange positions and replace \(\beta\) by \(-\beta\); the obstruction stays nonzero. This exhausts the critical chart under the stated surface hypotheses.
