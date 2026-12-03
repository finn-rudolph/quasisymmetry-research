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

## Spin of order \(\sqrt{k}\)

**Proposition.** An algebraic level-five orbit with \(h_F\ne0\) cannot
have an alternative-1 curvature pole with unbounded torsion. Together
with the preceding proposition this excludes alternative 1 at every
choice of constants with \(h_F\ne0\).

**Proof.** Put \(Z=\lim tz\ne0\). The pole table requires \(R=4/3\)
with \(Z^2=4\), or \(R=2\). The sign of \(Z\) at fixed \(Z^2\) can
be chosen by the sign of the square root in \(t\). The first task is
to control Puiseux denominators in \(x,\ell,tz\).

Fix a proposed additive semigroup of allowed exponents containing the
nonnegative integers and take a first exponent \(r\) outside it.
In the slope equation the forcing term \(bt(tz)\) has an explicit
factor \(t\). As \(4/R\) is an integer, the coefficient of \(x\) at
\(r\) vanishes. Write \(U,V\) for the corresponding coefficients in
\(\ell,tz\). We use the third-level equation, the fourth-level trace,
and both mixed \(W\) equations. For the indicial calculation use
[X73's exact intrinsic substitutions](../X73/curvature_pole.py) with
\(\beta=1\), keeping \(X\ne0\). The leading value of \(\ell\) in
those units is \(RX\). For \(E=k\,d/dk=-(t/2)\partial_t\), the
variations of \(E^{j+1}\log\ell\) and \(E^{j+1}\log z\) are
\[
  (-r/2)^{j+1} U/(RX),\qquad (-r/2)^{j+1} V/Z.
\]
Extract each row's highest \(t\)-pole order after performing these
intrinsic substitutions. The matrix of its first variation is the
coefficient system at that order plus \(r\); earlier exponents and
explicit integer powers cannot sum to \(r\). The coefficient matrices
are in the [first](alt1_spin43.txt) and [second](alt1_spin2.txt)
transcripts. Their two columns have the common ratio of \(X\)-weights
visible in each row; row and column scalings reduce them to \(X=1\).
This use of \(X=1\) in the indicial matrix does not constrain \(\beta\)
in the subsequent jet ideal.

For \(R=4/3,\ Z=2\), the mixed sum plus \(21/4\) times the trace
gives \(8(r-1)V/9=0\); the trace then gives \((2r+1)U=0\).
All exponents are therefore integers.
For \(R=2\), form the six \(2\)-rowed minors and invert
\(Zr(r-2)(r-3)\); none of these factors can vanish at an exponent
outside the proposed semigroup. Exact elimination places in the ideal
\[
 (2r-3)(5r-3)(4r^2-8r+7)(6r^2-10r+3).
\]
The latter two factors have no positive rational roots. At \(r=3/2\)
the minors imply \(Z^2=1\); at \(r=3/5\) they imply \(Z^2=4\).
[Indicial computation and exact membership checks](alt1_fastspin.py).
Hence for \(Z^2\notin\{1,4\}\) all exponents are integers. For
\(Z^2=1\) they belong to the semigroup generated by \(1,3/2\), and
for \(Z^2=4\) to that generated by \(1,3/5\). In each case the
conclusion follows by applying the first-exponent argument with that
semigroup; repeated resonances can generate only sums already in it.

For the finite test now scale \(X=1\) and keep \(b\ne0\) free.
For each of these exponent lattices put \(\ell=\sum v_i t^{i/d}\),
\(tz=\sum s_i t^{i/d}\), \(x=\sum a_i t^{i/d}\), with \(d=1,2,5\)
as appropriate. Set missing semigroup coefficients to zero. The slope
recurrence is
\[
 (2-Ri/(2d))a_i=b s_{i-d}
 +\sum_{j=1}^{i-1}\big((i-j)v_j a_{i-j}/(2d)-a_j a_{i-j}\big).
\]
A negative suffix denotes zero. The resonant coefficient remains
free and its compatibility is an equation. For the raw rows use
\[
 Q_\pm=(2x-\ell\pm (z+bt^2))/4,\qquad
 Q_\pm^{[j+1]}=[-(\ell/2)t\partial_t\ \pm(bt^2-z)]Q_\pm^{[j]}.
\]
The raw \(j\)th jet is stored with nominal prefactor \(t^{-j-1}\).
After the largest nominal pole order of each polarized row is
factored out, arithmetic uses Taylor polynomials of degree \(n\) in
\(t^{1/d}\). This is valid because each discarded product or derivative
lies beyond the retained range after its nominal prefactor is restored.
All equations, including the upper profiles, are required to vanish.

For the two integral runs, reflection combined with \(t\mapsto-t\)
changes the signs of \(b\) and the odd-indexed coefficients of
\(\ell,tz,x\). Divide each odd-indexed unknown by the nonzero \(b\).
Each row now contains only one parity of powers of \(b\), checked
before the replacement \(B=b^2\). The fractional tests keep \(b\)
itself and impose \(b i_b=1\). The variable \(Z\) in the second run
is also inverted. All the following obstructions are over \(\mathbb Q\);
no modular lifting is needed.

| \(R\) | \(Z\) | \(d\) | \(n\) | Result |
|---|---|---|---|---|
| \(4/3\) | \(2\) | 1 | 6 | [Nonzero rational constant after linear elimination](alt1_s43n6.txt) |
| \(2\) | free, nonzero | 1 | 4 | [Unit ideal](alt1_s2q4.txt) |
| \(2\) | \(1\) | 2 | 8 | [Unit ideal](alt1_s2frac2.txt) |
| \(2\) | \(2\) | 5 | 20 | [Unit ideal](alt1_s2frac5.txt) |

The [checker](alt1_jets.py) takes the following arguments, respectively:

    4/3 6 --fast --time 30
    2 4 --fast --time 20
    2 8 --fast --den 2 --Z 1 --time 30
    2 20 --fast --den 5 --Z 2 --time 30

This exhausts the finite ramification choices and excludes the
square-root-spin poles. \(\square\)

## An invariant surface at the pole fiber

The following implication applies at any constants for which the local
pole calculations exclude *every* formal meromorphic solution with a
pole of \(k\). The preceding arguments and the valuation table use
only Puiseux expansions and their formal derivatives once a local
parameter and a pole have been given.

Let \(S\) be an invariant surface in a level-five fiber, with
nonconstant \(k\), and let \(S^\circ\) be its open nonstationary chart
where the state and level equations are defined and the rational
derivation is regular and nonzero. Take a smooth projective model
on which \(k:S\to\mathbb P^1\) is a morphism. The foliation is obtained
from the rational flow by removing common local scalar factors from a
vector-field generator. At a general point of any component \(C\) over
infinity, a regular foliation transverse to \(C\) would have a local
analytic leaf through that point, entering \(S^\circ\). All its state
coordinates would then be meromorphic in the leaf parameter, with a
pole of \(k\). Consequently every such \(C\) on every such model is
invariant.

There is a further test at a point \(p\) of the smooth part of \(C\)
away from other components of the pole fiber. If \(m\) is the
multiplicity of \(C\), choose coordinates \(t,y\) with \(1/k=t^m\);
this absorbs the local holomorphic unit into the choice of \(t\).
The local foliation has a generator
\[
 V=tA(t,y)\partial_t+B(t,y)\partial_y.
\]
Suppose \(A\) is generically nonzero along \(C\), and the meromorphic
quotient \(F=B/A\) extends to a holomorphic function of **both**
coordinates at \(p=(0,y_0)\); \(A(p)\ne0\) suffices. Suppose also
that the transverse differential equation \(t y'=F(t,y)\) represents
the foliation off \(C\) near \(p\). If \(F(0,y_0)=0\) and
\(\lambda=F_y(0,y_0)\notin\mathbb Z_{>0}\), substituting
\(y=y_0+\sum_{n\ge1}c_nt^n\) solves successively for each \(c_n\)
with the nonzero factor \(n-\lambda\). This gives a smooth formal
invariant branch transverse to \(C\). If it enters \(S^\circ\), the
rational state functions restrict to formal Laurent series solving
the level equations with \(k=t^{-m}\), a contradiction. Thus such a
branch must be contained in the boundary of \(S^\circ\). In particular
the point cannot occur when the only local boundary divisor is \(C\).

For an explicit application assume \(C\simeq\mathbb P^1\), and that
\(tD/(Dt)\) induces a nonzero rational tangent field \(f\) on \(C\).
In the above coordinates it is \(f=F(0,y)\partial_y\). This expression
glues because two choices of the \(m\)th root differ by a constant root
of unity and a change of \(y\) contributes only \(t\partial_t y\) in
addition to its tangent derivative. Suppose that **every zero of \(f\)**
has the local two-coordinate extension just specified and is away
from all other boundary components. These hypotheses are inconsistent.
A nonzero rational tangent field on \(\mathbb P^1\) has zeros, since
their total multiplicity minus that of the poles is two. A multiple
zero would have \(\lambda=0\). If there are only simple zeros, avoiding
the preceding obstruction would put \(\lambda\in\mathbb Z_{>0}\) at
every zero. The rational one-form dual to \(f\) is \(dy/F(0,y)\);
its only poles are those zeros and its residues there are \(1/\lambda\).
They cannot all be positive, by the residue theorem. This restricts
the possible boundary of a higher-dimensional orbit closure without
asserting that such a closure has a rational pole component.
