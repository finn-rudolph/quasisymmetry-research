# M276 result: the early pairs on a definite closed-line plateau

**Neither item is proved.** I found no new argument that the first pair vanishes (item 1) or that the second
vanishes after it (item 2). The interface to [29](../../lean-pressure/statements/PressureP6Rigidity.md) and
[30](../../lean-pressure/statements/DefiniteCircle.md) is unchanged: 30 still needs 24–25 and 27–28 for the two
early pairs.

What this file contains instead:

1. a negative with its scope: the natural global identities I tried, each with the reason it gives nothing and the
   control that satisfies it (§3);
2. exact facts about how the pairs and the new constants sit in the rows (§2.1–2.2), machine-checked. The cubic
   pairs can be eliminated from the three P5 rows in closed form, and the six constants that are new at P5 enter
   $C_{43}$ and $C_{42}$ only through the entries of the first disk metric;
3. one new exact computation, the complex null conic (§2.3). It was meant as a possible complex control for the
   P5 first-pair exclusion. It is not one: the first pair dies there by exactly X165's three residues. Two linear
   combinations of the top coefficients of two P5 rows each equal the pair amplitude times a unit;
4. a second new exact computation (§2.4): the brief's linear control at $n=2$ (returnmode) exists for every $n$
   and in other polarizations of the wave. None of the 41 polarizations tested has a second-order lift at any
   integer $n$; for 40 of them at any real $n\ne0$ (complete rank test, resultants in $n$, all $n$ at once). The
   same holds in six cases on elongated circles. But the obstruction is the same without a first pair: it is an
   obstruction to the wave, so it does not isolate the pair. At $n=2$ my series reproduce X312's formula for
   $p'$ and its three numerators of degree eleven;
5. what I would try next (§7).

Evidence words: **exact** = exact computer algebra with script and output in this directory, internally checked
only; **numerical** = high-precision floating point on top of an exact computation, said where it occurs;
**hand** = derived by hand here, not machine-checked; **heuristic** = a reading, no proof. Nothing below was
reviewed by anyone else.

## 1. Setting

Hypotheses of 30, disk of 17, gauges of 18, rows of 19, as in the [brief](BRIEF.md). Engine variables of
[X162/cartesian.py](../X162/cartesian.py): $K=k^2$, $x=-n\sigma$, $p=D\log k+x$, $Y=\tau-I_2+n/K$,
$G=p^2+Y^2$; first pair $(a,b)$, second pair $(c,d)$, cubic pairs $(a_3,b_3)$ (speed $n$) and $(c_3,d_3)$
(speed $3n$); $D(a,b)=n(-b,a)$. The six rows through P5 are rebuilt in 2 s by [rows4.py](rows4.py); their term
counts 48, 402, 1319, 3576, 7693, 17527 agree with [X162/plateau.txt](../X162/plateau.txt).

## 2. Facts established

### 2.1 The pairs are residuals of the particular rows (exact)

Scripts [pairparts.py](pairparts.py), [rawcurl.py](rawcurl.py), [q2form.py](q2form.py) with output
[q2form.txt](q2form.txt). The first two items re-derive the increments quoted in the brief from `b29712d1`.

- $Q_2=Q_2^0+\tfrac23(nb+pa)$, with $Q_2^0$ free of every pair.
- $C_{32}=C_{32}^0-\tfrac12 d$, with $C_{32}^0$ free of $(c,d)$ and of degree one in $(a,b)$.
- Degrees of the rows in the pair variables:

  | row | $a$ | $b$ | $c$ | $d$ | $a_3$ | $b_3$ | $c_3$ | $d_3$ |
  |---|---|---|---|---|---|---|---|---|
  | $Q_2$ | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
  | $C_{32}$ | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
  | $Q_3$ | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
  | $C_{43}$ | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 0 |
  | $C_{42}$ | 2 | 2 | 1 | 1 | 0 | 1 | 0 | 1 |
  | $Q_4$ | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |

  So $C_{43}$ sees the cubic pairs only through $a_3,c_3$, and $C_{42}$ only through $b_3,d_3$.
- The cubic pairs enter the P5 rows through single terms with constant or $p$-linear coefficients
  ([q2form.txt](q2form.txt)):
  $$
   C_{43}=C_{43}^0-\tfrac15a_3+\tfrac35c_3,\qquad C_{42}=C_{42}^0+\tfrac15b_3-\tfrac95d_3,\qquad
   Q_4=Q_4^0+\tfrac25(pa_3+2nb_3)+\tfrac{18}5(pc_3+2nd_3).
  $$
  Likewise $Q_3=Q_3^0+2pc+3nd$.
- The constants that are new at P5 ($e_{40},e_{31},e_{22},e_{13},e_{04},\mathrm{pp2}$) and $I_4$ enter $C_{43}$
  and $C_{42}$ only through the four functions $K$, $Kx$, $Kx^2/n+n/K$ and $1$ ([p5profiles.py](p5profiles.py),
  [p5profiles.txt](p5profiles.txt)):
  $$
  \begin{aligned}
   C_{43}\ni{}&nK\bigl(\tfrac35e_{31}-\tfrac25e_{13}\bigr)
     +Kx\bigl(\tfrac{16}{15}e_{22}-\tfrac85e_{04}+\tfrac2{15}\mathrm{pp2}+\tfrac4{15}nI_4\bigr)
     +e_{13}\Bigl(\tfrac{Kx^2}{n}+\tfrac nK\Bigr),\\
   C_{42}\ni{}&nK\bigl(\tfrac{24}5e_{40}-\tfrac65e_{22}+\tfrac35\mathrm{pp2}+\tfrac65nI_4\bigr)
     +Kx\bigl(\tfrac{18}5e_{31}-\tfrac{12}5e_{13}\bigr)\\
     &+\bigl(\tfrac85e_{22}-\tfrac{12}5e_{04}+\tfrac15\mathrm{pp2}+\tfrac25nI_4\bigr)
       \Bigl(\tfrac{Kx^2}{n}+\tfrac nK\Bigr)-\tfrac{2}{5n}\mathrm{pp2}+2I_4 .
  \end{aligned}
  $$
  $Q_4$ needs in addition $nY$, $np/K$ and $xY$. The three functions $K$, $Kx=-nK\sigma$ and
  $Kx^2/n+n/K=n(K\sigma^2+K^{-1})$ are, up to powers of $n$, the entries of the first disk metric $M$
  ($\det M=1$, $\operatorname{tr}M=K+K\sigma^2+K^{-1}$, as in [lorentz_frame.txt](../X313/brief/lorentz_frame.txt)).
  So the new constants enter $C_{43}$ and $C_{42}$ as $\operatorname{tr}(\mathcal A M)+\text{const}$ with a
  constant symmetric matrix $\mathcal A$ that is linear in them. On the conics $\operatorname{tr}M=2A$ and the
  third function is $n(2A-K)$.
