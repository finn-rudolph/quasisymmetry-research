# Phase locking at a vacuum resonance

**CLAIM, internal proof.** The cubic term forces a common reflection of a first harmonic and its double. In a class of families it then forces the exact return map to be the identity, hence zero shear. This strengthens [vacuum.md](vacuum.md) even when the two individual amplitudes have arbitrary meridional polarizations. The mean field and all higher forcing at the other angular frequencies enter as unknowns. We again need the vacuum to extend over the enclosed solid.

## 1. Results

Use the assumptions and normalization of [vacuum.md, §1](vacuum.md). In particular the family of fields is analytic in a parameter $e$ at the azimuthal vacuum, and the invariant tori with $B(|B|^2)=0$ need exist only on a sequence tending to zero, converging in $C^1$ to the rotation of the reference boundary. Write $\chi=\phi+u+h$ as there. Let $n\ge2$.

**Theorem.** Suppose the coefficient of $e$ in $h$ has exactly the two nonzero frequencies $n,2n$. Then on a generic circular section, or an open dense set of smooth sections for this $n$, this coefficient is odd in $\phi$ in a suitable angular origin.

Moreover, fit the origin analytically so a fixed real linear functional of the cosine amplitude at $n$ is zero, using a functional nonzero on its leading sine amplitude. Suppose the **first** nonzero even coefficient of the zero-mean part $h$ in this origin, if present, is supported on $n,2n$. Then $h$ is odd, $\nabla u=0$ and the return is exactly the identity on a common tube for every sufficiently small $e$. In particular any smooth filling in the problem has zero shear here. One may take a single residual set of sections for all $n$.

As in vacuum.md, for the second conclusion it suffices instead to impose just two scalar conditions on each other cosine amplitude at each order, annihilating the two data of [generic.md, (1)](generic.md), or any linear functionals separating its homogeneous kernel. Use the generic set for all of these kernels in that case. This is one way of allowing infinitely many other harmonics to respond to the boundary. The first conclusion requires **no** restriction on higher coefficients. Only a finite order obstruction will be used at any first departure from the reflection.

## 2. Normalization at the first incompatible phase

The quadratic Theorem A of vacuum.md forces each of the two leading frequencies to be a standing wave. Choose the origin for the fundamental as stated using such a standing wave. If either conclusion fails, let $m\ge1$ be the first order of the even part. For failure of the first conclusion $m=1$. If no such order exists the exact return follows just as in Theorem C there.

Write $t=n\phi$ in §§2–4 only. By Theorem B there, with scales $e,e^m$, the first cosine at $n$ must vanish by the phase fit. The first nonzero even term is a cosine at $2n$, proportional to its leading sine if the latter is present. Moreover $\nabla u=O(e^{m+2})$ by analyticity. In the alternative formulation with conditions on the other modes, Theorem B puts them in their homogeneous kernels at order $m$ so they vanish at that order. We may now write
$$
\begin{split}
 h={}&e\,[f_e\sin t+g_e\sin(2t+\alpha)]
       +n e^{m+1}\,[F_e\cos t-G_e\cos(2t+\alpha)]\\
    &+e^2 h_o^*+e^{m+1} h_e^*,\\
 \sin\alpha={}&\lambda e^{m-1}+O(e^m),\qquad \lambda\ne0 .
\end{split}                                                   \tag{1}
$$
Here $f_e\to f\ne0,\ g_e\to g\ne0,\ F_e\to\lambda F,\ G_e\to\lambda G$, and the starred terms are odd and even, respectively, outside the two frequencies. For $m=1$ use the fixed phase of the second standing wave, allowing a pure cosine. For $m>1$ take $\alpha$ with the indicated leading sine matching the even term and $\cos\alpha\to1$. Rotating the two actual coefficients at $2n$ into these directions gives (1) with analytic data. Denote $p=n^2$. The amplitudes $f,F$ solve $L_n=0$, and $g,G$ solve $L_{2n}=0$. All the operators and moments below are those of vacuum.md. In particular $W_n(f)=W_{2n}(g)=0$ on $\partial D$.

