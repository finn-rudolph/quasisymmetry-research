# Places above infinite squared curvature

Let \(k=K\bar K,\ a=g/K,\ b=\bar g/\bar K,\ x=(a+b)/2\), and write \(\ell=Dk/k\). The constant \(\beta=k(a-b)/2\) is nonzero. The following result uses only the unreduced levels and \(k\ne0\) on the germ. In particular its pole calculations do not divide by either quadrupole component.

**Theorem.** Suppose a moving solution of levels through five has algebraic Zariski closure in the frame quotient. Its squared curvature varies by the [constant-curvature theorem](constant_curvature.md). At **every** place over \(k=\infty\) on the normalization, one of the following holds.

1. \(x,\ell\) are bounded and \((\lim x)^2=h_F\).
2. \(x,\tau\) are bounded and \(\ell^2/k\to-1\). If \(\tau\to0\), then \(\sqrt{k}\,\tau\to0\).
3. \(x\) has a pole, \(Dx/x^2\to-1,\ \ell/x\to-2\), and the finite limits \(T=k/x^2,\ S=(i\tau/x)^2\) have one of the following values.

| \(T\) | \(S\) | \(\omega_F\) |
|---:|---:|---:|
| \(-9\) | \(0\) | \(40/9\) |
| \(583/5\) | \(0\) | \(-200/583\) |
| \(-57904/3711\) | \((64-29T)/16\) | \(-145/8\) |

In alternative 1, if \(h_F\ne0\), the limit \(\ell/x\) belongs to \(\{1,4/3,2\}\). Torsion is either bounded or of exact order \(\sqrt k\). If \(h_F=0\), then \(\ell\to0\). The third alternative also forces \(2l_{FG}+\omega_F\omega_G=0\) and \(m_{FGG}=-l_{GG}\omega_F\). A physical real branch approaching \(k=+\infty\) cannot realize alternative 2, and only the middle row of alternative 3 is compatible with \(k/x^2>0\). A real germ can have nonreal poles, so the complex alternatives apply when testing such a germ. These are necessary conditions. No surviving entry is an existence assertion.

**Real elliptic corollary.** For real profiles with \(h_F<0\), alternative 1 requires
\[
 81h_Fl_{FG}+23(h_F\omega_F+h_{FF})\omega_G=0
\]
even at a nonreal place. Thus outside this hypersurface and the lower loci for alternative 3, **every** pole of \(k\) on a hypothetical algebraic orbit must be of alternative 2, with bounded torsion and \((Dk)^2/k^3\to-1\). In particular each such pole of \(k\) has even order.

## Intrinsic equations at the pole

Use a constant spatial dilation to take \(\beta=1\). In \(B(\lambda\,\cdot)\), the spatial scalars \(F,G,H,W\) have respective weights \(0,1,2,3\). Thus \(T,S,\ell^2/k,\omega_F\) are invariant, and \(\ell,x,\tau\) all have weight one. The profile relations below are homogeneous and apply in the original real units after a complex normalization. Put
\[
 z=k(x^2+Dx-h_F),\qquad i\tau=(1/k-z)/2.
\]
For general units \(z=k(x^2+Dx-h_F)/\beta\) and \(i\tau=(\beta/k-z)/2\). In the section \(K=1\) we have
\[
 \bar K=k,\quad g=x+1/k,\quad\bar g=kx-1,\quad
 Q_0=(2x-\ell+1/k+z)/(4k),\qquad
 \bar Q_0=k(2x-\ell-1/k-z)/4 .
\]
Indeed level two gives \(DK/K=(\ell+1/k-z)/2\). The Bishop derivatives of the two section components are therefore \(D\pm(\ell+1/k-z)\). Write \(E=k\,d/dk\). The derivation on the curve is \(D=\ell E\) and
\[
 Dx=h_F-x^2+z/k,\qquad D\ell=r_0\ell^2,\qquad Dz=t_0\ell z,
 \qquad r_0=E\log\ell,\quad t_0=E\log z .
\]
Use the logarithmic derivatives whenever the functions are nonzero. At a Puiseux place \(\ell\sim Lk^d,\ z\sim Zk^q\), these tend to \(d,q\) and their positive Euler derivatives tend to zero. For \(z\equiv0\), one omits the terms containing \(z\).

Denote the trace \(W_{11}/i\) by \(W\), and let \(W_\pm=(W_{12}\pm W_{21}/k)/i\), using section representatives. This factor of \(k^{-1}\) restores the relative frame weight of the two components. All coefficients and support inequalities used below are checked on the rational input. For each open weight region the script compares every monomial degree to the stated face at all vertices and recession directions. Differences of degrees are affine in the weights, so the check covers the entire relative interior, including arbitrarily large Puiseux denominators. [Certificate](curvature_ends_certificate.py), [support check](weight_regions.py), and [transcript](curvature_ends_certificate.txt)

## A large spin would contradict the trace