- Origin of the rows (rawcurl.py, all checks PASS). At step $m$ the rows $C_{mi}$, $i\ge2$, are the raw curl
  coefficients and do not contain the free binormal term. The $Q$ rows are the compatibility conditions
  $Q_m=(m-1)\,n\,c_0+(D-2p)\,c_1$ for $m=2,3,4$, where $c_0,c_1$ are the two lowest raw coefficients. At $m=2$:
  $c_1=\tfrac43 G'-\tfrac13 a+\dots$, $c_0=\tfrac13 b+\dots$.

Consequences (hand, two lines each).

- $Q_2=0$ and $DQ_2=0$ are the linear system $pa+nb=-\tfrac32Q_2^0$, $(p'+n^2)a-npb=-\tfrac32DQ_2^0$ with
  determinant $-n(p^2+p'+n^2)$. With $(a,b)=\rho(\cos\varphi,\sin\varphi)$, $\varphi'=n$ and $\tan\vartheta=p/n$,
  $$
   Q_2^0=-\tfrac23\,\rho\,\sqrt{p^2+n^2}\,\sin(\varphi+\vartheta),\qquad
   (\varphi+\vartheta)'=\frac{n\,(p^2+p'+n^2)}{p^2+n^2}.
  $$
  **Item 1 is the statement $Q_2^0\equiv0$ on the axis.** If $\rho\ne0$, $Q_2^0$ changes sign at least $2|p_*|$
  times per axis period.
- $d=2C_{32}^0$, $c=DC_{32}^0/n$, and the only condition left by the rotation is $(D^2+4n^2)C_{32}^0=0$.
  **With no first pair, item 2 is the statement $C_{32}^0\equiv0$.**
- **The cubic pairs can be eliminated from P5 exactly** (q2form.py, last check, PASS). Put
  $U=-\tfrac15a_3+\tfrac35c_3$. Then $DU=n(\tfrac15b_3-\tfrac95d_3)$, $(D^2+n^2)(D^2+9n^2)U=0$, and the cubic
  part of $Q_4$ is $-p(3U+D^2U/n^2)+5DU+D^3U/n^2$. Hence the three P5 rows hold for some rotating cubic pairs if
  and only if
  $$
   DC_{43}^0=nC_{42}^0,\qquad (D^2+n^2)(D^2+9n^2)C_{43}^0=0,\qquad
   Q_4^0=-p\Bigl(3+\frac{D^2}{n^2}\Bigr)C_{43}^0+\Bigl(5D+\frac{D^3}{n^2}\Bigr)C_{43}^0 .
  $$
  In particular $DC_{43}-nC_{42}$ and $Q_4+p(3+D^2/n^2)C_{43}-(5D+D^3/n^2)C_{43}$ are free of the cubic pairs
  identically.

Together: P5 says that three explicit differential polynomials of the P4 data ($C_{43}$, $C_{42}$, $Q_4$ without
the cubic pairs and without the new constants) lie in a fixed finite-dimensional space of functions, spanned by
$K$, $Kx$, $Kx^2/n+n/K$, $1$, the two extra functions of $Q_4$ and the sinusoids of speed $n$ and $3n$, with
linked coefficients: ten free constants against three functions.

### 2.2 $Q_2$ is a linear second-order equation for the strain norm, driven by the first pair (exact)

