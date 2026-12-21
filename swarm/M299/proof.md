# M299: a rigid ellipse turns uniformly

Lane M299, 20 December 2026. Setting and notation: [BRIEF.md](BRIEF.md) (third order P4, particular branch,
$B_0=\eta=1$, $I_0=0$, $n\ne0$, $k>0$).

## 0. Statement

**The stratum.** $A>1$, $e^2=A^2-1$, and
$K=A+e\cos\phi(l)$, $K\sigma=-e\sin\phi(l)$, with $\tau$ fixed by Riccati. Put
$$u=\phi',\qquad w=\tfrac u2-n ,\qquad S:=-K\sigma=e\sin\phi .$$
Then $(K,S)$ lies on the conic $S^2=-K^2+2AK-1$, $DK=-Su$, $DS=(K-A)u$, and
$(p,Y)=w\,(-S/K,\;A-1/K)$, $x=nS/K$. Only $e^2$ occurs, never $e$.

**Theorem 1.** Let $\phi$ be a $C^5$ function on an interval, $A>1$, $n\ne0$, and suppose that the stratum data
satisfy $Q_2=0$ and $C_{32}=0$ identically for some constants
$I_2,b_{20},b_{11},b_{02},\mathrm{pp},c_{30},c_{21},c_{12},c_{03},I_4,j_2\in\mathbb C$. Then $u=\phi'$ is constant.

The same holds with $Q_3$ in place of $C_{32}$ if the solution is known to be algebraic (§3, Remark); $Q_3$ is not
needed for Theorem 1.

**Corollary 2 (the stratum is classified).** Every P4 solution on the particular branch whose first-order ellipse
has constant shape ($\operatorname{tr}MM^{\top}$ constant) is one of
- Killing data ($u\equiv0$),
- the conic with $G\equiv0$ ($u\equiv2n$, `m23`),
- a conic (C) with $\omega=u/2\ne n$, which is `x31` with $H=0$ (Theorem A of
  [M277 classification.md §3](../M277/classification.md)).

There is no rigid ellipse that turns non-uniformly, neither as a local arc nor periodic. This is wanted item 1 of the
brief. ($A=1$ is $e=0$: $K\equiv1$, $\sigma\equiv0$, Killing.)

**Corollary 3 (vacuum).** In vacuum ($\mathrm{pp}=I_2=I_4=0$) the P4 solutions with a first-order ellipse of
constant shape are the Killing data and the single conic orbit of M277's Theorem C (degree 20). In M126's picture:
an orbit whose hyperbolic point stays on a circle $\cosh d=A$ is that conic or a fixed point.

Evidence: a written proof (this file) whose computational steps are exact (python-flint and sympy over
$\mathbb Q(i)$) and are checked on the raw rows by a second, independently written engine modulo a prime; §5.
Internally checked, not refereed.

## 1. The rows on the stratum

`rows.py` substitutes the stratum into X162's rows (`cartesian.raw(top=4, plateau=False)`, the rows of `p4lib.py`):
the jets $P_j=D^jp$, $T_j=D^jY$ become polynomials in $S,K,1/K,A,n$ and $w_j=D^jw$. Result: $Q_2$ has 42 terms,
$C_{32}$ 365, $Q_3$ 1154; only even powers of $k$ occur. Check V1 (`check_rows.py`, [check_rows.txt](check_rows.txt)):
at six random points of $\mathbb F_p$ the polynomials equal the raw rows evaluated through `p4lib.axis_jets` on
series built from $\phi$ alone.

