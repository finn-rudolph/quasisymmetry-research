# A stationary metric slope forces Killing data

**Theorem.** On the complexified chart \(K\bar K Q\bar Qw_0\ne0\), a solution through level four with \(g/K\) or \(\bar g/\bar K\) constant has constant data in the frame quotient. This holds for every choice of the profile constants. Consequently, the cubic reconstruction in [fibers.md](fibers.md) works on a subarc of every moving complex level-five solution on this chart.

The essential point is that the stationary slope makes one quadrupole component proportional to the square of the curvature component. Two of the remaining equations then make the orbit algebraic over the squared curvature. One place over infinite squared curvature suffices.

## The reduced equations

Take \(a=g/K\) constant. Define \(U=h_F-a^2\) and \(\delta=K\bar g-\bar K g\). Level two gives \(Q=UK^2/(2\delta)\), so \(U\ne0\). A constant spatial dilation normalizes \(\delta/U=1\). Indeed \(B(x)\mapsto B(\lambda x)\) multiplies \(K,g,h_F,\delta,U\) by \(\lambda,\lambda^2,\lambda^2,\lambda^3,\lambda^2\), respectively. The equation for each level is preserved with the correspondingly rescaled profiles. This change of units is allowed also in the complexified coefficient identities.

Let \(k=K\bar K\), \(\ell=Dk/k\), \(n=D\ell\). Here \(D\) is arclength differentiation. The second slope is \(a+U/k\) and \(DK/K=a-k\). On the section \(K=1\) the raw state and the Bishop differentiation rules for its quadrupoles are
\[
 \bar K=k,\quad g=a,\quad \bar g=ak+U,\quad Q_0=\tfrac12,\quad
 \bar Q_0=\tfrac12[U+k(2a-k-\ell)],
 \qquad Q_{j+1}=(D+2(a-k))Q_j,\quad
 \bar Q_{j+1}=(D-2(a-k))\bar Q_j.
\]
These are pointwise representatives. To obtain the Bishop derivatives one restores the factor \(K^{\pm2}\) before differentiating and divides it out afterwards.

The coefficient of \(Dn\) in \(\mathcal C_3\) is \(-2k^2\). Solve this equation for \(Dn=P(k,\ell,n)\) in the Laurent polynomial ring in \(k\). The constants are retained as indeterminates. Denote the resulting \(W_{11}/i,H_{03}\) equations at level four by \(F,G\). The coefficient of \(n^2\) in \(F\) is \(-8k\), and \(G\) has degree at most two in \(n\). All formulas below are verified by exact rational polynomial operations in [one_slope_certificate.py](one_slope_certificate.py), using the substitutions in [one_slope.py](one_slope.py) and the leading terms in [one_slope_poles.py](one_slope_poles.py). The coefficient checks run in under a second. [Exact output](one_slope_certificate.txt)

Give \(k,\ell,n\) weights \(1,1,2\). The highest parts of \(F,G\), at \(k=1,\ell=3\) and still as polynomials in \(n\), are
\[
 -8(n+7)(n+9),\qquad -(25n^2+109n-1278)/3 .
\]
Both have degree two, and their resultant is \(1357824\). These highest parts contain no profile or \(a,U\). In particular \(\operatorname{Res}_n(F,G)\) is a nonzero Laurent polynomial in \(k,\ell\) at **every** choice of parameters. To see this directly, put \(k=T,\ell=3T,n=T^2 N\) in the Sylvester determinant and divide each row by its highest power of \(T\). Its limit is the displayed nonzero resultant. On an orbit, this Laurent polynomial vanishes. If \(k\) moves, \(\ell\) is therefore algebraic over \(\mathbb C(k)\), and \(F=0\) makes \(n\) algebraic over \(\mathbb C(k,\ell)\).

## A place over \(k=\infty\)

In that function field \(D=k\ell\,d/dk\). This holds on \(\mathbb C(k)\) and extends uniquely across a finite algebraic extension in characteristic zero. At a place above \(k=\infty\) the functions have Puiseux expansions. A bounded \(\ell\) with limit \(L\) gives \(n=o(1)\) and \(Dn=o(1)\). Taking the highest \(k\) powers in \(P,F,G\) therefore gives
\[
 4U+3a^2-11aL-4L^2=0,\qquad a^2-2aL+4L^2=0,\qquad
 6U+7a^2-62aL-80L^2=0 .
\]
If \(L=0\), these force \(a=U=0\). Otherwise \(v=a/L\) satisfies both \(v^2-2v+4=0\) and \(5v^2-91v-148=0\). Their resultant is \(81684\).

For an unbounded \(\ell\sim Lk^d\), \(d>0\), one has \(n\sim d\ell^2\) and \(Dn\sim 2d^2\ell^3\). The only possible leading terms of \(P\) are
\[
 -2k(\ell^2+n)-2\ell n .
\]
Indeed each remaining monomial \(k^e\ell^i n^j\) has \(e\le1\), \(i+2j\le3\), and \(e+i+2j<3\). These inequalities make it smaller than the larger of \(k\ell^2,\ell^3\) for every \(d>0\). If \(d<1\), the coefficient of \(k\ell^2\) forces \(1+d=0\). If \(d>1\), matching \(\ell^3\) forces \(d^2=-d\). At \(d=1\) matching the two gives \(L=-1\).

It remains that \(\ell\sim-k\). Now \(Dk\sim-k^2\) and \(v=2\bar Q_0=U+k(2a-k-\ell)=o(k^2)\). Write \(v\sim V k^m\) with \(V\ne0,\ m<2\). In the unreduced equations the nominal leading coefficients of \(Q_j/k^j\) and \(\bar Q_j/k^{j+m}\) are
\[
 \tfrac12(-1)^j(j+1)!,\qquad
 \tfrac12 V\prod_{h=0}^{j-1}(2-m-h).
\]
The displayed limits hold even when a product vanishes, by differentiating Puiseux series. After substituting \(\bar g=ak+U\) and collecting terms first, the largest exponents of \(\mathcal C_3,W_{11}\) change formula only at \(m=1\). The following coefficients suffice.

| Range | Equation | Highest coefficient |
|---|---|---|
| \(m<1\) | \(\mathcal C_3\) | \(1/2\) |
| \(m=1\) | \(\mathcal C_3,\ W_{11}\) | \((4V+1)/2,\ -2i(20V-1)\) |
| \(1<m<2\) | \(\mathcal C_3\) | \(2Vm^2\) |

The middle pair cannot both vanish. The two outer coefficients are nonzero. This exhausts the places above infinity, hence a moving \(k\) is impossible. A constant \(k\) gives constant \(a,b\), and level two then gives constant curvature, torsion and Frenet quadrupole as in [the cubic recovery lemma](fibers.md). Exchanging the barred variables proves the second assertion about a stationary slope. \(\square\)
