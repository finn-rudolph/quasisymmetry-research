# Level four on the localized chart

**(R4) remains open.** The prolongations fit, but the dimension test did not finish at the required slice dimension. At the seven constants below modulo 65537, the Killing locus has dimension 2 and the full localized $V$ has dimension between **2 and 6** over the algebraic closure. The upper bound follows from a global codimension-three certificate and also holds for generic seven constants in characteristic zero. A five-free-coordinate fibre was empty. Two exact F4 formulations of a six-free-coordinate fibre reached the memory cutoff without a verdict.

At two smaller primes I determined $V$ on **all base-field rational points**, allowing every nonzero $W$. Every survivor was Killing. There is also a characteristic-zero result for germs of constant curvature with M126's rational helical constants and the same $W$ and curvature, without a jet-neighbourhood assumption.

Run `bash check.sh` in this directory to rebuild the exact input and check the certificates, completed elimination tests and exhaustive point counts. The separate commands `bash check.sh measure` and `bash check.sh stress` reproduce the expansion benchmarks and resource-bounded six-coordinate attempts, respectively. The latter can terminate at a cutoff. The script lists the exact arguments and CPU assignments and uses the lane virtual environment by default. The saved transcripts, including parameter values and per-order sizes, are in [measurements](measurements/). Singular was invoked directly, and the alternate F4 computations used the installed msolve executable with exact finite-field linear algebra.

## Equations, coordinates and validation

I used the exact rational polynomials in `M126_code/r4_test.py:prepare`, which implements Proposition 7.1. `export_r4.py` changes its output compiler to retain the rational coefficients and powers of $i$. The term counts for $Q'',\bar Q'',\operatorname{Im}(\bar Q Q'''),\Xi_4$ are 34, 34, 184, 801. In particular $\Xi_4=6e_{03}|_{h_{FFF}=0}/K^3$ on the reduced system. I used the indicated square root of $-1$ in each prime field. Bars are independent algebraic coordinates. The chart in every test has $K\bar K Q\bar Q\ne0$ and $W\ne0$, except where explicitly taking a larger ambient ideal. The theorem for $Q\equiv0$ is supplied in the brief.

The parameter order throughout is $(h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG})$. Put $\delta=K\bar g-\bar K g=W/(2i)$. Level two gives $X\delta=0$. The seven moving coordinates after fixing $\delta\ne0$ and quotienting by the complexified frame rotation are
\[
 t=(K\bar K)^{-1},\quad a=g/K,\quad c=\bar K Q/K,\quad d=K\bar Q/\bar K,\quad
 u=Q'/Q,\quad v=\bar Q'/\bar Q,\quad j=J/(cd).
\]
Write $b=\bar g/\bar K=a+\delta t$ and $A=a-2c,\ B=b-2d$. The rotation acts with weights $(1,-1,1,-1,2,-2,2,-2,0)$ in the nine original variables. Its section $K=1$ has $\bar K=1/t,\ g=a,\ \bar g=b/t,\ Q=tc,\ \bar Q=d/t$. These formulas and the freely chosen phase $K\in\mathbb G_m$ invert the change of variables. Thus no finite-field or algebraic-closure chart points are lost in the quotient. The projected field follows by differentiation:
\[
 Xt=-t(A+B),\quad Xa=h_F-2bc-aA,\quad
 Xc=c(u+B-A),\quad Xd=d(v+A-B),
\]
\[
 Xu=Q''/Q-u^2,\quad Xv=\bar Q''/\bar Q-v^2,\quad
 Xj=\frac{1}{cd}\left(\frac{\bar Q'Q''-Q'\bar Q''}{2i}
 +\operatorname{Im}(\bar Q Q''')\right)-j(u+v).
\]
The code checks the rotation weights term by term. In the quotient $M=t^2c^2d^2$ clears the field denominators. In raw coordinates I used $M=K^2\bar K^2 Q\bar Q$. If $Y=MX$ and $X^k\Xi_4=N_k/D_k$ with monomial denominator $D_k=x^e$, the exact recurrence is
\[
 N_{k+1}=YN_k-N_k\sum_{e_l\ne0}e_lY_l/x_l,\qquad D_{k+1}=MD_k.
\]
The selected $M$ makes every summand polynomial. I specialized state coordinates **after** taking derivatives.

