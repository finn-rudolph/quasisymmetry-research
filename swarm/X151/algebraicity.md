# Algebraicity from a curvature–torsion relation

**Theorem A, written proof with exact rational identities, internally checked.**
On the real branch of [the brief](BRIEF.md), assume the equations through level 5
(Riccati, $Q_2,C_{32},Q_3,Q_4$ suffice). Suppose curvature varies on an arc and
a nonzero polynomial in curvature and torsion vanishes there. Then on a
subarc the entire lower state is algebraic over $\mathbb C(k)$. For an
analytic germ this holds on the germ. In particular every transcendental
analytic candidate has algebraically independent curvature and torsion.
No spatial closing assumption, pressure sign, shear restriction or reflection
symmetry is used. This reduces, for example, the constant torsion, constant
$T_q$, and affine $T_q$ in $k^{-2}$ cases to the algebraic-orbit problem.

## Equations

Use $D=d/ds$, $E=k\,d/dk$, $h=k^{-2}$, $n=\nu$, $I=I_2$, and
$$
 x=-n\sigma,\qquad p=k'/k+x=P_q,\qquad T=\tau-I+nh=T_q,\qquad w=Dp.
$$
Here $p$ denotes a quadrupole component, with $\mathrm{pp}=p_\psi(0)$
reserved for the pressure derivative. In particular our $x$ includes the
factor $n$. Restrict to an open arc where $k'\ne0$ and $T$ is an analytic
algebraic function of $k$, which is possible by squarefree factorization
and avoiding the finitely many exceptional values. Put $T_i=E^iT$ and
$W=n^2(1-h^2)+2nhT$. Then
$$
 Dk=k(p-x),\quad Dx=x^2+W,\quad DT_i=(p-x)T_{i+1}.
$$
Take a subarc with $p\ne0$ if possible. $Q_2$ has coefficient $8p/3$
on $Dw$ and no higher derivative, so determines $Dw=F$. The resulting
ODE has analytic coefficients. The case $p\equiv0$ also gives an analytic
ODE in $k,x$. We work in fields of analytic germs.

On the $p\ne0$ chart, make the $Dw=F$ substitution everywhere, including
inside derivatives. Use the necessary rows
$$
 C=C_{32},\qquad H=Q_3+\frac{2x}n(DC-2pC).