Suppose first that \(x\sim Xk^m,\ m>0\), and put \(p=\max(m,d)>0\). The same test applies when \(x\) is bounded and \(p=d>0\), with its normalized limit \(A=0\). Write \(A=\lim x/k^p,\ B=\lim\ell/k^p,\ V=\lim z/k^{1+2p}\). The identity \(z/k=x^2-h_F+\ell Ex\) gives \(q\le1+2p\), with \(V=A^2+mAB\) for unbounded \(x\), and \(V=0\) for bounded \(x\).

If \(q>\max(p,1/2)\), divide \(\mathcal C_3\) and \(W\) by \(k^{1+2p}z^2,\ k^{2p}z^3\) respectively and discard nonzero constants. With \(U=4B^2q(d+2q-1)\), the resulting equations are
\[
 U+10ABq+AB-2A^2+3V=0,\qquad U-3ABq+AB+3A^2-2V=0 .
\]
Subtraction gives \((13q+5m)AB=0\) for a moving unbounded \(x\). If \(B=0\), the first equation forces \(A=0\). If \(A=0\), then \(B\ne0,\ d=p>0\) and \(q(d+2q-1)\ne0\). For bounded \(x\) the latter contradiction applies directly. Thus this fast spin is impossible. The only extra leading monomial available on the face \(q=1+2p\) is precisely the one retained through \(V\).

For unbounded \(x\), unless \(d=m\) and \(L=-X/m\), the identity for \(z/k\) gives \(q=1+m+\max(m,d)>\max(p,1/2)\). Hence
\[
 d=m,\qquad \ell/x\longrightarrow-1/m,\qquad Dx/x^2\longrightarrow-1,\qquad
 q\le\max(m,1/2).
\]

## An unbounded center slope fixes the residue

If \(0<m<1/2,\ q<1/2\), the leading coefficient of \(W_-\) is \(-X^3(m+2)(2m+1)^2/(2m^3)\). At \(q=1/2\), write \(Y=Z^2\). The leading equations of \(W,W_+\) are linear and quadratic in \(Y\). Their resultant after cancelling nonzero factors is
\[
 6(4m+1)(4m+3)(144m^4+296m^3+230m^2+79m+9)>0.
\]

If \(m>1/2\), put \(s=1/m\in(0,2)\), so \(k\sim k_0^2x^s\) and \(i\tau/x\to z_0\) is finite. In the Frenet frame both quadrupole components are \(O(x)\). Their respective limits divided by \(x\) are \((1+s/2-z_0)/2,(1+s/2+z_0)/2\). The \(\mathcal C_3\) coefficient is
\[
 5k_0^2s(s+2z_0+2)(-s+2z_0-2)/4.
\]
Thus one component is small. Exchange the two normal coordinates if needed and write the small barred component as \(Vb^t,\ t<1\), with \(b\sim x\). Then \(Db\sim-b^2\), the other component divided by \(b\) tends to \(1+s/2\), and the Frenet twists divided by \(b\) tend to \(-(2+s),2+s\). These give the jet coefficients by successive multiplication by \(-(1+j)-(2+s)\) or \(-(t+j)+(2+s)\). For \(t>s-1\) the \(\mathcal C_3\) coefficient is \(-2Vk_0^2(s+2)(2t+3)(s-t+1)\ne0\). For \(t<s-1\) the trace coefficient is \(ik_0^2(s+2)(2s^2+8s+5)\ne0\), also for a component identically zero. At \(t=s-1\) the resultant of the two linear \(W_{11},W_{12}\) equations in \(V/k_0^2\), after removing nonzero factors, is
\[
 -6(s+3)(20s^4+346s^3+2169s^2+5200s+3605)\ne0 .
\]

It remains that \(m=1/2\), with \(T=k_0^2\ne0,\ S=z_0^2\). Directly in the Frenet frame the highest \(\mathcal C_3,W_{11}\) coefficients give \(T\omega_F=10S-40,\ z_0(29T+16S-64)=0\). Subtract the two mixed cubic coefficients to remove the remaining profile constants at that order. The result is
\[
 80T^2+5232TS-8608T+2068S^2+12716S-83952=0 .
\]
At \(S=0\) it reduces to \(16(T+9)(5T-583)=0\). At \(S=(64-29T)/16\) it reduces to \(-45T(3711T+57904)/64=0\). Finally the highest parts of \(H_{03},H_{04}\) give \(2l_{FG}+\omega_F\omega_G=0\) and \(2l_{FG}\omega_G+3l_{GG}\omega_F+3m_{FGG}+\omega_F\omega_G^2=0\). These yield alternative 3.

## A bounded center slope

Write \(a_0=\lim x\). If \(\ell\) has finite limit \(L\), then \(Z=\lim z/k=a_0^2-h_F\). If \(Z\ne0\), the leading terms of \(\mathcal C_3,W,W_+\) would give
\[
 4L^2+11La_0-3a_0^2+4Z=0,\quad 4L^2-2La_0+a_0^2=0,\quad
 12L^2-3La_0+3a_0^2-2Z=0 .
\]
Eliminating \(Z,a_0^2\) gives \(L(16L+11a_0)=0\), inconsistent with the middle equation unless \(L=a_0=0\), which forces \(Z=0\). Hence \(a_0^2=h_F\) and \(q<1\).