For an independent check, `verify_r4.py` starts with the supplied unreduced `polys/{C3,w11,e03,e12}.txt`. It integrates level two and solves successively for $Q^{(n+2)},\bar Q^{(n+2)}$. In $D^n C_3$ their top combination is $8K\bar K(\bar Q Q^{(n+2)}+Q\bar Q^{(n+2)})$. The difference is fixed by $J$ at $n=0$ and by the top combination $16i(\bar Q Q^{(n+2)}-Q\bar Q^{(n+2)})$ of $D^{n-1}w_{11}$ afterwards. The program sets the top jet temporarily to zero and subtracts the resulting lower-order residual. Thus each lift solves these two invertible linear equations. Direct power-series substitution then gives the derivatives of $6e_{03}/K^3$ and checks $K e_{12}=3\bar K e_{03}$. Both the raw and quotient prolongations agreed through $k=14$ at an independently rotated random state and at M126's rational Killing datum. At the random state the first derivative was 35859 modulo 65537. At the Killing datum the value was 32937, the residue of $1424911/21875$, and all fourteen derivatives were zero.

## Large-prime benchmark

Here $p=65537,\ i=256$, seed 64 gives $(62412,16365,52948,2209,26675,35213,26394)$ and the sampled value of $\delta$ is 19325. The degrees below include the common denominator clearing in the recurrence. Seconds are for the single differentiation producing that row, on one pinned core. Memory is process high-water RSS.

| $k$ | Raw terms | Raw degree | Raw seconds | Quotient terms | Quotient degree | Quotient seconds |
|---:|---:|---:|---:|---:|---:|---:|
|0|547|16|—|479|10|—|
|4|24,318|44|0.025|16,033|38|0.016|
|7|167,494|65|0.285|93,927|59|0.106|
|10|783,397|86|1.455|381,666|80|0.476|
|14|4,193,046|114|5.926|1,737,825|108|2.407|

The peaks through order 14 were 551,780 KiB raw and 243,328 KiB in the quotient. The polynomial expansion itself fits the budget.

### The Killing control at the random constants

A stationary quotient point has $Xt=Xa=Xb=0$ with $b=a+\delta t$. Using $Xa=h_F-a^2-2(b-a)c$ and its barred analogue gives
\[
 c=\frac{h_F-a^2}{2(b-a)},\qquad d=\frac{b^2-h_F}{2(b-a)},\qquad
 L=a-2c,\quad u=2L,\quad v=-2L,\quad j=0.
\]
Indeed $A=-B=L$, stationarity of $c,d$ determines $u,v$, and stationarity of $u,v$ gives equal $Q''/Q=\bar Q''/\bar Q$, hence $j=0$. Conversely, when all seven components vanish, the lift has the Killing pattern $K'=LK,\ Q'=2LQ$ and its barred partner, as in Lemma 6.1. I call these the Killing points over the finite fields as well.

With all seven constants fixed and $W$ allowed to vary, use coordinates $a,b,t$ in this formula. Substitute the rotating jets $Q^{(m)}=(2L)^m Q$ and their barred partners into the original $C_3,w_{11}$. Their vanishing is sufficient for a Killing solution of the reduced equations because they hold along the whole phase orbit and the scalar $\Xi_4$ is phase invariant. After clearing and removing units on the chart, the two polynomials have total degrees 7 and 10 and gcd 1. This is an exact computation in `killing_family.py`. In affine three-space they have no common surface component, also after algebraic closure (a common geometric factor would give a common factor over the finite field by taking its conjugates). Every component of their nonempty intersection on the chart has dimension at least one by the height theorem. Nonemptiness is checked in the next paragraph. Thus the Killing locus has dimension **one in the phase quotient and two before quotienting** for these seven constants.

At $\delta=19325$ substitute $b=a+\delta t$ in the equilibrium field. Its first four components then vanish identically, the fifth and sixth conditions agree, and two equations remain in $(a,t)$. Set $C=h_F-a^2,\ D=(a+\delta t)^2-h_F$. Singular gives dimension 0 and vector-space dimension 12 for the two equations (degrees 6 and 12) with $z\,tCD=1$.