[q2form.py](q2form.py) checks this regrouping of the 48 terms of $Q_2$ ("Q2 = G-form: PASS"):
$$
\begin{aligned}
Q_2={}&\tfrac43G''-\bigl(\tfrac83p+\tfrac23x\bigr)G'
 +G\Bigl[\tfrac{8n^2}{3K^2}+\tfrac{2n^2}{3}-\tfrac43xp-\tfrac{4nY}{K}-\tfrac{8nI_2}{3K}\Bigr]
 -\tfrac{4n}{3K}\,(pY'-Yp')\\
 &+\tfrac43I_2^2\Bigl(\tfrac{nY}{K}+xp\Bigr)-\tfrac23n^2I_2^2+\tfrac23K\,(p'-3xp)
 +\mathrm{Prof}+\tfrac23\,(nb+pa).
\end{aligned}
$$
Here $\mathrm{Prof}$ is affine in $(p,Y)$, has no derivative and contains $b_{20},b_{11},b_{02},\mathrm{pp},I_2$;
it is written out in the script. Note $pY'-Yp'=G\,\theta'$ for $p+iY=\sqrt G e^{i\theta}$.

- On X165's P4 first-pair family $G$ is constant ($9n^2(A^2-1)/4$, [X165 examples](../X165/examples.md)).
- On the complex branch $G=0$, $Y=jp$, $j^2=-1$, the second-order part drops out and $Q_2$ contains $p'$ with the
  unit coefficient $\tfrac23K$ ([nullbranch.py](nullbranch.py), [nullbranch.txt](nullbranch.txt): degrees of
  $Q_2$ in $P_0,P_1,P_2$ are $1,1,0$). So on that branch $Q_2$ gives $p'$ as a polynomial in
  $(k,k^{-1},x,p,a,b)$, and $(k,x,p,a,b)$ carries a closed polynomial vector field. The other rows are
  polynomial constraints on its trajectories. I did not carry this elimination out (§7).

### 2.3 The complex null conic (exact)

Scripts [nullconic.py](nullconic.py), [nullelim.py](nullelim.py), [nullcheck.py](nullcheck.py); outputs
[nullconic_raw.txt](nullconic_raw.txt), [nullelim_P4.txt](nullelim_P4.txt), [nullelim_P5.txt](nullelim_P5.txt),
[nullelim_subsets.txt](nullelim_subsets.txt).

**Why.** The brief records that the present P5 argument spends definiteness at "$G=0\Rightarrow p=Y=0$". Over
$\mathbb C$ (and for $G_L=Y_L^2-p^2$ in $\mathbb R^{2,1}$) $G=0$ does not force $p=Y=0$. The simplest such data
are the member $A=1$ of the complexification of X165's first-pair conic. A first pair surviving P5 there would
have been a control: a proof of item 1 would then have to use reality or periodicity.

**Ansatz** (constants $n\ne0$, $\mathrm{al}$, $\mathrm{al}_3$, $\mathrm{ga}$, $\mathrm{ga}_3$ and the fifteen
profiles, all complex):
$$
 K=1+\xi,\quad D\xi=jn\xi,\quad x=jn(1-K^{-1}),\quad p=\tfrac32x,\quad Y=jp,
$$
$$
 (a,b)=\mathrm{al}\,\xi\,(1,-j),\quad (c,d)=\mathrm{ga}\,\xi^2(1,-j),\quad
 (a_3,b_3)=\mathrm{al}_3\,\xi\,(1,-j),\quad (c_3,d_3)=\mathrm{ga}_3\,\xi^3(1,-j).
$$
The script asserts $Dk=k(p-x)$, Riccati, $G=0$ and $D\xi=jn\xi$. Each row becomes a Laurent polynomial in $k^2$;
its coefficients are 43 polynomial equations in 20 constants. Write $v=\mathrm{al}/(jn)$, $N=n^2$.

**Result.**

- **P4** (15 equations). After solving $b_{20},b_{11},b_{02},I_2,c_{30},c_{21}$ and $\mathrm{ga}=0$, two equations
  remain:
  $$
   \tfrac{1087}{16}N^2+\tfrac{61}{4}N\,\mathrm{pp}+\tfrac74\mathrm{pp}^2=14N,\qquad
   v\Bigl(\tfrac{37}{16}N^2+\tfrac14\mathrm{pp}^2+\tfrac14N\,\mathrm{pp}+\tfrac58N\Bigr)+\tfrac78N+\mathrm{pp}=0 .
  $$
  So a curve of complex P4 solutions with a nonzero first pair exists. It contains the constants of X165's
  family at $A=1$: $N=56/243$, $\mathrm{pp}=-28/243$, $v=-81/247$ (nullcheck.py (a)). On the real family the
  pair vanishes at $A=1$; here the amplitude of $\xi$ is free because the other exponential is absent.
- **P5** (43 equations). $\mathrm{ga}_3=0$ and the profiles $e_{31},e_{40},e_{22},e_{13},c_{12},\mathrm{pp2}$ and
  $\mathrm{al}_3$ are solved with unit pivots. Besides the two P4 equations exactly three remain, the
  coefficients of $k^4$ in the three P5 rows. Modulo the first P4 equation they are
  $$
   C_{43}[4]=-\frac{jn^3}{30}(36-37v),\qquad C_{42}[4]=-\frac{n^3}{10}(36-7v),\qquad Q_4[4]=\frac{n^4}{5}(36+38v).
  $$
  These are the three residues of [X165 examples](../X165/examples.md) ($(36-37v)/30$, $-(36-7v)/10$,
  $(36+38v)/5$), found there on the real family for $A>1$. **No first pair survives P5 on the null conic.**
- **Two rows suffice, and they isolate the amplitude.** Identically in $n,\mathrm{pp}$, with no use of the two
  remaining P4 equations (nullcheck.py (d)),
  $$
   3j\,C_{43}[4]+C_{42}[4]=3jn^2\,\mathrm{al},\qquad Q_4[4]+2n\,C_{42}[4]=-9jn^3\,\mathrm{al}.
  $$
- **One row does not suffice over $\mathbb C$.** The three remaining equations do not depend on which other P5
  rows are imposed (nullelim_subsets.txt). For each of $v=36/37,\ 36/7,\ -18/19$ the two P4 equations have a common
  solution with $n\ne0$ (nullcheck.py, resultants). So P4 together with any single one of $C_{43},C_{42},Q_4$
  admits a first pair on the null conic. On X165's real family only $C_{43}$ can be met ($v=36/37$,
  $A^2=5308912/2419885$, already in X165); $v=36/7$ needs $A^2<0$ and $v=-18/19$ needs $A^2=2477944/3184345<1$,
  from X165's formula for $v(A)$.
- The raw coefficients of $k^4$ and $k^6$ in the three P5 rows contain no P5 unknown except $\mathrm{ga}_3$
  (nullconic_raw.txt, lines `EQ C43 4`, `EQ C42 4`, `EQ Q4 4` and the three `... 6` lines). The three residues are
  conditions on P4 data alone.

**Scope.** One family of axis data: one exponential, $x=jn(1-K^{-1})$, $p=\tfrac32x$, $Y=jp$. It is not the whole
branch $G=0$ and not a statement about all complex P5 germs. The null conic is exponential in $l$, not periodic,
so it would not have been a control for periodic integral arguments in any case.

The one-sided form of the pairs is not a restriction once the axis data are fixed (hand). The rows without pairs
are Laurent polynomials in $k$, and the pairs enter as in §2.1. A general rotating first pair is
$\mathrm{al}\,\xi(1,-j)+\mathrm{al}'\xi^{-1}(1,j)$; its second part contributes
$jn\,\mathrm{al}'(5K-3)/(2K\xi)$ to $pa+nb$, which has a pole at $K=1$, so $Q_2$ forces $\mathrm{al}'=0$. Then
$d=2C_{32}^0$ and $U=-C_{43}^0$ are Laurent polynomials, and no combination of $\xi^{-2}$, or of
$\xi^{-1},\xi^{-3}$, is one. So: **these axis data carry no P5 solution with a nonzero first pair, for any pairs
and constants.**