## 3. The forced boundary conditions

Set $X_f=R^2\nabla f$ on the section and use it also for differentiation. We claim on the reference boundary
$$
 W_n(F)=R^2 Q_1/2,\qquad W_{2n}(G)=-R^2 Q_2,
 \tag{2}
$$
where
$$
\begin{split}
 Q_1={}&-2pfg/R^2+3\nabla f\cdot\nabla g/2-6g f_R/R
 -3 f_R g_R/(2p)\\
 &+\big[X_f(R^2g_R)-X_g(R^2f_R)/2\big]/(pR^3),\\
 Q_2={}&pf^2/(2R^2)-3|\nabla f|^2/2+3f_R f/(2R)
 +3 f_R^2/(2p)-X_f(R^2 f_R)/(2pR^3).
\end{split}
$$

To avoid any shape differentiability assumption, use the **average** section point of the orbit on $[-\pi,\pi]$ in $\phi$ as its parameter. This is an invertible near-identity change of the starting point at zero on smaller neighbourhoods by the ODE, also for trial fields before imposing closure. Orbits are closed on the selected tori by vacuum.md, §2. Expand their squared strength at fixed average point and take the Fourier coefficients against $\sin t,\sin(2t+\alpha)$, respectively. Both must vanish on the actual averaged section. The linear terms in $f_e,g_e$ vanish identically in those projections, so no rate of boundary convergence is needed. At order $e^{m+1}$ the linear coefficients from $F_e,G_e$ tend after scaling to $-2\lambda W_n(F)/R^2,\lambda W_{2n}(G)/R^2$.

For the quadratic terms use
$$
 h_1=f\sin t+g\sin(2t+\alpha),\qquad
 Y=-\frac{X_f}{n}\cos t-\frac{X_g}{2n}\cos(2t+\alpha).
$$
For the trial $e h_1$ the first trajectory correction is $Y$, and the second, of zero average, obeys
$\partial_\phi Y_2=(DX_{h_1})Y-h_{1,\phi}X_{h_1}$, with right side of zero mean. The strength squared at second order is
$$
 R^{-2} h_{1,\phi}^2+|\nabla h_1|^2+
 2R^{-2}Y h_{1,\phi}-4R^{-3}Y^R h_{1,\phi}
   +3R^{-4}(Y^R)^2-2R^{-3}Y_2^R .
$$
Here superscript $R$ denotes the first component. The two projected coefficients are $Q_1\sin\alpha,Q_2\sin\alpha$, by multiplying the harmonics and integrating the last term by parts. See also the exact check below.

For precision when $m>1$, at any fixed average point the squared strength along the trial orbit for a purely odd perturbation and zero mean field is even by reversal and uniqueness. For a Taylor remainder of order three, subtract that trial remainder. This costs $O(e^2 e^m)$ by smooth dependence, since the actual departure from the odd trial is $O(e^m)$. Its even strength remainder paired with $\sin(2t+\alpha)$ contributes $O(e^3|\sin\alpha|)$ and its pairing with $\sin t$ is zero. The same estimates on the quadratic part show that every term using a starred amplitude or a higher correction to the leading $f,g$ costs $O(e^{m+2})$ in these projections. In detail an odd correction of size $O(e^2)$ pairs either with an even amplitude of size $O(e^m)$ or with another odd amplitude and the extra factor $\sin\alpha$. All even terms beyond the leading phase have size $O(e^{m+1})$. The mean gradient is already $O(e^{m+2})$. Taking the limits at the reference boundary gives (2).

## 4. The cubic stream

Put $\omega=R^{-1}dR\wedge dz$ and $Q(f,g)=\omega(X_f,X_g)=R^3\det(\nabla f,\nabla g)$. At order $e^{m+2}$ the return displacement divided by $2\pi$ has, besides $X_{u_{m+2}}$, stream $\lambda H$ where
$$
 H=\tfrac12 Q(f,F)-\tfrac14 Q(g,G)
       -\frac1{8p}(X_f+pf)\,Q(f,g).
 \tag{3}
