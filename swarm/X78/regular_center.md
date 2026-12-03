# A logarithmically regular pole with bounded quadrupoles has constant center residue

**Theorem (CLAIM, exact identities internally checked).** On a level-five invariant variety fix a divisorial valuation above \(t=1/k=0\). Suppose the Frenet quadrupoles \(c,d\) belong to its valuation ring \(\mathcal O\) and the arclength derivation \(D\) preserves the ring and its maximal ideal. Then \(x=(a+b)/2\) has constant residue. All profiles, ramification indices and residue dimensions are allowed.

Write \(S=c+d,\ Y=c-d,\ P=DY,\ h=h_F,\ \beta=k(a-b)/2\ne0\). The identity \(Dt/t=2(S-x)\) makes \(x\) bounded. Each \(t^j\mathcal O\) is a differential ideal. Indeed \(D\) preserves every valuation cutoff because \(D\pi/\pi\) is bounded for a uniformizer \(\pi\). The exact identities in the pointwise Frenet frame are
\[
 Dx=h-x^2+2\beta tY-\beta^2t^2,\qquad
 Q_j=(D+2(\beta t-Y))^jc,\qquad \bar Q_j=(D-2(\beta t-Y))^jd .
\]
Use X75's row contractions \(H_{nv},W_{nv}\), divide each by its universal highest power of \(\sqrt k\), and strip the common \(i\) in a \(W\) row. All relative powers of \(t\) in each row are then integral.

Suppose the residue \(X=\bar x\) varies. The [leading-position proposition](../X75/regular_position_prime.md) gives \(\bar S=0,\ \omega_F=4,\ h_{FF}=5h,\ h\omega_G=0\). When \(h\ne0\) it fixes \(\ell_{FF}=-4,\ m_{FFF}=8,\ h_{FFF}=11h,\ h_{FFFF}=6h\), all logarithmic derivatives involving \(G\) zero. When \(h=0\), write \(g=\omega_G\). The radial \(H_{30}\) and \(W_{30}-35W_{11}/4\) rows, followed by \(H_{40}\), fix
\[
 \ell_{FF}=-4,\quad \ell_{FG}=-2g,\quad \ell_{GG}=-g^2,\quad
 (m_{FFF},m_{FFG},m_{FGG},m_{GGG})=(8,6g,4g^2,2g^3),
 \qquad h_{FFF}=h_{FFFF}=0 .
\]
Here \(W_{11}\) denotes the original degree-two trace. Each determination compares powers of the transcendental \(X\). The [checker](regular_check.py) gives the equations successively before the parameters are fixed.

**Division by \(t\).** X75 obtains its displayed mixed cubic using only the leading normalized rows, \(Dx=h-x^2\), the leading C3 equation for \(DS\), and derivatives of those equalities. This polynomial identity holds in \(\mathcal O/t\mathcal O\), including its nilpotents. At the profiles above it reads
\[
  S(8S^2-10xS-8x^2+2h)=0 \pmod t .
\]
The factor multiplying \(S\) is a unit since \(X\) varies. Hence \(S\in t\mathcal O\) at every ramification index. The trace gives \(DP-x(P+2\beta g)\in t\mathcal O\), taking \(g=0\) at \(h\ne0\). Set \(s=S/t\) and \(z=(DP-x(P+2\beta g))/t\). Both elements and their derivatives are bounded.

**First transverse coefficient.** Use the actual bounded \(x,Y,P\) as arguments. Modulo \(t^2\), insert \(S=ts\) and the preceding expression for \(DP\) into the raw rows. The coefficient of \(t\) in
\[
 (H_{40}-93\,C_3/2)-13(H_{30}-38\,C_3/3)/2
\]
is \(-8x^2Y^2/3\). The coefficient of \(t\) in \(W_{30}-35W_{11}/4\) is
\[
 8xY(xY^2-YP+s-Y\beta g)+2\beta h .
\]
Both constant terms vanish identically in the state arguments, so both displayed coefficients vanish modulo \(t\). The first forces \(\bar Y=0\); the second gives \(\beta h=0\) in the residue field. This excludes all \(h\ne0\), in particular the residue curve \(Y=X/\sqrt{h-X^2}\). For \(h=0\) the vanishing of \(\bar Y,\bar P,\overline{DP}\) in the trace forces \(g=0\). The computation treats every derivative of \(s,z\) as a free symbol. [Generator](regular_transverse.py), [checked identities](regular_check.txt).

**The flat parabolic profile.** Now \(h=g=0\). Work in \(\mathbb Q[x,x^{-1},Y,P,\beta]\) for coefficient formulas. Modulo \(t\), one has \(S=0,\ DP=xP\). The rows \(H_{30}-38C_3/3\) and \(W_{11}\) successively determine \(S,DP\) modulo each further power of \(t\). Given solutions through \(t^{n-1}\), insert bounded corrections \(t^ns_n,t^nz_n\). In the first row the coefficient of \(s_n\) is \(4x/3\), and the entire \(D(t^ns_n)\) term cancels. It does not involve \(z_n\). In the trace the coefficient of \(z_n\) is \(-2\) after specifying \(s_n\). For every \(n\ge1\) these are the same linearizations of the order-zero rows as for \(n=1\). Terms with a positive explicit power of \(t\) cannot contain new corrections at order \(n\), since \(D\) preserves valuation cutoffs. Both pivots are units. This proves the recursion as congruences without choosing a coefficient field.

Normalize through \(n=3\) and insert the solutions into C3 and \(W_{30}\). In C3 divided by \(t\), the \(t^0\) coefficient is \(2\beta Y\) plus terms in \((Y,P)^2\), and the \(t^1\) coefficient vanishes at \(Y=P=0\). Thus \(v(Y)\ge2v(t)\): if \(0<v(Y)<2v(t)\), every other term has strictly greater valuation than \(2\beta Y\), since \(v(P)\ge v(Y)\). With \(Y,P\in t^2\mathcal O\), the mixed row gives \(W_{30}=-32\beta^3t^3+O(t^4)\), contrary to \(\beta\ne0\). [Three-order recursion](regular_series.py), [transcript](regular_series.txt).

The proof uses logarithmic regularity and bounded quadrupoles. Constant center residues and primes which fail these hypotheses require separate arguments.
