# The bounded-speed curvature pole

Let \(X=\lim x\), and first suppose \(h_F\ne0\). Then \(X^2=h_F\ne0\).
Spatial dilation sets \(X=1\), while the constant
\(b=\beta/X^3\) in these units is kept free and nonzero. Write
\(t=k^{-1/2}\), \(\ell=Dk/k\), \(z=\beta/k-2i\tau\), and \(R=\lim\ell\)
in the resulting units. The possible speeds and spin orders are in
[X73's pole table](../X73/curvature_ends.md). Puiseux expansions in
\(t\) are allowed at the outset, on a finite cover if necessary.

## Bounded spin

**Proposition.** An algebraic level-five orbit with \(h_F\ne0\) cannot
have an alternative-1 curvature pole with bounded torsion.

**Proof.** The table gives \(R=1\) or \(2\); put \(Z=\lim z\). Use
\[
 D=-(\ell/2)t\partial_t,\qquad Dx=1-x^2+bzt^2.
\]
For \(R=2\) the second equation forces \(Z=0\): put \(x=1+u\).
A first term of \(u\) of order \(p<2\) is excluded by its coefficient
\((2-p)u_p\). At order two the left side of
\((D+2)u=-u^2+bzt^2\) has zero coefficient, so \(bZ=0\).

All three functions \(x,\ell,z\) have power series in \(u=t^2=1/k\).
Indeed, take the first exponent \(r\) outside the even nonnegative
integers in their Puiseux series. The preceding coefficients have
even exponents, and \(D\) preserves this lattice at all earlier orders.
Write \(A,U,V\) for the three coefficients at \(r\). The slope equation
gives \((2-Rr/2)A=0\), so \(A=0\). In the next table only nonzero
constant factors have been removed. The middle column comes from the
mixed cubic difference. The last gives the trace coefficient after
the other two give \(U=0\).

| \(R\) | Level three | Mixed cubic | Trace after \(U=0\) |
|---|---|---|---|
| 1 | \((r-6)U\) | \((r^2-8)U\) | \(r^2V\) |
| 2 | \((r-3)U\) | \(r(r-1)U\) | \(r(r+1)V\) |

To check the coefficients start with the Frenet quadrupoles
\(Q_\pm=(2x-\ell\pm(z+bt^2))/4\). The Bishop jet operator for
the respective components is \(D\pm(bt^2-z)\). At \(t^0\),
the values \(c_j\) and their first variations \(d_j\) obey
\[
 c_{j+1}=\mp Zc_j,\qquad
 d_{j+1}=(-Rr/2\mp Z)d_j\mp Vc_j .
\]
In each raw row select its largest \(\sqrt{k}\) degree before
evaluating the variation. The remaining relative powers of \(t\)
are even. Thus no smaller-degree term involving a previous jet
can enter the first non-even coefficient. The expansion proves the
table directly on the harmonic rows. [Program](alt1_indicial.py),
[first speed](alt1_indicial1.txt), [second speed](alt1_indicial2.txt).
The table forces \(U=V=0\) for every \(r>0\), a contradiction. In
particular this argument covers \(Z=0\) at either speed.

In \(u=1/k\) write \(\ell=R+\sum v_j u^j\), and write
\(z=\sum s_j u^j,\ x=1+\sum a_j u^j\). Then
\[
 (2-Rj)a_j=b s_{j-1}
   +\sum_{l=1}^{j-1}\big((j-l)v_la_{j-l}-a_la_{j-l}\big).
\]
At \(Rj=2\) retain the right side as an equation and leave \(a_j\)
free. The finite test uses this recurrence through \(j=3\), the raw
third-level equation, the fourth-level trace, two mixed cubic rows,
and two contractions of each of the degree-three and degree-four
\(H\) residuals. To specify the contractions, in the Frenet frame
put \(\zeta=P+T,\bar\zeta=P-T\); take the coefficients of \(P^n\)
and \(P^{n-1}T\). For the cubic \(W\) use only the two mixed
harmonics, since the pure residuals already vanish. All equations
retain the constant upper profiles. Reflection exchanges the two
quadrupoles and changes the signs of \(b,s_j\). Put \(s_j=b z_j\);
each polarized equation is exclusively even or exclusively odd in
\(b\), which is checked termwise. Divide odd equations by the unit
\(b\), write \(B=b^2\), and adjoin \(B\,i_B-1\). Linear elimination
uses exclusively nonzero rational pivots. The remaining ideal over
\(\mathbb Q\) has Gröbner basis \([1]\) at each of the two speeds.
[Jet generator and checker](alt1_jets.py), [speed one](alt1_r1q.txt),
[speed two](alt1_r2q.txt). The two commands are

    swarm/sw run X75 swarm/X75/alt1_jets.py 1 3 --time 30
    swarm/sw run X75 swarm/X75/alt1_jets.py 2 3 --time 30

The ideal has no complex zero, proving the proposition. \(\square\)
