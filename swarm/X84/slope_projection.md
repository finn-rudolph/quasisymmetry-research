# Every surface witness has centre algebraic over curvature

**CLAIM, internally checked.** On the \(h_F\ne0\) tree, if \(S\) is a fixed-profile invariant surface satisfying the root assumptions, \(x\) is algebraic over \(\mathbb C(t)\). This uses X75's invariant polar divisors and the accepted exclusion of logarithmically regular polar primes. It does not require a degree or ramification bound, independent position residues, or a hypothesis on the position sum. The new local exclusion below is uniform over profiles and residue dimensions.

## The divisor where the centre varies

If \(t,x\) were independent, the surface field would be finite over \(\mathbb C(t,x)\). At any extension of its generic \(t=0\) valuation the residue is finite over \(\mathbb C(\bar x)\) with \(\bar x\) transcendental. Use \(t^{1/e},x\) as local uniformizer and separating residue coordinate on a tame extension, with \(v(t)=1\). The logarithmic loss of \(D\) is read from \(Dt/t,Dx\). If both are bounded, \(D\) preserves the valuation and its maximal ideal, excluded here. If the pole order of \(Dt/t\) strictly exceeds that of \(Dx\), scale \(D\) by the exact logarithmic loss in uniformizer units. The rescaled field has normal component a uniformizer times a unit and has tangential component divisible by the uniformizer. Its saturation is then transverse at the generic point. This contradicts X75's invariant-prime input; the same computation works downstairs since one can use a downstairs uniformizer and \(x\) as the étale tangent coordinate. [Root and regular-prime results](../X83/tree.md), [invariance input](../X75/orbit_closure.md).

It follows that \(Dx\) has positive pole order \(\lambda\) at least as large as that of \(Dt/t\). Write \(s=c+d,\ y=c-d\). The exact equations are
\[
 Dt/t=2(s-x),\qquad Dx=h_F-x^2+2\beta t y-\beta^2t^2.
\]
Thus \(v(y)=-1-\lambda,\ v(s)\ge-\lambda\). The rational function \(w=1/(ty)\) has order \(\lambda>0\) and \(E=wD\) preserves the valuation ring and its maximal ideal. These three conditions with bounded \(x\) are all the local exclusion uses.

## Leading raw rows and the trace difference

Put
\[
 a=ws,\quad P=wDy/y,\quad U=w^2Ds,\quad V=w^3D^2s,\quad
 S_j=w^{j+1}D^js,\quad Y_j=w^jD^jy/y .
\]
All are bounded because \(E\) is logarithmically regular. Indeed \(E\log w=-2(a-wx)-P\) is bounded (also directly by logarithmic regularity). Write \(H=E\log w,\ G=E\log t=2(a-wx)\). Then
\[
 S_{j+1}=ES_j-(j+1)H S_j,\qquad
 Y_{j+1}=EY_j+(P-jH)Y_j .
\]
For a raw monomial with explicit power \(t^i\) and factors \(D^j s,D^j y\) of multiplicities \(m_j,n_j\), the scalar scaling is \(t^I w^K\) with
\[
 I=i-\sum n_j,\qquad K=-\sum(j+1)(m_j+n_j).
\]
Its remaining factors \(x,S_j,Y_j\) and the profiles are bounded. In each of \(C_3,H_{30},W_{30},H_{40}\) a single pair \((I,K)\) minimizes both coordinates. Consequently only that layer can remain for any \(\lambda>0\). Divide by its scalar scaling. The \(C_3\) residue says \(Y_2=-2aP-P^2\). After substituting it the other three residues are exactly
\[
\begin{aligned}
 H_{30}&=(128a^2+192aP+256P^2+32U)/3,\\
 W_{30}&=-128a^2-192aP-48P^2-32U,\\
 H_{40}&=-288a^2-640aP-624P^2-224U/3 .
\end{aligned}
\]
Thus \(W_{30}+3H_{30}\) gives \(208P^2=0\), then \(U=-4a^2\), then \(32a^2/3=0\). In particular \(a,P,U\) vanish in residue. So does \(H\), and every \(S_j\) and every \(Y_j\) for \(j>0\) vanishes by the recursions. [Raw coefficient layers](surface_spin.txt), [support and coefficient calculations](spin_certificate.py).