$Q_2$ in collected form (`q2form.py`, exact; $B:=8b_{20}-4b_{02}+2\mathrm{pp}$):
$$
\begin{aligned}
\tfrac32Q_2={}&4e^2(ww''+w'^2)+e^2\frac SK\,w'(8w^2-2nw)-Sw'\\
&-2e^2nw^3\Big(1+\frac AK\Big)+w^2\Big[e^2n^2-2A+\frac2K-\frac{4e^2nI_2}{K}\Big]\\
&+nw\Big[(B-2)A+\frac{5-B}{K}+2I_2^2\Big(1-\frac AK\Big)-3K\Big]\\
&+3n^2K\big(b_{20}-b_{02}-\tfrac12\big)+An^2\big(2-\tfrac B2\big)-n^2I_2^2+2nI_2-\mathrm{pp}
 +3nb_{11}S\Big(n+\frac{2Aw}{K}\Big).
\end{aligned}\tag{1.1}
$$
The $c$-constants enter $C_{32}$ only through $\operatorname{span}(1,K,S)$, and $Q_3$ only through
$\operatorname{span}(1,K,S,p,Y)$ (printed by `rows.py`).

## 2. Step T3: a solution with $w$ not constant is algebraic

Let $w$ be non-constant. Where $w\ne0$, (1.1) is an ODE $w''=F(K,S,w,v)$, $v:=w'$, with
$F\in\mathbb C[K,K^{-1},S][w,w^{-1},v]$, real-analytic, so $w$ is real-analytic there. (If $w$ vanished somewhere and
were not identically zero, apply the result below on an interval where $w\ne0$: $w$ is a non-zero constant there,
which contradicts continuity at an end point of a maximal such interval. So it is enough to treat an interval with
$w\ne0$, $w$ analytic and not constant.)

On the phase space $\{(K,S)\ \text{on the conic}\}\times\{(w,v)\}$ the flow is
$X=u\,\partial_\phi+v\,\partial_w+F\,\partial_v$, $\partial_\phi K=-S$, $\partial_\phi S=K-A$. Put
$$g_1:=C_{32}\big|_{w''=F,\;w'''=XF,\;w''''=X^2F},\qquad g_1=f_2v^2+f_1v+f_0,\qquad Xg_1=h_3v^3+h_2v^2+h_1v+h_0,$$
with $f_j,h_j\in\mathcal R:=\mathbb C[K,K^{-1},S][w,w^{-1}]$. Along the solution $g_1=0$ and $Xg_1=0$.

**Lemma 2.1 (exact; `algebraic.py`, [algebraic.txt](algebraic.txt)).** $g_1$ has 193 terms and is quadratic in $v$;
$Xg_1$ is cubic. The degrees in $w$ and the top coefficients are
$$
\begin{array}{lll}
\deg_wf_2=1,&\hat f_2=-6e^2/K; &\deg_wf_1\le2;\qquad \deg_wf_0=4,\ \ \hat f_0=-5n(A^4-1)/K;\\
\deg_wh_3\le0; &\deg_wh_2=2,\ \ \hat h_2=12e^2S/K^2; &\deg_wh_1\le3;\qquad \deg_wh_0=5,\ \ \hat h_0=-10n(A^4-1)S/K^2 .
\end{array}
$$
None of the constants $I_2,b_{\cdot\cdot},\mathrm{pp},c_{\cdot\cdot},I_4,j_2$ occurs in these top coefficients.

**Lemma 2.2.** $R:=\operatorname{Res}_v(g_1,Xg_1)\in\mathcal R$ (formal degrees 2 and 3) has degree exactly 13 in $w$,
with top coefficient $\pm\hat f_2\,(\hat f_2\hat h_0-\hat f_0\hat h_2)^2=\pm\hat f_2\,\big(120\,e^2n(A^4-1)\,S/K^3\big)^2\ne0$.

*Proof.* The resultant is homogeneous of degree 3 in $(f_j)$ and 2 in $(h_j)$, and in each of its monomials the
indices add up to $2\cdot3=6$. Give $f_j$ the bound $4-\tfrac32j$ and $h_j$ the bound $5-\tfrac32j$ for the degree in
$w$; by Lemma 2.1 all coefficients respect their bounds, with equality exactly for $f_2,f_0,h_2,h_0$. Hence every
monomial of $R$ has degree $\le3\cdot4+2\cdot5-\tfrac32\cdot6=13$ in $w$, and the coefficient of $w^{13}$ is the
resultant of $\hat f_2v^2+\hat f_0$ and $0\cdot v^3+\hat h_2v^2+\hat h_0$, which is
$\pm\hat f_2\,(\hat f_2\hat h_0-\hat f_0\hat h_2)^2$. `algebraic.py` checks the combination exactly, and the degree 13
and the top coefficient on one full resultant at a rational point. $\square$

So $R(K,S,w)$ is a non-zero element of $\mathcal R$ for every $A>1$, $n\ne0$ and all constants, and it vanishes along
the solution. With $z=e^{i\phi}$, $K,S\in\mathbb C[z,z^{-1}]$; $z$ is not constant along the solution (else
$u\equiv0$ and $w\equiv-n$). Therefore $l\mapsto(z(l),w(l))$ maps into one irreducible component $C$ of the plane
curve $R=0$ on which neither $z$ nor $w$ is constant.

Let $\hat C$ be the smooth projective model of $C$. On its function field put $D:=2iz\,(w+n)\,\dfrac{d}{dz}$. Along
the solution $dz/dl=iz\,u=2iz(w+n)$, so $D$ restricts to $d/dl$. The rows $Q_2$ and $C_{32}$, read as differential
polynomials in $w$ with coefficients in $\mathbb C[K,K^{-1},S]$, are elements of $\mathbb C(\hat C)$ that vanish on
an arc, hence
$$Q_2=0,\qquad C_{32}=0\qquad\text{in }\big(\mathbb C(\hat C),D\big).\tag{2.1}$$
$w$ is a non-constant function on the compact curve $\hat C$, so **$w$ has a pole at some point $P\in\hat C$.**

*Remark (three rows).* With $g_2:=Q_3$ reduced in the same way (1305 terms, degree 4 in $v$) the bounds
$6-2j$ for its coefficients and $5-2j$ for those of $g_1$ give $\deg_w\operatorname{Res}_v(g_1,g_2)=16$ with top
coefficient $\hat f_2^{\,4}\,\hat q_0^{\,2}$, $\hat q_0=-16(A^4-1)(3-5AK+2K^2)/K^3$ (`algebraic.py`). This is the
elimination the brief proposed; either resultant gives algebraicity.

*Remark (why not weights $(1,2)$).* Under $w\mapsto\lambda w$, $v\mapsto\lambda^2v$ the top parts of $C_{32}$ and
$Q_3$ reduce to **zero** modulo the top part of $Q_2$ (`reduce.py`): the homogeneous system at large $w$ is
compatible, and $g_1$, $g_2$ are one weight lower than a count of jets suggests. The obstruction of §4 is therefore
not visible in the leading homogeneous system; it sits two orders below it.

## 3. Step T1: where $w$ can have a pole ($Q_2$ only)

Let $t$ be a local coordinate at $P$, $\operatorname{ord}_Pw=-b<0$. Write $D=\delta(t)\,d/dt$. In each case below
$1/\delta$ is holomorphic at $t=0$ with a zero of order $N-1\ge0$, so $\lambda:=\int_0^tdt/\delta$ has a zero of order
$N$, $\mathbb C((t))=\mathbb C((\lambda^{1/N}))$ and $D=d/d\lambda$. All computations are in this field of Puiseux
series; $'$ is $d/d\lambda$.

**Case I: $z(P)=z_0\in\mathbb C^*$, $K(z_0)\ne0$.** With $z-z_0\sim t^a$: $N=a+b$ and $w=c\lambda^{-\theta}(1+o(1))$,
$\theta=b/(a+b)\in(0,1)$; $K,S,1/K$ are bounded. In (1.1) the first term is
$2e^2(w^2)''=2e^2c^2\,2\theta(2\theta+1)\lambda^{-2\theta-2}(1+o(1))$ and every other term is
$O(\lambda^{-3\theta-1})$, which is smaller because $\theta<1$. Contradiction.

**Case III: $K(z_0)=0$.** ($K=\tfrac e{2z}(z+r)(z+1/r)$, $r=\tfrac{A+e-1}{A+e+1}$, simple zeros; there $S=S_0$,
$S_0^2=-1$.) Again $\theta=b/(a+b)\in(0,1)$, and $K'=-2S(w+n)$ gives $K=K_1\lambda^{1-\theta}(1+o(1))$,
$K_1=-2S_0c/(1-\theta)$. Now two terms of (1.1) have order $\lambda^{-2\theta-2}$:
$$2e^2(w^2)''+8e^2\frac SKw^2w'=4e^2c^2\,\theta\big[(2\theta+1)+(1-\theta)\big]\lambda^{-2\theta-2}(1+o(1))
 =4e^2c^2\,\theta(\theta+2)\,\lambda^{-2\theta-2}(1+o(1)),$$
and the others are $O(\lambda^{-2\theta-1})$. Contradiction.

**Case II: $z(P)\in\{0,\infty\}$.** Take $z(P)=\infty$; the other case is the image under $i\mapsto-i$ (§4, end).
Put $\xi:=K+iS-A=ez$, so $\xi'=2i(w+n)\xi$, $K=A+\tfrac12(\xi+e^2/\xi)$, $S=\tfrac1{2i}(\xi-e^2/\xi)$. Here
$N=b$, $w=c\lambda^{-1}(1+o(1))$, $\xi=\xi_0\lambda^{-\rho}(1+o(1))$ with $\rho=a/b>0$, and $\xi'/\xi=2i(w+n)$ gives
$c=i\rho/2$. Since $S/K\to-i$ and $1/K\to0$, the terms of (1.1) are
$$2e^2(w^2)''=12e^2c^2\lambda^{-4},\qquad 8e^2\frac SKw^2w'=8ie^2c^3\lambda^{-4},\qquad -Sw'=\frac{\xi_0c}{2i}\lambda^{-\rho-2},$$
each times $1+o(1)$, and the rest is $O(\lambda^{-3})+O(\lambda^{-\rho-1})$.
- $\rho<2$: $12c^2+8ic^3=0$, so $c=3i/2$ and $\rho=3$. Contradiction.
- $\rho>2$: the single term $-Sw'$ dominates. Contradiction.
- $\rho=2$: $c=i$ and $-12e^2+8e^2+\xi_0/2=0$, so $\xi_0=8e^2$.

So $w=i/\lambda+\omega$, $\xi=8e^2\lambda^{-2}(1+\chi)$ with $\omega=o(\lambda^{-1})$, $\chi=o(1)$ in
$\mathbb C((\lambda^{1/b}))$ and $\chi'/(1+\chi)=2i(\omega+n)$.

**Integer exponents.** Suppose $\omega$ contains a non-integer power, and let $\delta\lambda^{r-1}$ ($r>0$,
$r\notin\mathbb Z$) be the lowest one. Then the lowest non-integer power of $\chi$ is $(2i\delta/r)\lambda^r$, and the
lowest non-integer power of (1.1) is $\lambda^{r-4}$, with the coefficient of the linearisation of the three dominant
terms (terms of higher degree in the non-integer part, and the other terms of (1.1), start later, because $r>0$):
$$4ie^2\,\frac{(r-1)(r+1)(r-2)}{r}\;\delta\qquad(\texttt{q2form.py, exact}).$$
This must vanish, so $r\in\{1,2\}$. Contradiction. Hence
$$w=\frac i\lambda+a_0+a_1\lambda+a_2\lambda^2+\cdots,\qquad
\xi=\frac{8e^2}{\lambda^2}\exp\Big(2i\int_0^\lambda(n+a_0+a_1s+\cdots)\,ds\Big).\tag{3.1}$$
(The resonances $r=1,2$ are the free coefficients $a_0,a_1$; $r=-1$ is the position of the pole.)

**Conclusion of T1.** A pole of $w$ lies over $e^{i\phi}\in\{0,\infty\}$, and there the solution is the Laurent series
(3.1) or its image under $i\mapsto-i$. In real terms: the curvature has a simple pole in the complex $l$-plane,
$K\sim4e^2/(l-l_0)^2$, and $u\sim\pm2i/(l-l_0)$.

## 4. Step T2: $C_{32}$ cannot vanish at such a pole

`pole.py` expands the three rows on (3.1) with $a_j$, $A$, $n$ and all constants symbolic. `lowest.py`
([lowest.txt](lowest.txt), sympy, exact over $\mathbb Q(i)$) finds
$[\lambda^{-4}]Q_2=[\lambda^{-3}]Q_2=0$,
$$[\lambda^{-2}]Q_2=-\tfrac23e^2\big(16a_0^2-4na_0+12n^2(b_{02}-b_{20}+ib_{11})-9n^2\big),\qquad
[\lambda^{-1}]Q_2=\tfrac{64}{9}ie^2\,a_2+(\text{terms in }a_0,a_1),$$
$[\lambda^{-8}]C_{32}=[\lambda^{-7}]C_{32}=0$, $[\lambda^{-6}]C_{32}=\tfrac{3e^2}{n}[\lambda^{-2}]Q_2$, and the identity
$$\boxed{\;[\lambda^{-5}]C_{32}=\frac{e^2}{n}\,[\lambda^{-1}]Q_2+\frac{ie^2(6a_0+7n)}{n}\,[\lambda^{-2}]Q_2+12\,i\,A\,(A^2-1)\;}\tag{4.1}$$
identically in $a_0,a_1,a_2,A,n,I_2$ and all constants. (The $c$-constants enter $C_{32}$ from $\lambda^{-2}$ on.)

By (2.1) the left side and the first two terms on the right vanish. So $12iA(A^2-1)=0$, which is false for $A>1$.
At a place over $z=0$ the same computation with $i\mapsto-i$ gives $-12iA(A^2-1)$: the coefficient ring of `pole.py`
is $\mathbb Q[i]/(i^2+1)$ and the construction is symmetric under $i\mapsto-i$, $\xi\leftrightarrow\eta=K-iS-A$.

So $w$ has no pole on $\hat C$, which contradicts §2. Hence $w$ is constant. $\blacksquare$

*The same for $Q_3$:*
$[\lambda^{-6}]Q_3=-\tfrac{6ie^2}{n}[\lambda^{-1}]Q_2+\tfrac{12e^2(4a_0+3n)}{n}[\lambda^{-2}]Q_2+72A(A^2-1)$.
Each of $C_{32}$, $Q_3$ alone is incompatible with $Q_2$ at a pole.

*The same seen by a Gröbner engine* (`polesys.py`, `polesub.py`, [polesub.txt](polesub.txt)): with eleven Laurent
coefficients $a_0,\dots,a_8$ and all constants as unknowns, the ideal of the Laurent coefficients of the rows is
the unit ideal modulo 65521 for every subsystem that contains $Q_2$ and the $c$-free coefficients of $C_{32}$ or of
$Q_3$ (msolve 0.11.0, `-l 44`). This was the first sign; (4.1) is the reason.

## 5. Checks

| | what | engine | result |
|---|---|---|---|
| V1 | stratum polynomials of `rows.py` = raw rows on series built from $\phi$ | `check_rows.py`: `p4lib` (M277, ACCEPTED tool), $p=1000003$, 6 random points | equal |
| V2 | (4.1) and its $Q_3$ analogue on the **raw** rows | `check_pole_modp.py`: its own Laurent arithmetic mod $p=1000033$, $\xi$ from its ODE, $k=\sqrt K$ as a series, $p=x+D\log k$, $Y$ from Riccati, jets by differentiation; nothing from `rows.py`/`pole.py`; 4 random points | $Q_2=O(1)$, $[l^{-5}]C_{32}=12iA(A^2-1)$, $[l^{-6}]Q_3=72A(A^2-1)$ |
| T3 | Lemma 2.1 exactly; one full resultant at a rational point | `algebraic.py` (flint exact; sympy resultant) | degrees 13 and 16, top coefficients as stated |
| T1 | (1.1); resonance polynomial | `q2form.py` (sympy exact) | PASS |
| V3 | vacuum, M126's hierarchy (equations independent of X162): the stratum's Laurent series with $I_2=0$ | `m126_pole.py`, [m126_pole.txt](m126_pole.txt), mod 1000033, 3 random points | after C3 is solved, $[l^{-5}]w_{11}=96iA(A^2-1)$; level-4 constants enter $w_{11}$ from $l^{-2}$ |
| V4 | Proposition G (§6) on raw rows and in M126's hierarchy | `check_genpole_modp.py` | (6.1) holds; $[l^{-5}]w_{11}=-96y(1+y^2)$ |
| V5 | Proposition G′ (§6) on raw rows and in M126's hierarchy | `check_alpha_modp.py`, [check_alpha_modp.txt](check_alpha_modp.txt), mod 1000033, 4 random points | both identities hold; after C3 is solved for $x_1$, $[l^{-5}]w_{11}=-72y(1+y^2)$ |
| V6 | Proposition M (§6.2) on raw rows and in M126's hierarchy, $m=0,-2,-4$ | `check_mixed_modp.py`, [check_mixed_modp.txt](check_mixed_modp.txt) (mod 1000033), [check_mixed_modp_200017.txt](check_mixed_modp_200017.txt) (mod 200017, where $c_m$ has roots) | (A) the $Q_2$, $C_{32}$ leading coefficients equal the formulas, and the lower orders vanish (all trials). (B) M126, $m=0,-2$: C3's first order moves up by one exactly at the tested root of $q_m$, and there $w_{11}$ is non-zero at $C_{32}$'s order, so the place is excluded in M126 too. $w_{11}$'s leading coefficient is not a multiple of $c_m$ (non-zero at a root of $c_m$); it is presumably a combination of both rows. $m=-4$ is outside M126's precision window (N = 18) |

What is by hand: the case distinction of §3 (orders of the terms of (1.1), three leading coefficients) and Lemma 2.2.
What a referee should re-derive: (1.1) from the rows; the three leading balances; (4.1) in an engine of their own.

## 6. Proposition G: the obstruction without the stratum (two free functions)

Step T2 does not use the stratum. For **general** particular-branch data the first-order functions are $K$ and $x$,
and Riccati gives $p=x+K'/(2K)$, $Y=\tfrac{K}{2n}\big(x'-x^2-n^2(1-K^{-2})\big)$.

**Proposition G (exact; `genpole.py`, `genpole3.py`, [genpole3.txt](genpole3.txt); `genpole_x1.py`).** Let $K,x$ be
Laurent series in $\lambda$ with
$$K=\lambda^{-2}(\kappa_0+\kappa_1\lambda+\cdots),\ \kappa_0\ne0,\qquad x=x_0+x_1\lambda+x_2\lambda^2+\cdots,$$
(a simple pole of the curvature, $x$ regular), $n\ne0$, and let $Q_2=0$ and $C_{32}=0$ hold for some constants. Then
1. $Y$ has at most a simple pole: $[\lambda^{-6}]Q_2=16\,Y_{-2}^2$, so $x_1=x_0^2+n^2$. Write $Y=y/\lambda+\cdots$.
2. $\kappa_0=-4(1+y^2)$: $[\lambda^{-4}]Q_2=\tfrac23\big(\kappa_0+4(1+y^2)\big)$, and on this balance
   $[\lambda^{-3}]Q_2=[\lambda^{-8}]C_{32}=[\lambda^{-7}]C_{32}=0$,
   $[\lambda^{-6}]C_{32}=-\tfrac{3(1+y^2)}{n}[\lambda^{-2}]Q_2$.
3. On this balance, identically in all Laurent coefficients and constants,
$$\boxed{\;[\lambda^{-5}]C_{32}=-\frac{1+y^2}{n}\,[\lambda^{-1}]Q_2+\frac{3\kappa_1+4x_0(1+y^2)}{4n}\,[\lambda^{-2}]Q_2-12\,y\,(1+y^2)\;}\tag{6.1}$$
   Hence $y(1+y^2)=0$, and $1+y^2=-\kappa_0/4\ne0$: **$y=0$**.

So at a simple pole of the curvature of any solution of Riccati, $Q_2$, $C_{32}$ on the particular branch:
$$K=-\frac{4}{(l-l_0)^2}+\cdots,\qquad Y\ \text{regular},\qquad p=-\frac1{l-l_0}+\cdots .$$
The multipliers in (6.1) are polynomial, so there is no exceptional branch (the coefficient of $x_3$ in
$[\lambda^{-2}]Q_2$ is $-4y(14x_0(1+y^2)-\kappa_1)/n$ and may vanish; (6.1) does not divide by it).
With $Q_3$ in place of $C_{32}$:
$[\lambda^{-6}]Q_3=-\tfrac{6x_0(1+y^2)}{n^2}[\lambda^{-1}]Q_2+\mu'[\lambda^{-2}]Q_2-\tfrac{72}{n}x_0\,y\,(1+y^2)$.

*The stratum is the case $y=iA$, $x_0=-in$:* (6.1) becomes (4.1), term by term
($-12y(1+y^2)=12iA(A^2-1)$, $-(1+y^2)/n=e^2/n$). On the stratum $y=iA\ne0$ is forced by T1, which is why no pole can
exist there. `genpole.py` works on the raw rows with a general ansatz and shares no code with `rows.py`/`pole.py`, so
(6.1) is also a second derivation of (4.1).

*Checks (V4, `check_genpole_modp.py`, [check_genpole_modp.txt](check_genpole_modp.txt), mod 1000033, 4 random points):*
(A) (6.1) and its $Q_3$ analogue on X162's raw rows with an independent Laurent engine ($k=\sqrt K$ as a series);
(B) in M126's vacuum hierarchy, after C3 is solved at its two lowest orders, $[\lambda^{-5}]w_{11}=-96\,y\,(1+y^2)$.

**Proposition G′ (the other simple pole; exact, `genpole_alpha.py`, [genpole_alpha.txt](genpole_alpha.txt);
checked as V5 on X162's raw rows and in M126's vacuum hierarchy).** Let $K=K_0+K_1\lambda+\cdots$ with $K_0\ne0$ and let $x$
have a simple pole. If its residue is not $-1$, $Y$ has a double pole and the place is excluded by Proposition M
(§6.2, $m=0$). So $x=-1/\lambda+x_0+x_1\lambda+\cdots$; then $p=-1/\lambda+\cdots$ and $Y=y/\lambda+\cdots$,
$y=K_0x_0/n$. The leading coefficients $[\lambda^{-4}]Q_2$, $[\lambda^{-6}]C_{32}$, $[\lambda^{-8}]Q_3$ vanish
identically, and
$$[\lambda^{-5}]C_{32}=\frac{5K_0}{4n}[\lambda^{-3}]Q_2-9\,y\,(1+y^2),\qquad
 [\lambda^{-7}]Q_3=-\frac{3K_0}{n^2}[\lambda^{-3}]Q_2+\frac{54}{n}\,y\,(1+y^2).$$
So $y\in\{0,\,i,\,-i\}$. For $y=0$: $x_0=0$ and then $[\lambda^{-3}]Q_2=16K_1/(3K_0)$, so $K_1=0$ (the pole of
M277's `helical` family, $x=\sqrt C\tan\sqrt C\,l$ with $K,Y$ constant, is of this kind).

**Reading of G and G′.** At both kinds of simple pole $p$ has residue $-1$ and the third-order rows leave the same
factor $y(1+y^2)$, where $y$ is the residue of $Y$. In terms of the complex strain $p\pm iY$ (M126's
$\tilde Q=-(p+iY)/2$ and its conjugate): **the residues of $(p+iY,\;p-iY)$ are $(-1,-1)$, $(-2,0)$ or $(0,-2)$.**
On the stratum they would be $(-1-A,\,-1+A)$ with $A>1$, which is not in the list.

*What G and G′ do not cover:* other kinds of places (both $K$ and $x$ singular; a zero of $K$; non-integer
exponents; the essential ends of the conics), and what happens on the surviving branches at higher orders. On $y=0$ the
coefficients through relative order 5 are printed by `genpole_y0.py` ([genpole_y0.txt](genpole_y0.txt)): $Q_2$ brings
one equation and two new Laurent coefficients per order, and $C_{32}$, $Q_3$ lag two orders behind in the Laurent
coefficients. `genpole_y0b.py` ([genpole_y0b.txt](genpole_y0b.txt)) shows that the orders 2, 3 and 4 of $C_{32}$
and $Q_3$ are consequences of $E_2=[\lambda^{-2}]Q_2$ and $E_3=[\lambda^{-1}]Q_2$ (exact). Relative order 5 is
§6.1.

### 6.1 The branch $y=0$ of Proposition G through relative order 5

Data: $K=\lambda^{-2}(-4+\kappa_1\lambda+\kappa_2\lambda^2+\cdots)$, $x=x_0+(x_0^2+n^2)\lambda+(x_0^3+n^2x_0)\lambda^2
+x_3\lambda^3+\cdots$ (this is $y=0$). `genpole_y0b.py` and `genpole_y0c.py` ([genpole_y0b.txt](genpole_y0b.txt),
[genpole_y0c.txt](genpole_y0c.txt); sympy, exact) give:
- $E_2=[\lambda^{-2}]Q_2$ is linear in $\mathrm{pp}$ with coefficient $\tfrac43(n^2+x_0^2)$ (numerator), and
  $[\lambda^{-6}]C_{32}=-\tfrac3nE_2$, $[\lambda^{-7}]Q_3=-\tfrac{24x_0}{n^2}E_2$.
- $E_3=[\lambda^{-1}]Q_2$ is linear in $(\kappa_3,x_4)$, coefficient of $\kappa_3$: $128n^2$. Relative orders 3 and 4
  of $C_{32}$ and $Q_3$ are combinations of $E_2,E_3$ with polynomial multipliers.
- Relative order 5: after $\mathrm{pp}$ and $\kappa_3$ are eliminated, $[\lambda^{-3}]C_{32}$ is linear in $x_4$ with
  coefficient $-49152\,n^2(n^2+x_0^2)$ (numerator), and once $x_4$ is eliminated, $[\lambda^{-4}]Q_3$ vanishes
  identically.

So for $n^2+x_0^2\ne0$ the branch is consistent through relative order 5. $\mathrm{pp}$, $\kappa_3$, $x_4$ are
determined, $x_0,\kappa_1,\kappa_2,x_3$ and $n,I_2,b_{20},b_{11},b_{02}$ are free, and the $c$-constants have not
entered yet. No obstruction has been found on this branch. Whether one appears at higher order is open.

### 6.2 Other singular places for two free functions

General data, with formal (Puiseux) expansions at a place $\lambda=l-l_0=0$:
$$K=\kappa_0\lambda^m(1+o(1)),\ \kappa_0\ne0,\ m\in\mathbb R,\qquad x=\xi\lambda^{-1}(1+o(1))\ \text{or }x\text{ regular}.$$
Every monomial of a raw row then has a leading power $\lambda^{a+bm}$ (or $\lambda^{a+bm+cs}$ with a second exponent
$s$ for $Y$). The scripts group the monomials by these exponents, find the lowest group on whole intervals of $m$
(all tie points are examined), and factor its coefficient. All computations are exact.

**Proposition M (generic mixed place; `genpole_mixed_m.py`, [genpole_mixed_m.txt](genpole_mixed_m.txt), checked
against the integer runs of `genpole_mixed.py`, [genpole_mixed.txt](genpole_mixed.txt), $m=-6,\dots,2$).** Let $m<1$
and $\xi(1+\xi)\ne0$. Then $Y=-\kappa_0\xi(1+\xi)/(2n)\,\lambda^{m-2}(1+o(1))$. For all $m<1$ the lowest groups are
unique and
$$[\lambda^{2m-6}]Q_2=\frac{\kappa_0^2\xi^2(1+\xi)^2}{6n^2}\,q_m(\xi),\qquad q_m=\xi^2+(23-11m)\xi+4(m-2)(m-5),$$
$$[\lambda^{3m-8}]C_{32}=\frac{\kappa_0^3\xi^2(1+\xi)^2}{48n^3}\,c_m(\xi)\quad(c_m\text{ quartic in }\xi,\text{ printed}),
\qquad \operatorname{Res}_\xi(q_m,c_m)=144(m-5)^2(m-2)^3(4m-9)(13m-31)^2 .$$
The resultant has no root with $m<1$. **So $Q_2=C_{32}=0$ admit no such place**, whether $K$ has a pole ($m<0$), is
regular and non-zero ($m=0$), or has a zero of order $0<m<1$. With $Q_3$ in place of $C_{32}$ one exponent,
$m\approx-1.5231$, survives.
At $m=-2$, $q_{-2}=\xi^2+45\xi+112$ (the hand balance of NOTES.md, now confirmed).

**Zeros of $K$ (`genpole_zero_m.py`, [genpole_zero_m.txt](genpole_zero_m.txt)).**
- If $m>1$ and $x$ has at most a simple pole, then $n^2K^{-2}$ dominates Riccati:
  $Y=\frac n{2\kappa_0}\lambda^{-m}(1+o(1))$. On all of $m>1$ the lowest group of $Q_2$ is
  $[\lambda^{-4m}]Q_2=n^4/(6\kappa_0^4)\ne0$, so **$Q_2$ alone excludes it**.
- If $0<m<1$ and $x=o(1/\lambda)$, then $[\lambda^{-4}]Q_2=\tfrac23m^2(m+3)\ne0$.
- If $\tfrac12<m<1$ and $\xi=-1$, then $[\lambda^{-4}]Q_2=\tfrac56m(m-2)^2\ne0$.
- At $m=1$ (`genpole_mixed.txt`, [m1_third.txt](m1_third.txt), [genpole_m1_F1.txt](genpole_m1_F1.txt),
  [genpole_m1_F2.txt](genpole_m1_F2.txt)) the leading coefficients of all three rows contain
  $(\kappa_0^2\xi^2+n^2)(\kappa_0^2(\xi+1)^2+n^2)$, and their remaining factors have no common root. That last step
  needs $Q_3$: $Q_2$ and $C_{32}$ alone leave $\xi=-44/29$. Two families survive:
  - F1, $n=\pm i\kappa_0\xi$: the three lowest orders of $Q_2$, $C_{32}$, $Q_3$ vanish identically.
  - F2, $n=\pm i\kappa_0(\xi+1)$: the next order requires $(2\xi+1)\,(\pm i\kappa_1(\xi+1)^2+n x_0)=0$.

  On both, one of the complex strains $p\pm iY$ is regular. These are candidates for genuine places.

**$x$ regular at a pole of $K$ (`genpole_xreg_m.py`, [genpole_xreg_m.txt](genpole_xreg_m.txt); `genpole_BC.py`).**
Put $Y=y\lambda^s(1+o(1))$, $s\ge m$.
- $-1<m<0$: $[\lambda^{-4}]Q_2=\tfrac23m^2(m+3)\ne0$. Excluded.
- $m<-2$, $s\ne m/2$: the lowest group of $Q_2$ is a single non-zero term. Excluded.
- $-2<m\le-1$, $s=-1$: $Q_2$ gives $y=\pm im/2$, and the leading coefficients of $C_{32}$ and $Q_3$ are multiples of
  $Q_2$'s. At $m=-1$ ([genpole_B1.txt](genpole_B1.txt), [genpole_B1m.txt](genpole_B1m.txt)), after $Q_2$ is solved
  order by order for $x_2,x_4,x_5$ (coefficients $\pm4i\kappa_0^2$, $\pm64i\kappa_0^4n$, $\pm320i\kappa_0^5n$),
  $$[\lambda^{-4}]C_{32}=\pm\tfrac32\,i\,\kappa_0\ne0 .$$
  **So a simple pole of $K$ with $x$ regular is excluded by $Q_2$ and $C_{32}$**, an obstruction of the same kind as
  (4.1) and (6.1).
- $m<-2$, $s=m/2$: $Q_2$ gives $\kappa_0=-4y^2$, with the same dependence of $C_{32}$ and $Q_3$. The next orders
  are in §6.3: at $m=-3,-4,-5,-6$, $C_{32}$ leaves $-\tfrac34m(3m-2)\,y^3\ne0$.

### 6.3 $x$ regular at a pole of $K$ of order $\ge3$: one formula (CLAIM, exact at random points)

`genpole_BC.py C4|C6|C3h|C5h 1 PREC fast 3` ([genpole_C4.txt](genpole_C4.txt), [genpole_C6.txt](genpole_C6.txt),
[genpole_C3h.txt](genpole_C3h.txt), [genpole_C5h.txt](genpole_C5h.txt)). For odd $m$, $s=m/2$ is a half-integer,
and the series are in $\mu=\lambda^{1/2}$ with $d/d\lambda\,\mu^b=\tfrac b2\mu^{b-2}$.

Setup:
- $\kappa_0=-4y^2$; $x$ is regular, with $x'-x^2-n^2=O(\lambda^{-m/2})$ and the first coefficient of that bracket
  equal to $-n/(2y)$, so that $Y=y\lambda^{m/2}+\cdots$.
- The constants and $x_0$ get random rational values, and the Laurent coefficients stay unknown.
- Each coefficient of $Q_2$ is solved in turn for the unknown of highest index that occurs linearly with a constant
  coefficient. When none does, the lowest unknown in the coefficient is made free data (random). All known
  coefficients of $Q_2$ then vanish.

Result, at three random points for each $m$:
$$[\lambda^{3m/2-2}]\,C_{32}=-\frac{3m(3m-2)}4\,y^3=\frac{3m(3m-2)}{16}\,y\,\kappa_0
\qquad(m=-3,-4,-5,-6),$$
and all lower coefficients of $C_{32}$ vanish. The values are exact rationals, they match the formula at all 12
points, and they do not depend on any other datum. In the second form the formula also covers $m=-2$, where
$\kappa_0=-4(1+y^2)$ and it gives $-12y(1+y^2)$, i.e. (6.1). Since $y\ne0$ when $m<-2$, **such places are
excluded for $m=-3,\dots,-6$.** That it holds for every real $m<-2$ is a conjecture supported by four values of $m$.
$Q_3$ gives the analogue $-\tfrac{c_m}{n}y^3x_0$ (for example $c_{-4}=336$), which vanishes at $x_0=0$; $C_{32}$ is
the decisive row. Evidence level: CLAIM (exact values at random points; not a symbolic identity).

**Summary of the places** ($K\sim\kappa_0\lambda^m$, $x$ with at most a simple pole; formal expansions; exact):

| $m$ | $x$ | status |
|---|---|---|
| $m>1$ | any | impossible ($Q_2$) |
| $m=1$ | $\xi$ off F1, F2 | impossible ($Q_2,C_{32},Q_3$) |
| $m=1$ | F1, F2 | admissible at the orders computed; one of $p\pm iY$ regular |
| $0<m<1$ | $\xi\notin\{0,-1\}$, or $x=o(1/\lambda)$, or $\xi=-1$ with $m>\tfrac12$ | impossible |
| $0<m\le\tfrac12$ | $\xi=-1$ | open |
| $m\le0$ | $\xi\notin\{0,-1\}$ | impossible ($Q_2,C_{32}$; Proposition M) |
| $m=0$ | $\xi=-1$ | G′: $y\in\{0,\pm i\}$; `helical` has $y=0$ |
| $-1<m<0$ | regular | impossible ($Q_2$) |
| $m=-1$ | regular | impossible ($Q_2,C_{32}$) |
| $-2<m<-1$ | regular | $y=\pm im/2$; open (Puiseux) |
| $m=-2$ | regular | G: $y=0$, consistent through relative order 5 (§6.1) |
| $m=-3,-4,-5,-6$ | regular | impossible ($Q_2,C_{32}$; §6.3, CLAIM) |
| other $m<-2$ | regular | $\kappa_0=-4y^2$, $Y\sim y\lambda^{m/2}$; expected impossible (§6.3 formula); open |
| $m=-2$ | $\xi=-1$, $Y\sim y\lambda^{-2}$ ($x_0=0$ is forced, see below) | impossible ($Q_2,C_{32}$: $-\tfrac{31}2y^3$; CLAIM) |
| $m=-2$ | $\xi=-1$, $Y\sim y_1\lambda^{-1}$ or regular | open; contains X151's `arc` ($Y$ regular) |
| other $m<0$ | $\xi=-1$ | open |

Not covered: $x$ with a pole of order $>1$, essential singularities (the conics' ends), and places at infinity.

**The control: places of the type of X151's `arc`** ($m=-2$, $\xi=-1$; `genpole_BC.py D2`, `D2y0`,
[genpole_D2.txt](genpole_D2.txt), [genpole_D2y0.txt](genpole_D2y0.txt),
[genpole_D2y0_sym.txt](genpole_D2y0_sym.txt)).
- With $x=-1/\lambda+x_0+\cdots$, Riccati gives $Y\sim(\kappa_0x_0/n)\lambda^{m-1}$. The lowest group of $Q_2$ is
  then $\tfrac23m(4m-5)y^2$ (by hand, the weights of §6.2), so $x_0=0$.
- Then $Y=y\lambda^{-2}+\cdots$ with $y=\kappa_0(3x_1-n^2)/(2n)$. After $Q_2$ is solved at random points,
  $[\lambda^{-8}]C_{32}=-\tfrac{31}2y^3$ in all three trials, independent of $\kappa_0$, $n$ and the rest. So $y=0$.
- With $y=0$: $Y=y_1\lambda^{-1}+\cdots$, $y_1=2\kappa_0x_2/n$. Here $[\lambda^{-4}]Q_2$ fixes $\mathrm{pp}$ (it is
  linear in pp), $[\lambda^{-8}]C_{32}=\tfrac{19\kappa_0}{8n}[\lambda^{-4}]Q_2$, and after $Q_2$ is solved
  $[\lambda^{-5}]C_{32}$ is a non-zero number that does not fit a function of $y_1$ alone. It is presumably a
  condition on the data, not an exclusion. This branch contains the arc ($Y$ regular) and is open.
- So the machinery does not exclude the arc's type of place. It removes the part with a double pole of $Y$, which
  the arc does not have.

## 7. Why it works, and what it says beyond the stratum

- On the stratum the strain $(p,Y)$ has size $|w|e$ and the ellipse turns at the rate $u=2(w+n)$, so "the strain
  blows up" and "the ellipse spins infinitely fast" are the same event. $Q_2$ allows this only in one way, a simple
  pole of the curvature $k\sim2e/(l-l_0)$ with $w\sim\pm i/(l-l_0)$, and there the third-order rows have a
  universal non-zero coefficient $12iA(A^2-1)$: it contains no free constant, so nothing can absorb it.
- A conic has $w$ constant; its only places over $z\in\{0,\infty\}$ are essential points of $l\mapsto z$, and it never
  meets the pole. The theorem says the conics are separated from everything else on the stratum by this pole.
- The method is not an invariant-curve elimination with thirteen parameters; the resultant is used only through
  its top coefficient. The decisive step is a local expansion at a singular place, where the jets are confined to a
  two-parameter family and the constants drop out.
- For two unknown functions the local step survives unchanged: Propositions G, G′ and M, and §§6.2–6.3. Most kinds
  of singular place are excluded by $Q_2$ and $C_{32}$ through a coefficient that contains no free constant. The
  global step (a non-trivial solution has such a place) is what is missing there. It needs algebraicity, which on
  the stratum came from the three-dimensional phase space.