When \(q>1/2\), the \(\mathcal C_3\) and trace coefficients now imply
\[
 (4Lq-a_0)(2Lq-L+3a_0)=0,\qquad
 8L^2q^2-4L^2q-3La_0q+La_0+a_0^2=0.
\]
For \(a_0\ne0\), subtraction requires \(13Lq=4a_0\). Substitution into the first then gives \(q=4/47\), impossible here. At \(q=1/2\), put \(R=L/a_0,\ Y=Z_1^2\) where \(Z_1=\lim z/\sqrt k\ne0\). The three trace and mixed-cubic equations imply \((R-2)(3R-4)=(R-2)(Y-4)=0\) by exact polynomial division. At \(q<1/2\), \(W_-\) gives \((L-2a_0)^2(L-a_0)=0\). For \(0<q<1/2\) the trace at these two roots is proportional to \(q(2q-1)\) or \(q^2\), so this open interval is impossible. The \(\mathcal C_3\) row for bounded torsion and at the square-root order gives the common formula
\[
 h_{FF}/h_F=6+\tfrac32R-\omega_F-2a_0\omega_G-(6R-3)Y/4 ,
\]
using \(Y=0\) for bounded torsion. In particular a bounded-torsion end of this first type with real elliptic profiles forces \(\omega_G=0\), even if the place is nonreal. For \(h_F=0\) the leading equations instead force \(L=0\). This follows for \(q>1/2\) from the displayed pair at \(a_0=0\), for \(q<1/2\) from \(W_-\), and at the tie from the trace coefficient \(9Z_1L^2/4\). These prove alternative 1 and its refinements.

For \(h_F\ne0\), alternative 1 permits at most six values of \(h_{FFF}\) at any fixed lower parameter vector. Indeed the two choices of \(a_0\) and three choices of \(R\) determine \(Y\) by the last formula. The largest order of the section row \(H_{03}\) is zero at \(q=1/2\), its coefficient of \(h_{FFF}\) is \(-1/6\), and all spin powers are even. Taking \(Y=0\) in this same row gives its coefficient at bounded spin. Thus the row determines \(h_{FFF}=f_R(a_0)\). This construction also gives the real elliptic corollary. Reduce \(f_R\) to an affine polynomial in \(a_0\) using \(a_0^2=h_F\). Real \(h_{FFF}\) and purely imaginary \(a_0\ne0\) require the linear coefficient to vanish. For \(R=1\) one has \(Y=0\); for \(R=4/3\) one has \(Y=4\). In both cases the displayed formula for \(h_{FF}\) already gives \(\omega_G=0\), and the linear coefficient of \(f_R\) is then \(-8h_Fl_{FG}\). For \(R=2\), without any assumption on \(Y\), that coefficient is \(-8[81h_Fl_{FG}+23(h_F\omega_F+h_{FF})\omega_G]/81\). These calculations are included in the certificate.

For unbounded \(\ell\), \(d>0\) and the fast-spin test gives \(q\le\max(d,1/2)\). The leading \(\mathcal C_3,W\) equations distinguish whether speed or spin dominates \(\sqrt k\). The table removes nonzero common factors.

| Orders | Necessary equation or contradiction |
|---|---|
| \(d>\max(q,1/2)\) | \(d(3d-1)=0\) |
| \(d,q<1/2\) | \(d=0\) |
| \(d<1/2=q\) | \(Z^2=1,\ 4Z^2d+2d+9=0\) |
| \(d=q=1/2\) | \(L^2-Z^2+1=L^2-Z^2-5=0\) |
| \(d=1/2>q\) | \(L^2=-1\) |
| \(d=q>1/2\) | \(L^2=Z^2\) |

In the last row one Frenet quadrupole has size \(o(k^d)\). Exchanging barred components if needed, write it as \(Vk^t,\ t<d\). The large component divided by \(k^d\) tends to \(-L/2\), and its covariant twist divided by \(k^d\) tends to \(L\). These determine all nominal jets. For \(t<1-d\), \(\mathcal C_3\) has coefficient \(L^2d/2\ne0\), including a component identically zero. For \(t>1-d\), it has coefficient \(-4L^3V(d+t)(2d+t-1)\ne0\). At equality it demands \(8LV=1\), after which \(W_{11}\) has coefficient \(-2iL^3d(d+1)(2d+1)\ne0\). This leaves \(d=1/2>q,\ \ell^2/k\to-1\). On the interval \(-1/2<q<1/2\), substituting \(L^2=-1\) in the trace gives \(-Zq(q+1)(2q+3)=0\), and its coefficient at \(q=-1/2\) is \(Z/2\). Hence \(z\) has a finite limit, with \(z=o(k^{-1/2})\) if that limit is zero. The formula for \(\tau\) gives alternative 2. \(\square\)