$$
In particular we must have
$$
 \int_D q\,\Delta_*H\,dR\,dz/R=0
             \quad(\Delta_*q=0).                              \tag{4}
$$
Indeed all earlier displacement coefficients vanish everywhere, so (3) must be compensated on the limiting boundary and the Neumann and Dirichlet argument of vacuum.md gives (4).

Here are details of the expansion. The quadratic stream (2) of vacuum.md applied to (1) gives just the first two terms. Other frequencies cannot pair until order $m+3$. For the pure cubic coefficient with $h_1$ consider the closed two-form
$$
 \Omega=\omega+e\Omega_1,\qquad
 \Omega_1=h_{1,\phi}\,\omega-d\phi\wedge\iota_{X_{h_1}}\omega ,
$$
whose kernel gives the line ODE. Closure follows from $\operatorname{div}_\omega X_{h_1}=-h_{1,\phi\phi}$. For the vertical change of section coordinates generated by $Y$ above at fixed $\phi$ we have $\mathcal L_Y\omega=-\Omega_1$. Pullback by its time $e$ flow therefore gives
$$
 \omega+\tfrac12 e^2\mathcal L_Y\Omega_1
           +\tfrac13 e^3\mathcal L_Y^2\Omega_1+O(e^4).
$$
There is no linear velocity now, so through cubic order the return displacement is obtained by averaging the mixed terms, with velocity $V$ given by $\iota_V\omega=-\Omega(\partial_\phi,\cdot)$ to these orders in the new variables. Both the linear and quadratic returns of $h_1$ vanish for all $f,g,\alpha$. Hence the periodic change has no conjugation effect on the cubic return. Cartan's formula gives the cubic stream as one third the average of
$$
 (\iota_Y\mathcal L_Y\Omega_1)(\partial_\phi)
   =(Y-h_{1,\phi})\,\omega(X_{h_1},Y).
$$
For example $\iota_Y\Omega_1(\partial_\phi)=\omega(X_{h_1},Y)$, and the commutator contributes $h_{1,\phi}\omega(Y,X_{h_1})$. Thus the average divided by three equals $-\sin\alpha\,(X_f+pf)Q(f,g)/(8p)$. This also follows directly from
$$
 \omega(X_{h_1},Y)=Q(f,g)
 \big[\sin(2t+\alpha)\cos t-\sin t\cos(2t+\alpha)/2\big]/n .
$$
For (1) the cubic expression may use just $e h_1$ to the indicated precision. Indeed the return of a purely odd trial vanishes identically, so every Taylor coefficient of the displacement for zero mean has at least one even input. This gives error $O(e^{m+3})$ both from replacing the inputs in the cubic and from the terms of order four or higher, by the same subtraction as in §3. The mean contributes linearly at the order in question. This proves (3)–(4).

## 5. Independence of eight moment columns

Let $E_n,E_{2n}$ be the homogeneous kernels on the whole disk. At the ordinary parameters of [generic.md](generic.md) they are two-dimensional and (2) can be solved by setting the two interior data of each solution to zero. These particular solutions $F,G$ are respectively bilinear in $(f,g)$ and quadratic in $f$. Any difference in the solutions adds to $\Delta_* H$ a linear combination of the two quadratic columns $D_n,D_{2n}$ in vacuum.md. Take as six more columns the coefficients of the expression $\Delta_*H$ with the particular solutions in bases for $\operatorname{Sym}^2 E_n\otimes E_{2n}$. We prove that all eight moment columns are independent generically. This excludes (4) since $f\otimes f\otimes g$ is nonzero.