Now take the exact trace combination \(W_{11}+4y C_3\), with the normalization of the raw generator. At \(0<\lambda<2\) the sole lower layer has \((I,K)=(-2,-4)\) and before division reads
\[
 -40\beta t^2 y^4-52txy^2Dy .
\]
After division this gives \(-40\beta-52xP\), impossible. At \(\lambda=2\) there is just one additional layer, \((0,-5)\), all of whose terms contain \(S_j\) or positive \(Y_j\). Its multiplier relative to the preceding layer is a unit. Thus \(\lambda=2\) is impossible as well. The checker certifies the two extreme inequalities and the complete list of attaining layers.

## The remaining interval by one weighted rescaling

Let \(\lambda>2\) and \(B=w/t^2\). All five of \(a,P,U,V,B\) have positive order. From now on \(t,x\) are actual bounded coefficients and \(\beta\ne0\). In the normalized polynomial for each row replace \(w=Bt^2\). Normalize the trace difference by its \((0,-5)\) layer and the other rows by their joint minima. All input powers of \(B,t\) are nonnegative. The chart field satisfies
\[
 Et=tG,\quad EB=B(H-2G),\quad Ex=2\beta+w(h_F-x^2-\beta^2t^2),\quad
 Ea=U+aH,\quad EU=V+2HU .
\]
Complete it by solving \(C_3\) for \(Y_2\), then the trace difference for \(S_3\). The coefficients are \(-4,-8(1-t^2a^2)\); both are units. Convert to \(EP=Y_2+HP-P^2,\ EV=S_3+3HV\). Evaluating the identical two rows in this computed field gives zero to the expansion order. The formula for the second pivot also follows by substituting the \(D^2y\) solution into the third derivatives in the trace.

Give \(a,P,U,V,B\) weights \(1,1,2,3,4\) and all bounded coefficients weight zero. The field preserves this filtration, including \(Ex=2\beta+O(B)\); the checker multiplies in the truncated ring through weight five, with \(t,x\) symbolic. The lowest weighted pieces of \(H_{30},W_{30},H_{40}\) have weight two and are exactly the three polynomials above. Under \(a=P=U=0\) the weight-three form of \(EH_{30}\) is \(32V/3\). Under the additional \(V=0\), the weight-four form of \(E^2H_{30}\) is \(-160\beta B/3\). These are derivatives of the actual normalized equation; in particular the centre derivative \(Ex\) was retained before extracting a layer. The inverse second pivot uses the finite expansion of \(1/(1-t^2a^2)\); its tail has higher weight.

Take \(\mu\) to be the minimum of the five valuations divided by these five weights, ignoring identically zero coordinates. It is finite since \(B\ne0\). On a tame extension divide each coordinate by \(t^{\mu\,\mathrm{weight}}\). At least one residue must be nonzero. The five displayed forms at the successive weights force first \(P=0\), then \(U=-4a^2,\ a=0\), then \(V=0,\ B=0\) in those rescaled residues. This contradiction excludes the last interval. [Exact polynomial chart](spin_chart.py), [short certificate](spin_certificate.py), [output](spin_certificate.txt).

## The remaining surface equation

Let \(L=\mathbb C(t,x)\), now a finite extension of \(\mathbb C(t)\), and use \(x_t=dx/dt\) in that algebraic function field. The exact slope forces
\[
 y=\frac{x_t}{\beta}s+
 \frac{x^2-h_F+\beta^2t^2-2t x x_t}{2\beta t}.
\]
In particular the positions lie on an affine line over \(L\). The position-dimension input implies that \(s\) is transcendental over \(L\), and the surface is a finite cover of \(L(s)\). This reduces the remaining surface problem to an algebraic function \(Ds\) over that two-variable field with an algebraic centre \(x(t)\). It is more restrictive than an arbitrary algebraic relation between two positions. The local proof above also applies in higher dimension whenever its three explicit logarithmic and order hypotheses can be imposed; the surface projection establishes them automatically under the contradiction assumption.