I also tested isolation in the **full moving system** at every point of this fibre. At an equilibrium of $Y=MX$, the product rule gives $d(Y^k\Xi_4)=d\Xi_4\,(dY)^k$ by induction. The first seven rows can thus be computed in the finite equilibrium algebra. Clearing each matrix by a common unit and reducing after multiplication preserves the determinant test. Adjoining their determinant to the equilibrium equations gave the unit ideal (killing_r4.py). Since the powers of $Y$ and $X$ generate the same successive ideals on $M\ne0$ (triangular change with invertible diagonal), the first seven conditions isolate reduced simple points there. The equilibrium scheme, which contains these points and is a closed subscheme of that simple zero set locally, is also reduced. This proves there are **12 distinct geometric Killing points** in this quotient fibre. A disjoint component remains possible.

### A global bound at the sampled nonzero $W$

At these constants and $\delta=19325$, the first **three** prolonged equations cut a pure four-dimensional set in the seven-dimensional quotient chart over the algebraic closure. In particular $\dim V\le4$ on this fixed-$\delta$ quotient. Here is the certificate, implemented in `height_r4.py`.

Divide each numerator by its monomial content (all removed variables are units). In the variable $j$ the three polynomials have degrees $2,2,3$. Denote them by $P_1,P_2,P_3$ and their pairwise $j$-resultants by $R_{ik}$. The projection to the six other coordinates lies in their common zero set. With $P_1=Aj^2+Bj+C_0$ and $P_2=D_0j^2+Ej+F$, the program forms
\[
 R_{12}=(AF-C_0D_0)^2-(AE-BD_0)(BF-C_0E).
\]
Its primitive part after removing $t^4c^6d^6$ has total degree 40 and 214,620 terms. On the explicit affine line in [the height certificate output](measurements/height.log) the primitive part still has degree 40. The gcd there of this polynomial and the other two resultants is 1, using the Sylvester resultants of the restricted polynomials with their original $j$-degrees. Any common nonconstant factor in the six-variable polynomial ring over the algebraic closure would still have positive degree on that line. Indeed degree on the line cannot increase for any factor, and degree of the product did not drop. Thus the projected set has dimension at most four in the localized base.

Finite $j$-fibres give the same upper bound upstairs. For an infinite fibre all coefficients must vanish. Here $A$ is affine in $u$ with coefficient $65489\,t^3c^3d^3$, a unit. The leading coefficient $T$ of $P_3$ depends just on $(t,c,d)$ and is nonzero. After solving $A=0$ for $u$ and clearing the unit denominator, the coefficients of $D_0$ as a polynomial in $(a,v)$ have no common factor with $T$ on the torus. The code checks this gcd. On each irreducible component of $T=0$ times the $(a,v)$-plane, $D_0=0$ consequently cuts the dimension by at least one. The infinite-fibre base has dimension at most three, giving dimension at most four even after allowing arbitrary $j$. Finally, nonemptiness and the height theorem for three generators give dimension at least four on each component. This bound concerns the entire chart at these parameters, independently of random-fibre dimension heuristics.

### Generic characteristic-zero consequence

The first three equations also cut a pure four-dimensional set over the algebraic closure of the rational function field of the seven parameters **and** $\delta$. The transfer uses degree bounds.