For circles use $w,v,t,s,\tau$ of vacuum.md, §4. The forced solutions also have convergent bidisk expansions with analytic limits at $\tau=0$ and locally meromorphic dependence along the positive parameter interval. To see this, for boundary data $W_j(S)=B$ the right side of the recurrence (5) there is the Fourier coefficient of $B/\sqrt R$. It is the boundary restriction of an analytic bidisk function built from the homogeneous solutions and their derivatives. At index $m\ge0$ the coefficient divided by $\tau^m$ is $\sum_{l\ge0} b_{m+l,l}\tau^{2l}$ for its bidisk coefficients $b_{a,b}$. This is analytic at zero, locally meromorphic on the real interval, and grows slower than any fixed exponential greater than one by Cauchy estimates on arbitrarily large compact subdisks of radius less than one. The same holds at negative indices with the variables exchanged. Clearing the local parameter poles, the center data prescribe $c_0$ and the difference of the two first coefficients, and the zero row prescribes their sum. The same transfer estimate as for (5) there applies with this forcing by summing the geometric bounds with a slightly smaller exponent. This proves the assertion. Hence the normalized moments used in (6) there, with **both** $s^m$ and $t^m$ tests, limit to Taylor coefficient tests on the two lines $v=1$ and $w=1$, up to common invertible analytic factors.

On $v=1$ put $x=w+1$, $r=1-2p$, $u=1-8p$. The limiting homogeneous solutions satisfy
$$
       f=a+b x^r,\qquad g=c+d x^u                              \tag{5}
$$
with $a,b$ independent linear functionals on the complexified $E_n$ and $c,d$ independent on $E_{2n}$. The other line gives their conjugate functionals in the real even and odd bases. In particular $b,\bar b$ are independent, as are $d,\bar d$. At the center $w=v=1$ the even amplitude of value one has $w$ derivative $-p/2$ at frequency $n$ by $W_n=0$, and the odd amplitude has $w$ derivative $i/2$. This verifies the assertion since $r\ne0$ and similarly $u\ne0$.

We use the coefficients at just three powers in $\Delta_* H$ on $v=1$. They are listed here after division by the common factor $-i/4$.
$$
\begin{array}{c|c|c}
 \text{power of }x & \text{monomial}&\text{multiplier}\\ \hline
 2r+u-1& b^2 d&
 \dfrac{6(p-1)^2(4p-1)P_6}{(4p+1)^2(4p+3)(5p-1)(16p+1)(16p+3)(20p-1)}\\[2mm]
 r+u-1& a b d&
 \dfrac{16(p-1)^2(4p-1)P_5}{15(4p+1)(8p-1)(16p+1)}\\[2mm]
 2r-1& b^2 c&
 \dfrac{-64(p-1)^2(4p-1)P_4}{15(4p+1)^2}
\end{array}                                                    \tag{6}
$$
Here
$$
\begin{aligned}
 P_6={}&4005888p^6+497152p^5-117504p^4-41760p^3+3856p^2+840p-123,\\
 P_5={}&2560p^5+25056p^4-6456p^3+874p^2-96p+3,\\
 P_4={}&128p^4-104p^3-34p^2+18p-3.
\end{aligned}
$$
They are positive for $p\ge4$ by grouping adjacent degrees or expanding at $4$.

Here is a derivation and a way of checking that arbitrary integration constants do not enter (6). For a solution $S$ at squared frequency $P$ with $W(S)=B$ on the limiting line, use the continued boundary relation and the interior equation before restriction:
$$
\begin{aligned}
 S_v&=2(B-P S)/x-S_w,\qquad
 S_{wv}=P S/(w+v)^2-(S_w+S_v)/(2(w+v)),\\
 S_{ww}+2P S_w/x&=2B_w/x-B/x^2,\\
 (\partial_w+1/(2x)) S_{vv}&=P S_v/x^2-4P S/x^3+3B/(2x^3).