$$
Coefficient identities used below are proved by [algebraicity.py](algebraicity.py)
with [jet.py](jet.py), [pfiber.py](pfiber.py) and [high.py](high.py),
using [X87's E1–E5 geometry](../X87/boozer.py). The only divisions are by
nonzero numerical constants and units $k,n,p$ (the $p=0$ test uses the
undivided $Q_2$). In particular no curvature speed or norm of a complex
quadrupole has been inverted in the row computation.

## 1. A moving $p$ cannot be transcendental over $k$

Suppose $p$ transcendental over $K=\mathbb C(k,T)$, a finite extension of
$\mathbb C(k)$ closed under $E$. Set
$$
 e=1/p,\qquad y=x/p,\qquad v=w/p^2,\qquad \partial=eD.
$$
Then $e^3F,e^4C,e^6H$ are polynomials in $e,y,v$ over $K$ of total
degrees in $y,v$ at most $2,3,4$ respectively. The differential equations are
$$
 \partial e=-ev,\quad \partial|_K=(1-y)E,\quad
 \partial y=y(y-v)+e^2W,\quad
 \partial v=e^3F-2v^2.
$$
At $e=0$ the last two right hand sides are
$U=y(y-v)$ and $V=-3v^2+(2+y/2)v+y/2$. The specialization of $-2k^2 e^6H$ is
$$
 R=-32v^4+32v^3 y+8v^3-20v^2y^2+80v^2y+45vy^3
 +98vy^2-72vy-176v+45y^3-32y^2-40y+64.
$$
This cancellation removes every profile and every torsion jet. $R$ and
$L=U R_y+V R_v$ have nonzero resultant in $v$. They retain the full
degrees $4,5$ in $v$ of the scaled row and its $\partial$ derivative.
Thus the original two rows also have a nonzero resultant over $K(e)$,
so $y$ is algebraic over $K(e)$. The degree bound and nonzero constant
leading coefficient of $R$ in $v$ give the same conclusion for $v$.

Take a Puiseux expansion at $e=0$ over $\overline K$. Derivations
on separable algebraic extensions are unique, so the displayed equations
can be used coefficientwise. More explicitly, on the Puiseux field the
derivation is $(1-y)E-ev\,d/de$ with $E$ acting on the coefficients.
We use this formula or its multiple by $1/y$ only where it preserves the
valuation ring and its maximal ideal.

### Bounded $y$

Here $v$ stays bounded by the quartic equation. The two residues are
common zeros of $R,L$, hence constants since the resultant is nonzero and
the leading coefficient in $v$ is constant. Thus $U=V=0$. Of the three
stationary pairs $(0,0),(0,2/3),(1,1)$ only $(1,1)$ satisfies $R=0$.
At this pair the residues of $k^2 e^4 C$ and $5n^3 e^{10} Q_4/108$ are
$$
 14k^2T-13k^2 I+37n,\qquad 98k^2T-91k^2 I-61n .
$$
Subtracting seven times the first from the second gives $-320n\ne0$.

The bound used on $Q_4$ is after reduction. In the raw row the largest
weight is 12 with $x,p$ of weight one and $D^jp$ of weight $j+1$.
In $D$ the top action raises weight by one. The next action lowers
weight by one, from $W\partial_x$ and the weight-one part of
$F\partial_w$. All other terms are lower. The code propagates these
first two contributions to every $D^jp$ needed in the raw row.
Weight 12 vanishes exactly, weight 11 is absent, and only the
weight-10 part remains to evaluate at $(1,1)$. Thus approaching the
stationary pair at an unknown rate does not contaminate the residue.

### Unbounded $y$

Put $\lambda=1/y=p/x$ and $z=v/y=w/(px)$. The quartic and the total
degree bound give bounded $z$. Multiply the scaled rows for $F,C,H$
by $\lambda^2,\lambda^3,\lambda^4$, respectively, and call the resulting
polynomials $\widehat F,\widehat C,\widehat H$. For $\delta=\lambda\partial$,
$$
 \delta|_K=(\lambda-1)E,\quad \delta e=-ze,\quad
 \delta\lambda=\lambda(z-1-W\lambda^2e^2),\quad
 \delta z=\widehat F-z(z+1+W\lambda^2e^2).
$$
At $e=\lambda=0$ the residue of $z$ solves
$z(-32z^3+32z^2-20z+45)=0$, so is constant. The last equation then
gives $z(4z+1)=0$ at the residue. Hence $z\to0$.
At the origin in $e,\lambda,z$ the two constraints read
$$
 \begin{aligned}
 k^2\widehat H&=-45(\lambda+z)/2+O_2,\\
 \widehat C&=7T_1-11T_2/2+T_3\\
 &\quad +(27nh-T/2+5T_1/2+6T_2-3T_3-5I)\lambda
 +(9T/2+T_1/2-T_2)z+O_2 ,
 \end{aligned}
$$
where $O_2$ has total degree at least two. Therefore
$E(E-2)(E-7/2)T=0$, i.e.
$T=A+B k^2+C_* k^{7/2}$ locally for constants $A,B,C_*$.
In particular all $T_i$ are regular at $k=0$. The Jacobian in $\lambda,z$
is invertible over $K$, since after setting $z=-\lambda$ the linear
coefficient in the second equation is $27n/k^2+O(1)$ at zero.
Thus $\lambda,z$ have unique formal series in $e$ with zero constant
terms, even among Puiseux solutions. This follows by equating successive
coefficients, using the same invertible matrix at every order.

Suppose $\lambda=f e^m+\cdots$ with $f\ne0$. Through order $m-1$
the coefficients of $z$ are regular at $k=0$, by the first equation
and the fact that $k^2\widehat H|_{\lambda=0}$ has regular coefficients
there. Likewise $\widehat C|_{\lambda=0}$ has regular coefficients
(the two regularity checks use the entire polynomials).
At order $m$ the first equation gives $[e^m]z=-f+O(1)$, with the
remainder regular at $k=0$. The second gives
$(27n/k^2+O(1)) f=O(1)$, so $f=O(k^2)$. But
$\delta\lambda/\lambda\to-1$ and $\delta e/e\to0$ force $Ef=f$,
or $f=c k$. This contradicts $f\ne0$. Identical zero $\lambda$ is
impossible since $p\ne0$. This finishes the proof that $p$ is algebraic.

## 2. The independent tilt test

Suppose $x$ transcendental over the now algebraic field of $p,T,k$.
Then $D$ acts on coefficients as $(p-x)E$, and every row is a polynomial
identity in $x$. Define
$$
 r=(p,T),\quad G=r\cdot r,\quad N=Er\cdot Er,\quad
 J=\det(r,Er),\quad d=2-4b_{20}+2b_{02}-\mathrm{pp}.
$$
The $x^2$ coefficient of $3Q_2$ gives $4E^2G-2EG=-d k^2$, so
$$
 G=a+b\sqrt{k}+c k^2,\qquad c=-d/12,\qquad
 S=E(E-2)(E-1/2)G=0.
$$
First take $p\ne0$. Substitute $w=(p-x)Ep$ in the already reduced rows.
The coefficients of $x^3$ in $C$ and $x^4$ in $k^2H$, using the equation
for $d k^2$, are respectively
$$
 (E-2)(E-7/2)J+\frac{T}{2p}S,\qquad
 15EG-\frac{15}{2}E^2G+(2E-7)(E-3)N-\frac{2Ep}{p}S .
$$
For example these are $p\widehat C,p^2 k^2\widehat H$ at
$\lambda=0,e=1/p,z=-Ep/p$. Hence
$$
 J=j k^2+\ell k^{7/2},\qquad
 N=-3b\sqrt{k}/8+u k^3+v_* k^{7/2}.
$$
In $J^2=GN-(EG)^2/4$ compare powers of $\sqrt{k}$. The coefficient of
$k$ gives $-7b^2/16=0$. Now the coefficient of $k^4$ gives $j^2=-c^2$,
and that of $k^7$ gives $\ell^2=0$. Reality on the arc makes $c=j=0$.
Thus $G$ is constant and $J=0$. With $p\ne0$ real, the equations
$r\cdot Er=\det(r,Er)=0$ give $Er=0$. But for constant $p,T$ the
$k^{-4}$ term in the $x^0$ coefficient of $Q_2$ is $8n^2G/3$, forcing
$G=0$, a contradiction.

If $p\equiv0$, $G=T^2$ and the $x^0$ coefficient of $Q_2$ is
$$
 \frac{8n^2}{3k^4}(G+EG/2)+\frac{n^2d}{3k^2}
 + k^{-2} T\,A(T,T_1)+B(k,T,T_1)
$$
for polynomials $A,B$ with constant coefficients. At a place above
$k=0$, $T$ and $T_1$ are bounded since $T^2=G$. Comparing the two
most singular possible powers first forces $a=b=0$. Then $T=O(k)$
and the $k^{-2}$ coefficient is $4n^2 c/3$, so $c=0$.
Thus $T=0$, and the first-order system alone gives
$k''=-n^2 k+n^2/k^3$ and $(k')^2+n^2(k^2+k^{-2})=\mathrm{const}$.
As $x=-k'/k$ this too contradicts transcendence.

Finally, with $x,p,T$ algebraic, $D=(p-x)E$ on the field of the germ,
so every higher jet is algebraic as well. This proves Theorem A.

## Reproduction

From the repository root run
```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/algebraicity.py
```
[Transcript](algebraicity.txt). The rows are identities of rational
polynomials with all profile constants left free. No numerical
specialization or modular zero-set inference is used.