Use $\eta=ij$ in place of $j$. In these coordinates the field and output have rational coefficients. In the two accelerations and in $\Xi_4$, the parity of the power of $i$ equals the parity of the power of $J$. In $\operatorname{Im}(\bar Q Q''')$ the parities are opposite, and the equation for $\eta$ multiplies this expression by $i$. With all eight parameters independent, universal_r4.py constructs the three primitive polynomials over the rationals and verifies every coefficient after mapping to the large-prime computation. The equations involve only fixed rational denominators prime to 65537.

For the universal resultant, the state degrees of $(A,B,C_0,D_0,E,F)$ are $(10,12,14,14,16,18)$, so the displayed resultant expression has degree at most 56. In each of $t,c,d$ the six coefficients have minimal exponents $(2,1,0,2,1,0)$. This makes the resultant divisible by the fourth power of each variable. For $c$ and $d$ the next two coefficients also vanish identically. The code verifies this in the parameter polynomial ring by taking the indicated minimal powers out of the six inputs and multiplying the resulting expressions modulo the square of the selected variable. Thus the universal $R_{12}/(t^4c^6d^6)$ has state degree at most 40. Its finite-field line restriction attained 40. By Gauss's lemma, a common nonconstant state factor over the parameter function field gives a primitive common factor over the coefficient UFD (integer coefficients with the fixed denominators inverted, and polynomial parameters). Every factor of this divided $R_{12}$ retains its state degree under specialization to the line, since the product retained its degree. The unit gcd rules out such a common factor. Geometric common factors give the same contradiction by taking conjugates.

For the infinite-fibre argument the universal coefficient of $u$ in $A$ is $48t^3c^3d^3$. The primitive leading coefficient of the third polynomial in $\eta$ is
\[
T=-184\delta t^2cd-400tc^2d+400tcd^2+5c-5d.
\]
It retains state degree four under specialization and acquires no torus monomial factor. The same degree-preservation argument, applied to $T$ and the coefficients of the substituted $D_0$, transfers their coprimality. This proves the generic upper bound.

For nonemptiness use any of the certified simple modular Killing points. There the seven equations have an invertible state Jacobian. By the Jacobian criterion for an étale presentation, on this determinant open the scheme defined by the seven equations is étale over the base of parameters and $\delta$ over the localized integers. An étale morphism is open. Its image contains a point, hence contains the generic point of the irreducible base. The generic first-three locus is therefore nonempty, and the height theorem completes the pure-dimension statement. The dimension of the invariant subset of this three-equation locus remains open.

**Allowing all $W$ at fixed seven constants.** At the large-prime sample, the fixed-$\delta$ argument also works over $\overline{\mathbb F_p(\delta)}$ by the same specialization to 19325. It remains to bound the exceptional $\delta$ fibres, both here and over the field of generic seven constants in characteristic zero. Evaluate $R_{12}$ at the two six-coordinate states $(1,2,3,4,5,6)$ and $(2,1,4,3,6,5)$, leaving $\delta$ and the seven constants symbolic. Both retain their $\delta$-degree 13 at the finite-field sample and their univariate gcd there is 1 (all_w_r4.py). Consequently they have no common $\delta$-root either there or over the field of generic seven constants in characteristic zero, again by degree preservation. Thus at **every** nonzero $\delta$ the resultant is nonzero as a polynomial in the six base coordinates. The finite-$j$ part has dimension at most five in each such fibre. For an infinite $j$-fibre, $A=0$ determines the coordinate $u$ and $T=0$ independently cuts the $(t,c,d)$-torus, since $T$ is nonzero for any $\delta$. This bounds that part by $6-2+1=5$ as well.

A component dominating the $\delta$-line has dimension at most $4+1$. A vertical component has dimension at most five by the uniform bound. The first three equations therefore cut a pure five-dimensional set in the eight-dimensional phase quotient with all $W\ne0$, since it is nonempty and has three generators. Restoring the phase gives **pure dimension six in the original nine states**. This proves the stated upper bound on $V$ at the sampled seven constants and for generic seven constants in characteristic zero.

### Sliced ideals

Every dimension or unit verdict below is exact for its **specified fibre** over $\overline{\mathbb F}_{65537}$. Slice seed 401 gives $t=65233,\ a=13282,\ c=56058,\ d=36711,\ v=63179$ when those respective quotient coordinates are frozen. `slice_r4.py` uses Singular 4.4.1 directly. Denominator factors are removed only for units, and a guard is inverted whenever its coordinates are free. The smaller tests gave the following lengths, counting multiplicity.

| Free variables | Last nonempty truncation | Next truncation |
|---|---:|---:|
| $u,j$ | $k=2$, length 11 | $k=3$, empty |
| $u,v,j$ | $k=3$, length 69 | $k=4$, empty |
| $a,u,v,j$ | $k=4$, length 654 | $k=5$, empty |

For a positive control take the parameter values and the fixed coordinates of M126's rational Killing datum. In the $(u,v,j)$ slice its length was 69 at $k=3$ and **one** at $k=4$. The code checks that the retained rational point is precisely on the guarded equations.

A larger slice fixed $\delta=19325,\ t=65233,\ cd=13282$. Its free coordinates are $a,u,v,j$ and the angle on $cd=13282$, so its dimension before prolongations is five. Reducing monomials with this binomial relation **after** differentiating the raw system keeps the degrees at $k+4$ through $k=8$. Exact F4 (msolve 0.11.0, linear algebra mode 1) gave leading ideal $(1)$ in 124.7 seconds and about 1.08 GiB peak sampled RSS. Thus this entire five-free-coordinate fibre is empty. Fixing both $t$ and $cd$ can miss a moving curve in the fixed-$\delta$ quotient.

## Exhaustive rational-point checks

All counts are for the phase quotient, at fixed seven constants and **all** nonzero $\delta$. In $\mathbb F_p$ its full localized domain has $(p-1)^4p^4$ points (three nonzero chart coordinates and nonzero $\delta$, plus four unrestricted coordinates). The program `rational_r4.py` enumerates exactly this set. It builds derivatives in the polynomial ring first. It then evaluates the first four on rectangular grids by successive integer matrix multiplications and univariate Horner evaluation in $j$. Exponent reductions for grid evaluation use $x^{p-1}=1$ on the torus and $x^p=x$ on affine coordinates. The subsequent polynomials are evaluated at every survivor. As an independent classification the program enumerates all $(t,a)$ in the equilibrium formulas and checks all seven vector-field components. Raw point counts multiply the quotient counts by $p-1$.

| $p,i$ | Seven constants | Domain | After $k=4$ | After $k=6$ | After $k=7$ | After $k=8$ | Equilibria |
|---|---|---:|---:|---:|---:|---:|---:|
|13, 5|8, 2, 11, 10, 7, 9, 11|592,240,896|20,636|132|22|12|12|
|17, 4|16, 4, 13, 1, 7, 9, 7|5,473,632,256|65,886|210|26|18|18|

Independent unreduced series also matched the raw and quotient derivatives through orders 8 and 10 at separate states in these respective fields. At both parameter points the eight-equation survivors are exactly the Killing points. Equilibria annihilate every positive Lie derivative of the phase-invariant output, so this proves equality for $V(\mathbb F_p)$ itself. A positive-dimensional component over the algebraic closure can have no base-field point away from Killing. These counts do not give its dimension, and signs such as $h_F<0$ have no meaning in these fields.

## Constant curvature as a separate branch

A slice $t=t_0$ could miss a component on which curvature stays constant at some other value. Imposing $Xt=0$ **along the solution** gives a smaller problem. At the rational Killing control, with $t=1$ identically, $\delta=-14i/5$ and the seven constants
\[
(-4/5,\,-616/125,\,3/10,\,-1/5,\,-11241/700,\,2/5,\,1/2),
\]
every analytic solution on the chart is Killing through level four. This excludes other constant-curvature solutions even far from the control point at these data. Its helical Killing solution is itself elliptic and has nonclosed axis.

Write $r=(a+b)/2$ and $x=r',\,y=r''$. The difference $b-a=\delta t$ is constant. Level two determines
\[
 c=\frac{h_F-a^2-x}{2(b-a)},\qquad d=\frac{b^2-h_F+x}{2(b-a)},\qquad A=a-2c=-B .
\]
Thus $r$ constant suffices for the Killing pattern. In the section $K=1$, the jets of $Q$ are $t(\partial_s+2A)^m c$, and the barred ones are $t^{-1}(\partial_s-2A)^m d$. These follow from differentiating $Q=(K/\bar K)c$ before taking the section. Substitution of these jets in the original $C_3,w_{11}$ uses rational arithmetic in $r$ and its jets, with $i^2=-1$ during assembly. The final residuals have rational coefficients.

If $c=d$ identically, $x=H(r)=h_F-(a^2+b^2)/2$. Successive derivatives give $y=H'H$ and $r'''=(H'H)'H$. The residual $C_3$ becomes $169r^2/50+156r/125+15503/1250$, forcing $r$ constant.

On the open branch $C_3=\lambda r'''+R$, with $\lambda$ a nonzero constant multiple of $i(c-d)$. Write $Y=\lambda x\partial_r+\lambda y\partial_x-R\partial_y$. Then $r'''=-R/\lambda$ and $r''''=(R\,Y\lambda-\lambda YR)/\lambda^3$. Substituting into $w_{11}$ and clearing gives $f_0(r,x,y)$. Form $f_1,\ldots,f_4$ by applying $Y$ and removing only factors invertible on $x\lambda cd\ne0$. All five residuals must vanish there. Their total degrees are $11,15,18,21,24$ and their $y$-degrees are $3,4,5,6,7$.

The exact rational polynomial $\operatorname{Res}_y(f_0,f_1)$, after removal of factors of $x\lambda cd$, has $x$-degree 20. At $r=2\bmod 65537$ it still has $x$-degree 20, all five $y$-degrees persist, and its gcd with the specialized pairwise $y$-resultants is 1. By Gauss's lemma and preservation of $x$-degree, these polynomials are coprime as a family in $\mathbb Q(r)[x]$. A Bézout combination, with denominators in $r$ cleared, therefore forces a nonzero polynomial in $r$ alone to vanish along an open-branch solution. A nonconstant analytic $r$ would have an arc with $x\ne0$ and, unless on the identical $c=d$ branch, $\lambda\ne0$. It cannot take values in this finite zero set. This proves the claim. The code is curvature_exact.py. A separate modular reduction at the large-prime random constants, $\delta=19325,t=65233$, also gave the unit ideal on the open branch (curvature_r4.py).

## Gate and remaining work

At fixed seven constants the Killing dimension is two in the nine states. A referee-style projection onto three coordinates therefore leaves **six free state coordinates**. Equivalently, in the seven-dimensional quotient at fixed $\delta$, a nonstationary characteristic-zero orbit has positive-dimensional closure. One generic scalar slice still leaves six coordinates for the test. Holding another independent coordinate fixed makes the problem smaller but can remove precisely the curve being sought. A dimension match alone would also leave open a disjoint component of the same or smaller dimension. At a fixed $\delta$, proving the whole quotient zero-dimensional would exclude a moving characteristic-zero orbit there.

I tested the following genuinely six-dimensional fibres.

| Slice and implementation | Truncation | Finished measurement | Algebraic answer |
|---|---:|---|---|
| $t=65233$, direct Singular slimgb with $zcd=1$ | 7 | Parsed all equations, 360 s wall cutoff, 165,000 KiB sampled peak | Undecided |
| $tcd=65233$, exact F4, cubic relation | 10 | 531.5 s, 5,017,864 KiB sampled peak at the RSS cutoff | Undecided |
| Same $tcd$ fibre with nine quadratic torus relations | 9 | 341.2 s, 5,017,820 KiB sampled peak at the RSS cutoff | Undecided |

The direct $t$ slice contains 715 terms in the first numerator and 24,072 in the seventh, of degrees 11 and 29. For $tcd=\beta\ne0$ one may retain $t,c,d$ and lower every common exponent by replacing $tcd$ by $\beta$. The six-core F4 run reached a degree-17 matrix of $124{,}839\times231{,}474$. A further presentation adjoins $tc,td,cd$. Its nine quadratic relations replace each noncanonical product of two torus generators by a lower-degree monomial. In particular they enforce the definitions of the three added coordinates and $tcd=\beta$, so the two presentations give the same slice. Their normal monomials are obtained by first taking out powers of $tcd$ and then pairing the two remaining distinct factors. This lowered the input degrees to $5,\ldots,13$ but the degree-16 F4 matrix reached $1{,}810{,}255\times1{,}924{,}559$. Neither interrupted computation supplies a dimension. The RSS limits left room for the parent process and the rest of the 6 GiB allocation.

**Decision.** I stopped at feasibility. The algebraic-closure test at the required dimension was unaffordable in the measured formulations. I did not start the second-stage survey of exceptional constants. I found no extra component, and have no global exclusion, no reality or closedness conclusion, and no proof of (N).

**Next attempts.** I would first eliminate the low-degree $j$ variable in the localized ring, splitting out its leading-coefficient locus as in the height proof, and keep the additional constraints as subresultants rather than expanding nested resultants. A complementary route is F4 or a sparse Macaulay calculation directly in the torus normal monomials, so that binomial reductions do not occupy matrix rows. For this last presentation, in four additive variables and the two-dimensional torus the filtered space through degree $D$ has $\binom{D+4}{4}+6\binom{D+5}{6}$ normal monomials, obtained by counting $6l$ torus monomials of each exact degree $l>0$. Even the compressed space has 330,429 monomials at $D=16$. I did not implement this solver or a decomposition over exceptional $\delta$. A proof for the unrestricted system must also deal with parameter strata missed by generic slicing.