\end{aligned}                                                  \tag{7}
$$
The second equation of the first row holds in the interior. Restriction of the boundary relation uses $s=\tau^2/t$ as in vacuum.md. Differentiate that interior equation twice in $v$ for $S_{vvv}$, retaining the derivative of $1/(w+v)$, then restrict. These are all the transverse derivatives needed. In computing (2)–(3) use $X_f S=2R^2(f_w S_v+f_v S_w)$, $Q(f,S)=-2iR^3(f_w S_v-f_v S_w)$ and $\Delta_*=4\partial_w\partial_v-2(\partial_w+\partial_v)/(w+v)$.

For a term of weight $l$, $S$ has power $x^l$ with possible polynomials in $\log x$, and each derivative reduces the weight by one. In (7) the solution for $B=B_0 x^l$ has coefficient $(2l-1)B_0/[l(l+2P-1)]$ when the denominator is nonzero. At $l=0,1-2P$ replace the denominator with $2l+2P-1$ and multiply by $\log x$. The two transverse integrations for $S_{vv},S_{vvv}$ allow additional weights $3/2,5/2$ from $x^{-1/2}$. Further logarithms at a resonant weight do not change that weight. Substitution of these rules in (2), (3) and (7) gives (6). [cubic.py](cubic.py) computes the multipliers in exact rational functions and checks the angular averages of §§3–4 for an arbitrary phase. Its [output](cubic.txt) also records the other principal terms, some of which could be confused with a free quadratic column.

In detail the input weights are $0,r$ for an $f$ slot and $0,u$ for a $g$ slot, with the two additional positive weights allowed for each. The imposed data in (2) add the two input weights. In their solutions one may also replace the pair of weights by a single $0,1-2P,3/2,5/2$. When the homogeneous zeroth derivative is added to $F$ or $G$, its entire homogeneous extension can first be removed as a quadratic column, because the two independent powers in (5) span these zeroth derivatives. The remaining transverse constants have just the positive weights. In $\Delta_* H$ the total weight decreases by one. The quadratic columns have powers $r-1,u-1$ and those powers plus $3/2$ by (7) of vacuum.md. None enter (6). For the cubic slots the three indicated sums $2r+u,r+u,2r$ can be made only as indicated, since $r\le-7$, $u=4r-3$ and every positive replacement is at most $5/2$. The terms in (6) have no logarithms. Thus none of the omitted constants or powers can alter the three coefficients. A finite sum of powers and logarithms has unique coefficients as an analytic germ near $x=2$, for example by continuing along $0<x\le2$.

Any linear dependence of the limiting moment columns must therefore annihilate $b^2 d,a b d,b^2 c$ and the three conjugate functionals. They span all six cubics of bidegree $(2,1)$. Indeed in the bases $b,\bar b$ and $d,\bar d$, the first three span $b^2d,b\bar b d,b^2\bar d$, and the conjugates give the rest. The two remaining columns are independent by (7) of vacuum.md. This proves the asserted independence at the limit. Take a finite nonzero minor from the two sets of Taylor coefficient rows.

The normalized minor is meromorphic along the positive circle interval, so it suffices off a locally finite exceptional set. Translation in $z$ and common dilation preserve the test with the appropriate change of coordinates. For general smooth disks use the marked operators and analytic paths of [generic.md](generic.md). For each forced solution first obtain the homogeneous amplitudes with sufficiently many derivatives for (2), then apply the same meromorphic inverses at the regularity needed for the moments. For example the homogeneous data in $C^{7,\alpha}$, forced solutions in $C^{5,\alpha}$ suffice. Continue the finite test functions using their Dirichlet data on the fixed parametrizing disk. This gives the stated open density and residual results and finishes the proof.

**Limits.** The argument excludes a first relative phase departure at the specified pair even if the boundary has no expansion. It does not exclude a first even input at a new frequency. Nor does it handle arbitrary leading spectra with other frequency sums, higher leading orders with additional intervening terms, non-vacuum fields, exceptional sections or isolated finite-amplitude fields. A cubic test only uses sums of three signed frequencies that are zero.

Reproduce the algebra with

    SW_MEM_GB=1 swarm/sw run X170 swarm/X170/cubic.py