**Relation to the argument to be replaced.** The null conic is the model of the isotropic alternative at a clock
pole in the present proof ($Y/p_d\to j$, $X_*=s_0-jn/K$ in
[X164 REVIEW](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests), item 2). So this computation stays
inside the place analysis; it is not a step toward replacing it. What it adds is that on this model the three
numbers are exact, need no limit, and do not depend on reality.

### 2.4 First-harmonic waves on a circle: linear modes for every $n$, no second-order lift (exact)

Scripts [circlewave.py](circlewave.py), [circlelift.py](circlelift.py), [nulllinear.py](nulllinear.py); outputs
[circlewave_return.txt](circlewave_return.txt), [circlewave_null.txt](circlewave_null.txt),
[circlelift_return.txt](circlelift_return.txt), [circlelift_null.txt](circlelift_null.txt),
[circlelift_directions.txt](circlelift_directions.txt), [circlelift_oblique.txt](circlelift_oblique.txt),
[nulllinear_1.txt](nulllinear_1.txt). For all $n$ at once: [circleall.py](circleall.py),
[circleall2.py](circleall2.py), [circlerank.py](circlerank.py), [circlem1.py](circlem1.py), with the helpers
[rootinfo.py](rootinfo.py) (numerical root location), [circlefind.py](circlefind.py) and
[i2check.py](i2check.py); their outputs are named below.

**Setup**, as in [X312 returnmode](../X312/returnmode.md) but with $n$ free. Background: $K=1$,
$x=p=Y=0$, real constants; it is a circle when $I_2=n$. One-sided series in $\xi$, $D\xi=jn\xi$:
$$
 K=1+\xi+U\xi^2,\quad x=x_1\xi+S\xi^2,\quad (a,b)=jnv\,\xi(1,-j),\quad (a_3,b_3)=\mathrm{al}_3\xi(1,-j),\quad
 (c,d)=\mathrm{ga}\,\xi^2(1,-j),
$$
with $p$ from $p=D\log k+x$ and $Y$ from Riccati. The real part of the first-order terms is a real first variation
with the real rotating pair $nv(-\sin nl,\cos nl)$. Two waves:

- **return**: $x_1=0$ (no variation of $\sigma$ and $\tau$; X312's wave, there with $n=2$);
- **null**: $x_1=jn$ (the first-order part of the null conic; $\delta Y=j\,\delta p$, $\delta\tau=-\tfrac n2\xi$).

**Orders $\xi^0,\xi^1$** (18 real equations, real unknowns). All constants are solved with unit pivots and one
real equation remains. With $I_2=n$:

- return: $\displaystyle \mathrm{pp}=-\frac{n^2\,(156n^2v-84n^2+16v^2-46v+45)}{2\,(66n^2+4v-9)}$;
- null: $\displaystyle v=\frac{292n^6-328n^4\mathrm{pp}-101n^4+24n^2\mathrm{pp}-12\,\mathrm{pp}^2}{6n^2\,(40n^4+n^2-6\,\mathrm{pp})}$.

So **the linearized P5 equations on a circle admit a first pair for every $n$**, in both polarizations, with
nonzero pressure slope. Where the denominator vanishes there is no solution: the numerator there is
$-\tfrac92n^2(396n^4-36n^2+5)$, respectively $-\tfrac43n^4(2040n^4-278n^2+73)$, and neither has a real zero.

**Order $\xi^2$** (the second harmonic at second order in the amplitude). The six rows are linear in the complex
unknowns $U,S,\mathrm{ga}$; no constant is left free. $C_{32}$ contains $\mathrm{ga}$ with the coefficient $j/2$
and gives it. Five rows $q_2,q_3,r_{43},r_{42},r_4$ in $(U,S\mid1)$ remain. A lift needs their $5\times3$ matrix
to have rank at most two, so all ten $3\times3$ minors must vanish.

*Three minors* (circlelift.py, circleall.py). For each P5 row $r$ take $\det(q_2,q_3,r)$. After the linear
relation is used, the three determinants are, up to units, real polynomials of degree 11 in $v$ (return) or in
$\mathrm{pp}$ (null), of degree 28 or 48 in $n$.

- Their gcd in $\mathbb Q[n,\cdot]$ is a constant times $n^{10}$, also pairwise. So for generic $n$ any two P5 rows
  already obstruct the lift.
- For each $n=1,\dots,12$ the gcd of the three univariate polynomials is a constant.
- **Every integer $n$** ([circleall_return.txt](circleall_return.txt), [circleall_null.txt](circleall_null.txt)).
  The pairwise resultants in $v$ (or $\mathrm{pp}$) are polynomials in $n$ of degree 454 (return) and 686 (null).
  Their gcd is $n^{220}(396n^4-36n^2+5)^{25}F_{26}(n)$, respectively
  $n^{462}(2040n^4-278n^2+73)^{25}F_{22}(n)$, with $F_{26},F_{22}$ irreducible over $\mathbb Q$ of degree 26 and
  22. None of these factors has a rational root other than 0. **So neither wave has a second-order lift at any
  integer $n\ge1$, for any value of the remaining parameter.** The same holds for each single pairwise resultant:
  at every integer $n$ any two of the three P5 rows already obstruct the lift.
- Each determinant alone has odd degree 11, hence a real zero for every real $n$: with only one P5 row imposed at
  second order, a real lift is not excluded by this test (I did not check the solvability of $U,S$ there).
- $F_{26}$ and $F_{22}$ have four real zeros each. At those irrational $n$ the three minors do have a common real
  zero. These are not lifts: see "all ten minors" below.

*All ten minors* (script [circlerank.py](circlerank.py); outputs [circlerank_return.txt](circlerank_return.txt),
[circlerank_null.txt](circlerank_null.txt), [circlerank_x1=0,-2.txt](circlerank_x1=0,-2.txt),
[circlerank_sweep.txt](circlerank_sweep.txt)). The three minors with $q_2,q_3$ are sufficient only where $q_2$
and $q_3$ are independent. The same resultant test with the real and imaginary parts of all ten minors is the
complete necessary condition. One more minor, $\det(q_2,r_{43},r_{42})$, already removes the factors $F_{26}$,
$F_{22}$ from the gcd. So at their zeros the ten minors do not all vanish, and there is no lift there.
(Numerical, two zeros looked at for $s=\tfrac{11}{10}$ and $s=\tfrac65$, [circlefind_1.txt](circlefind_1.txt):
the $2\times2$ determinant of the $(U,S)$ part of $q_2,q_3$ vanishes there as well, to relative size
$10^{-61}$. The natural reading is that $q_2$ and $q_3$ are proportional at these points, which would be why
the three minors vanish; I did not verify the proportionality itself.)

- return: the gcd is $n^{220}(396n^4-36n^2+5)^{25}$. It has no real zero other than 0. **The return wave has no
  second-order lift at any real $n\ne0$**, with or without a first pair. The quartic is where the first-order
  relation becomes void at one value of $v$ (both of its coefficients vanish there).
- null: the gcd is a constant times $n^{528}$. **The null wave has no second-order lift at any $n\ne0$**, real or
  complex.
- $s=-2$: the gcd is $n^{288}(6n^4+608n^2-65)^{36}$. The quartic has the real zeros $n\approx\pm0.327$, where the
  first-order relation is void at one value of $v$; there the test says nothing. No lift at any other real
  $n\ne0$, in particular at no integer.
- the 37 polarizations of the sweep listed under "other directions": in every case the gcd is a constant times
  $n^{576}$ after that one further minor. **No second-order lift at any $n\ne0$**, real or complex.
- $s=-1$, both of its branches (see "other directions"): the gcd is a constant times a power of $n$. No
  second-order lift at any $n\ne0$.

**What is obstructed is the wave, not only the pair.** The first-order relation and the minors are polynomials
in $v$: no $1/v$ occurs in the first-order relation of any mode ([i2check.txt](i2check.txt) lists the variables
of the relations that remain), and circlerank.py and circlem1.py assert that none occurs in the minors. So $v=0$
is included: the
first-harmonic wave has no second-order lift with or without a first pair. The test therefore does not single
out the pair. It says that the circle with $K=1$ has no deformation to second order in these first-harmonic
directions at all, among P5 plateau germs. That points at the stronger conclusion of 30 (the axis is a circle),
not at item 1, and it is only local: second order, near one circle, in the directions tested.

**Other directions** $x_1=n(r+js)$ with rational $r,s$.

- $r=0$, $s\in\{\tfrac12,2,-\tfrac12,-2,3,\tfrac13\}$ (circlelift_directions.txt): again one real relation between
  $n,\mathrm{pp},v$ at first order, so linear first-pair modes exist for every $n$ wherever that relation has
  real points. For $s=-2$ it is linear in $\mathrm{pp}$, as for the return wave. For the other five values it is
  quadratic in $\mathrm{pp}$ and in $v$; I did not check for which $n$ it has real points. Again no second-order
  lift for $n=1,\dots,12$; in the quadratic cases the test is by resultants in $\mathrm{pp}$, whose gcd is a
  constant for each $n$. So the return wave ($s=0$) and the null wave ($s=1$) are two members of a one-parameter
  family of polarizations.
- $r=0$, every integer $n$ at once, for $s=-2$ ([circleall_x1=0,-2.txt](circleall_x1=0,-2.txt)) and for 37 further
  values ([circleall2_sweep.txt](circleall2_sweep.txt), script [circleall2.py](circleall2.py)):
  $s=\pm\tfrac1{10},\tfrac15,\pm\tfrac14,\pm\tfrac13,\pm\tfrac12,\pm\tfrac23,\pm\tfrac34,\pm\tfrac45,\pm\tfrac9{10},
  \pm\tfrac{11}{10},\pm\tfrac65,\pm\tfrac32,2,\pm\tfrac52,\pm3,\pm4,\pm5,6,8,\pm10,20$. The three minors are first
  reduced by resultants in $\mathrm{pp}$ with the first-order relation; the gcd in $\mathbb Q[n]$ of the pairwise
  resultants in $v$ is, in each of the 37 cases, $n^{576}$ times one irreducible factor of degree 26. No rational
  root other than 0: **no second-order lift at any integer $n\ge1$** for these polarizations.
- $r=0$, $s=-1$ (script [circlem1.py](circlem1.py), output [circlem1.txt](circlem1.txt); first-order output
  [circlelift_x1=0,-1.txt](circlelift_x1=0,-1.txt)). This polarization is exceptional at first order. The
  elimination does not determine $b_{11}$ and $b_{02}$; instead it fixes
  $I_2=\tfrac n2v+\tfrac34n+\mathrm{pp}/(2n)$. The circle condition $I_2=n$ then reads
  $\mathrm{pp}=n^2(\tfrac12-v)$, and three relations $L_a$, $b_{11}M_b$, $b_{11}M_c$ in $(n,v,b_{11},b_{02})$
  remain. Two branches.
  - $b_{11}=0$, as forced in the other polarizations: one relation $L_a(n,v,b_{02})=0$, quadratic in $b_{02}$
    and in $v$. Linear first-pair modes wherever it has real points. Complete second-order test: the gcd is a
    constant times $n^{432}$, so no lift at any $n\ne0$.
  - $b_{11}\ne0$: $M_b=0$ gives $b_{02}$, $L_a=0$ gives $b_{11}^2$, and $M_c=0$ becomes one equation
    $E(n,v)=0$ of degree two in $v$. So linear modes exist on a curve (I did not examine where $b_{11}^2>0$).
    Second-order test on that curve: the gcd is a constant times $n^{20}$, so no lift at any $n\ne0$.

  A trap in my own scripts, recorded so that nobody reuses them blindly: circlelift.py imposes $I_2=n$ by
  substitution after the elimination. In this one mode the elimination has already solved $I_2$, so the
  substitution does nothing and circlelift.py's own run for $s=-1$ is not on a circle. circlem1.py imposes the
  condition explicitly. [i2check.txt](i2check.txt) records, for each of the other 40 modes, whether $I_2$ was
  solved by the elimination.
- $r\ne0$, three samples (circlelift_oblique.txt): three real relations between $n,\mathrm{pp},v$ remain at
  first order, with no common factor. For given $n$ that is three equations for $\mathrm{pp},v$, so a linear
  first-pair mode exists at most for isolated values. I did not look for those.

**Circles with constant $K=A\ne1$** (script [circleA.py](circleA.py); outputs
[circleA_return_1.txt](circleA_return_1.txt), [circleA_runs.txt](circleA_runs.txt)). Background $K=A$, $x=p=0$,
$Y=-n(A-A^{-1})/2$ from Riccati; zero torsion means $I_2=n(A+A^{-1})/2$. Wave $K=A+\xi+U\xi^2$, the rest as
before. Six cases: $A=4$ (return, null, $s=\tfrac12$), $A=\tfrac14$ (return, null), $A=\tfrac94$ (return). In
each: one relation at first order again; the gcd for the three minors has one irreducible factor of degree 28
with real zeros; after one more minor the gcd is a constant times a power of $n$. So **no second-order lift at
any $n\ne0$** on these elongated circles either. The script also runs the test on the slice $v=0$ alone: there
too the gcd is a constant times a power of $n$, so the wave without a first pair does not lift. The picture is
the same as on the round circle.

**Cross-checks (internal).**

- At $n=2$ the return relation is $\mathrm{pp}=-2(4C^2+289C-291)/(2C+255)$ with $C=nv$: X312's formula for $p'$,
  from a different row engine (X312 used Meridian and metric flatness; here X162's `cartesian.py`).
- At $n=2$ the three numerators have degree eleven in $C$ and gcd one, as stated in returnmode.md. Their
  coefficients are in circlelift_return.txt.
- The null wave at orders $\xi^0,\xi^1$ was computed twice, from the polynomial ansatz of §2.3 (nulllinear.py)
  and from truncated series (circlewave.py): the same remaining equation.
- circleA.py at $A=1$ repeats the return-wave computation of circlerank.py with its own copy of the
  second-order code: the same relation and the same gcd $n^{220}(396n^4-36n^2+5)^{25}$.

**Scope.** Forty-one rational values of the polarization $s$, not $s$ as a symbol: with $r,s$ symbolic the
unit-pivot elimination stops at nine real equations ([circlewave_free.txt](circlewave_free.txt)), which I did not
solve. So this is not yet the statement for all first-harmonic waves, and $s=-1$ shows that polarizations with a
different first-order structure exist. The background is the circle with $K=1$, as in returnmode, and six
cases on circles with constant $K\ne1$; $K$ as a symbol was not treated. Spatial closure of the first variation was not
examined for $s\ne0$. Like returnmode, this is a statement about formal deformations of a circle, not about
equilibria far from one.

### 2.5 Elementary identities on the physical filling (hand)

None of these is used for a proof. They are the dictionary I worked with.

- **Newton form.** $(B\cdot\nabla)B=\nabla P$ with $P=p+|B|^2/2$. In magnetic time every field line is a Newton
  orbit in the potential $-P$ with energy $-p$; the closed lines are periodic orbits; $K$ is a periodic Jacobi
  field on each, $K''=(\nabla\nabla P)K$ (M275 O4.1 has the general statement).
- **The defect as a current.** With $\tilde\lambda=D_0+h$, $J=-fK-\tilde\lambda B$ and $B\tilde\lambda=0$:
  $\tilde\lambda$ is a function on the disk of closed lines, and $h$ is its variation along each circle
  $\Psi=\mathrm{const}$. The first pair is its gradient at the centre, the second pair the trace-free Hessian.
- **First pair as a Laplacian.** On the axis, in units $|B|=1$:
  $\Delta B=-(\lambda^2+\Delta p)\,t-(\partial_b\lambda)\,n+(\partial_n\lambda)\,b$ in the Frenet frame, and
  $\chi=2\kappa\,\partial_b\lambda=-2\nabla P\cdot\Delta B$ for the $\chi$ of `46338eb0`. Item 1 says that
  $\Delta B$ has no principal-normal component on the axis.
- **Whole solid.** From $J=-fK-(D_0+h)B$, $\nabla\Psi=B\times K$, $[K,B]=0$ only:
  $$
   |B|^2\,K(h)=f\,B(|K|^2)-\nabla\Psi\cdot\Delta B .
  $$
  Averaged over a closed line: $K(h)\oint|B|^2dt=-\oint\nabla\Psi\cdot\Delta B\,dt$.
- **Action and period.** $d\oint B\cdot dX=-T\,dp$ on the family of closed lines, $T$ the magnetic period. The
  term $\tilde\lambda B$ of $J$ has no flux through a ribbon of field lines, so no variation of the circulation of
  any order contains $\tilde\lambda$ explicitly.

## 3. The identities tried, and what satisfies each

**Class A: kinematics of the closed-line family, the common return, orbit averages of the force, pointwise force
through degree three.** The brief's §5 controls satisfy everything in this class, and X165's real P4 families
satisfy every P4 statement.

| Identity | Why it gives nothing | Satisfied by |
|---|---|---|
| Action and period, $dc=-T\,dp$, and its variations in the label | $\tilde\lambda$ never enters (§2.5) | §5 controls; this is "circulation alone" of [returnarea (2)](../X312/returnarea.md) |
| Return of the linearized flow written as holonomy plus area on the strain half-plane | Same data as the signed-area identity of X312 | §5 controls |
| Field-period map $l\mapsto l+2\pi/n$ and the half-turn symmetry | They preserve a first pair | X165 P4 first-pair family (even Frenet data) |
| Weighted solvability of the $Q$ rows: $D(\mu c_1)=-(m-1)n\mu c_0$, $\mu=e^{-2\int p}$ | At $m=2$ it is $Q_2$ itself; it defines the pair (§2.1) | X165 P4 first-pair family |
| Relabeling $l\mapsto l+\nu$ on the disk | $H$ is invariant | every example |
| Zero count of $Q_2^0$ (§2.1) | Needs a second, independent count of the zeros of $Q_2^0$; P4 gives none | X165 P4 first-pair family |

**Class B: exact consequences of the pointwise equilibrium that are integrations by parts.** No control is
needed to see that they give nothing: each is implied by the rows order by order, and I found no form of them in
which the degree-four information appears with a sign.

| Identity | Why it gives nothing |
|---|---|
| Killing momenta: $\oint\xi\cdot\nabla P\,dt=0$ on every closed line, $\xi$ a Euclidean Killing field | It is $\oint d(B\cdot\xi)$. At Taylor order $j+1$ in the label it contains the shape of order $j+2$ linearly, with as many new unknowns as equations |
| Index form $-\oint|K'|^2=\oint\nabla\nabla P(K,K)$ and pairings of $K$ with Killing Jacobi fields | Integration by parts of the Jacobi equation; both sides come from the same Taylor data |
| $B\cdot\nabla_B(\nabla_KK)=-|\nabla_BK|^2$ | The same |
| $K(\Delta\phi)=-\operatorname{div}(h_K\nabla\phi)$ for $K$-invariant $\phi$; $\mathcal L_Bh_K=\mathcal L_Kh_B$ | Need entries of $h_K=\mathcal L_Kg$ other than $h_K(B,\cdot)=-h\,d\Psi$; those are the unknown shape (M275 O6) |
| $\Delta P=|\nabla B|^2-|J|^2$ type identities ($\operatorname{tr}(\nabla B)^2$) | On the axis they return Riccati and $G$; no pair |
| Hopf argument on a flux torus with the metric $\lvert B\rvert^2g_T$, for which the lines are geodesics | Returns Gauss–Bonnet |
| $|B|^2K(h)=fB(|K|^2)-\nabla\Psi\cdot\Delta B$, multiplied by $K(h)$ and integrated | Restates the form of $J$ |

**Class C: local algebra on conics.** Every single P5 row is compatible with a first pair: over $\mathbb R$ for
$C_{43}$ (X165, $v=36/37$), over $\mathbb C$ for each of the three (§2.3). So an argument that uses only $C_{43}$
beside P4 fails on X165's real member. One that uses only $C_{42}$, or only $Q_4$, fails if it does not use
reality; I know no real control for those two. Otherwise two of the three rows must be used together.

**New controls.** At the linear level, yes (§2.4): the $n=2$ control of the brief exists for every $n$, and
in other polarizations of the wave. An argument that is linear in the wave fails at every $n$, not only at
$n=2$. Beyond the linear level, none: no circle wave tested lifts to second order (§2.4); the null conic at P4
is a complex P4 solution with a first pair and $G=0$, and X165's real families already cover P4.

## 4. What this says about the structure

- **Where the pointwise information is** (exact on the families where it can be computed, heuristic beyond). On
  X165's real conics and on the null conic the whole exclusion is two numbers: the coefficients of $k^4$ of two
  P5 rows, after P4. They involve no P5 unknown, and two fixed combinations of rows return the amplitude itself
  (§2.3). A replacement proof has to produce the analogue of $3j\,C_{43}+C_{42}$ or $Q_4+2n\,C_{42}$ without the
  grading by powers of $k$. That grading is the pole order at $K=\infty$, which is what the place analysis uses.
- **What P5 is, without the cubic pairs** (exact, §2.1). The three P5 rows are equivalent to three equations in
  which the cubic pairs do not occur, and the six new constants occur only through the entries of $M$, a few
  further explicit functions and constants. The first-pair exclusion at P5 is the statement that, on a P4
  solution with a first pair, three explicit differential polynomials of the P4 data do not lie in that
  finite-dimensional space. On the null conic the part outside the space is the coefficient of $k^4$: the
  functions that carry the new constants only reach $k^2$, and the one sinusoid that reaches further, $\xi^3$, is
  removed by the coefficient of $k^6$.
- **Near a circle the obstruction is a second-order effect, and it is an obstruction to the wave** (exact for
  the polarizations of §2.4, every integer $n$). The linear problem has first-pair solutions for every $n$
  (shown for $s\in\{0,1,-2\}$, where the first-order relation is linear). The
  obstruction is the second harmonic at second order in the amplitude, and at every integer $n$ any two of the
  three P5 rows carry it (checked for $s\in\{0,1,-2\}$). This is the same pattern as on the conics (the
  coefficient of $k^4\sim\xi^2$) and agrees with the brief's remark that the degree-four equations must enter
  nonlinearly in the wave. But the same obstruction is there at $v=0$: near the circle the second-order test
  does not separate the pair from the wave that carries it. What it measures is local rigidity of the circle,
  which is the conclusion of 30 rather than item 1.
- **The pairs are first integrals** (a reading of §2.1). Each row says that the residual of the particular
  equation is itself transported: $Q_2^0$, $C_{32}^0$, $C_{43}^0$ are sinusoids of the allowed speeds with constant
  amplitudes. So the pairs are first integrals of the pair-free equations for the axis data, and item 1 says that
  one of them vanishes on closed axes. Averaging over the period does not help directly: the pair sits exactly at
  the resonant frequency, so the Fredholm condition is the definition of its amplitude.
- **Why global identities fail.** Everything global that I could write down either does not contain
  $\tilde\lambda=D_0+h$ at all (class A) or is an integrated form of the rows with no sign (class B). The pair is
  free at P4 as a residual of $Q_2$ and of $C_{32}$ (§2.1). It is killed only by the overdetermination of the three
  P5 rows, and I found no geometric quantity that reads this overdetermination.
- **Item 2.** I did not get beyond the reformulation $C_{32}^0\equiv0$ and made no attempt on P6.

## 5. Definiteness and signature

There is no key step, so there is nothing to locate. One data point: on the null conic the exclusion is three
linear conditions with rational coefficients on $v$, the same as on the real Euclidean conics. If the rows of
$\mathbb R^{2,1}$ are a real form of the complexified Euclidean rows (I did not verify this; I only read
[lorentz_frame.txt](../X313/brief/lorentz_frame.txt)), then the real null branch $p=\pm Y_L$ of this shape is
excluded at P5 as well. On this one family definiteness is not what kills the first pair.

A second data point: the second-order obstruction of §2.4 is a resultant condition. For the null wave it holds at
every complex $n\ne0$; for the return wave at every real $n\ne0$, the complex exceptions being the values where
the first-order relation is void. No sign and no positivity is used anywhere in §2.4.

## 6. What failed, and scope

- No proof of item 1 or item 2, and no partial theorem.
- Class A is a negative with controls. Class B is weaker: "I found no use", not "no use exists".
- §2.3 is exact but concerns one ansatz. §2.4 is exact but concerns 41 sampled polarizations of first-order
  waves on the $K=1$ circle and six cases on elongated circles, and its second-order obstruction is not specific
  to the pair. §2.5 is by hand; the
  whole-solid identity was derived twice by hand and checked at first order on the axis, nothing more.
- A wrong reading that I made and corrected during the work: the three minors of circlelift.py have common real
  zeros at isolated irrational $n$, and for a while I took these for second-order lifts with a first pair. They
  are points where the three-minor test is blind. The complete test (ten minors, circlerank.py) shows no lift
  there. Nothing in this file rests on the wrong reading.
- Runs stopped by a limit (unfinished, no result taken from them):
  - [nullsolve.py](nullsolve.py), a general Gröbner basis of the 43 null-conic equations in Singular: stopped by
    its 780 s limit ([nullsolve.txt](nullsolve.txt)). Replaced by the triangular elimination nullelim.py, which
    finishes in under a second after the rows are built.
  - the first version of nullcheck.py hung in a symbolic gcd over algebraic numbers and was stopped by the run
    limit. The version in this directory uses resultants only and finished.
  - the first run of [circlefind.py](circlefind.py) (a secant search in the polarization, eight steps) was
    stopped by the 900 s run limit after five evaluations: exact arithmetic with a polarization of 20 digits is
    slow. No result is taken from it. [circlefind_1.txt](circlefind_1.txt) is a later, finished run with two
    evaluations only.
- Pending cluster requests: none. The cluster was not used.
- Tooling: five shell commands were denied by the permission mode.
  - In the first hour: one compound command (write a script, create `scratch/`, edit in place, run). I did not
    retry it; scripts were written directly into `swarm/M276/` and run with plain `swarm/sw run M276 <script>`.
    Because of that the runs used the default memory cap of `swarm/sw run` (3 GB), not an explicit 2 GB setting.
    No run was stopped by the memory cap; the one run whose peak memory was recorded (nullsolve.py) used 0.37 GB.
  - Near the end: two commands that ran circlelift.py and piped its output through a `sed` range filter. The
    same runs with `tail` in place of that filter were accepted, so the filter was the cause. I dropped it. The
    denied commands did not run anything.
  - Later two more, both only for looking at output while a run was going: one that began with `sleep 240`, one
    that piped `grep` through `tail -n +44`. I did not retry them and read the output files with the file tools
    instead. They ran nothing.

## 7. Not pursued, and what I would try next

1. **Local rigidity of the circle by waves** (days, workstation). §2.4 samples 41 polarizations on the $K=1$
   circle; one run of circlerank.py takes 15 s, so the limit is the symbol $s$, not time. What remains there:
   $s$ as a symbol (pivots like $1+s$ are no longer units; localize at them, and watch for further values like
   $s=-1$ where the elimination changes), the isolated solutions with $r\ne0$, waves in higher harmonics, and
   the constant $K$ of the circle as a symbol. If no wave lifts, the circle is isolated to second order among P5 plateau
   germs: a perturbative
   form of "the axis is a circle" that uses no place analysis and no pair. It would still not be item 1, and it
   says nothing far from circles. To see the pair itself one needs a background on which the obstruction
   depends on $v$: X165's conics, where the exclusion is linear in $v$ (§2.3). Look there for the combinations
   $3j\,C_{43}+C_{42}$ and $Q_4+2n\,C_{42}$ in the second-order minors of a wave; a combination that isolates
   $v$ for all waves would be the pointwise input for a periodic integral argument.
2. **The whole branch $G=0$** (cluster; size unknown, I would start at 64 GB). By §2.2 it is a polynomial vector
   field on $(k,x,p,a,b)$ with the rows as constraints. A differential elimination there decides whether any
   complex P5 germ with $G=0$ carries a first pair. Expected: none. "None" removes the use of definiteness at
   "$G=0\Rightarrow p=Y=0$". A solution would be the complex control that §2.3 did not find.
3. **Off-shell monodromy** (idea only). The graph of $B$ is an invariant three-manifold of the Newton flow in
   $T^*\mathbb R^3$, foliated by periodic orbits, and the symplectic form restricts to it as $\iota_J\mathrm{vol}$.
   The monodromy of each closed line also acts on the three directions off the graph. Symplectic duality ties
   that action to the one on the graph, where the return is the identity up to shear. I did not work out whether
   the off-graph block carries $\tilde\lambda$.
4. **A sign for $Q_2$.** §2.2 has the principal part $\tfrac43e^{2\int p}D(e^{-2\int p}G')$. With $G\ge0$ on the
   real axis a maximum principle or a weighted integral over the period would constrain $pa+nb$. The zero-order
   coefficient has no sign that I could use, and P4 alone cannot suffice (X165).
