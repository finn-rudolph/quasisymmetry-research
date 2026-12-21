# M278 result: fourth-order quasisymmetric jets with a closed axis

Lane M278, 20 Dec 2026. All levels below are **internally checked** (CLAIM until a referee re-derives).
"Exact" means exact arithmetic over $\mathbb Q$; "numerical" gives the precision.

## Most important first

1. **The answer depends on one convention, and under the literal one the expected theorem is false.**
   - The six P5 rows read $\beta$ only through degree 3. The statement "a quadratic first pair forces $j_2=0$"
     ([X166 §2](../X166/core.md#2-what-finite-symmetry-does-to-transport)) uses the radial force equation at degree 4,
     i.e. the existence of $\beta_4$. That equation is not a P5 row.
   - Without it, quadratic-first transport **with shear** on the matched conic is a two-parameter surface $\Sigma$.
     It contains $\Gamma_0$ (pair amplitude $V=0$) and $\Gamma_1$ ($j_2=0$) as two curves.
   - On $\Sigma$ the two extremal normal lines meet along a curve, and the meeting angle sweeps $(0,\pi)$. So closed
     non-circular axes exist. One example: 3 periods, $w_0=3/2$, embedded, all six rows zero to 50 digits in X162's
     engine ([§3.6](#36-quadratic-first-transport-with-shear-the-surface-sigma)).
   - With the degree-4 radial equation imposed, $\Sigma$ collapses to $\Gamma_1$ and the expected picture returns.
   - The same happens one order down. On the matched conic the relation $V+j_2=\tfrac n4(1-2AI_2^2)$ comes from
     $C_{32}$ alone, and with it all third-order rows hold for every $(n,A,I_2,j_2)$ (exact,
     [quad_shear.txt](quad_shear.txt)). So at third order M277's `m23` ($V=0$) and `t_second` ($j_2=0$) are two
     sections of one four-parameter family. M277 has since recorded it (`m23_pair_shear`, its
     [pairs.md](../M277/pairs.md)). At third order this family is legitimate in both conventions when
     $p_\psi(0)\ne0$: the degree-4 radial equation then involves $b_4$, which a third-order jet does not fix.
2. **Cubic-first transport with shear is a curve $\Gamma_3$, not a point** (on the conic ansatz).
   - $\lambda=n/\omega=2$, index-one pair, $j_2=\omega(H\omega^2-1)/2$, two equations $F_s=G_s=0$ in $(A,v,\omega^2)$.
   - Its section $j_2=0$ is X158's point (`ad58b373`). Its section $b_C=0$ (no pair) is X31's $a=2$ point
     (`3a5e47e5`). Both are reproduced.
   - At $\lambda=4/3$ (index three) shear allows exactly two isolated real points. Neither closes.
   - Closure on $\Gamma_3$ is again arithmetic: the lines meet at discrete parameters.
   - **Not proved:** that every cubic-first solution with shear lies on a conic. X158's proof of this does not
     transfer: one of its local exclusions fails when $j_2\ne0$ ([§3.5](#35-the-reduction-to-the-conic-with-shear)).
   - The natural non-conic candidate is empty: X151's "quadratic in a sinusoid" carries **no third-order solution
     at all** on a real arc, for any profile constants and any shear (exact; rows confirmed in a second engine).
3. **Over a circular axis every fourth-order QS jet is axisymmetric through order four**, for $w_0\ne0$ and for
   $w_0=0$, in both conventions. At $w_0=0$ also $p_\psi(0)=p_{\psi\psi}(0)=0$, $I_2=0$, $\beta_1=0$.

## 1. The notion of a fourth-order jet

Conventions: [X162 disk.md §1](../X162/disk.md) (`b29712d1`). $r^2=2\psi=q$, $b=1+u+\dots$, $l=g\varphi_B$, $D=\partial_l$,
$R=\partial_\theta$, $\omega=n+j_2q+\dots$, $n=w_0/g$, $K=k^2$, $p_\psi=\mathrm{pp}+\mathrm{pp2}\,q+\dots$,
$I=I_2q+I_4q^2+\dots$.

**P5 (literal fourth-order jet).** The embedding and $b$ through degree 4, $\beta$ through degree 3, with:
- the radial force equation $(D+\omega R)\beta=G_\psi+\omega I_\psi+p_\psi S$ through degree 3;
- the shape equations through degree 4, i.e. Riccati and $Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=0$;
- $b$ through degree 4 independent of $l$.

This is the user's notion as the near-axis literature counts orders: order $n$ carries $X_n,B_n$ and $\beta_{n-1}$
(Landreman–Sengupta, `refs/near_axis_quasisymmetry.tex` l. 1595 ff.: $\beta_1$ enters the second-order construction).
It is also what the graph calls P5 ([X166 §2, last paragraph](../X166/core.md#2-what-finite-symmetry-does-to-transport)).

**The radial equation one degree up.** At degree 4 it reads
$(D+nR)\beta_4=-j_2\,qR\beta_2+[\,l\text{-independent}\,]$, and the bracket reads only $b$ through 4. If $\beta_2$
carries a transported pair $H_2$, then $qRH_2$ lies in the kernel of $D+nR$ and a periodic $\beta_4$ exists iff
$j_2H_2=0$. So:

- **(R4)** "the degree-4 radial equation is solvable" is a condition on the P5 data alone. It needs no fifth-order
  symmetry.
- **(R5$_0$)** If $\mathrm{pp}=0$ the same holds at degree 5: the right side then reads $b$ through 3, and solvability
  is $j_2H_3=0$.

A jet violating (R4) is not the truncation of any fifth-order MHS jet, symmetric or not.
**Strict jet** := P5 + (R4) + (R5$_0$). The brief's table is the strict notion. The brief's "precise form" is the
literal one. They differ exactly on quadratic-first transport with shear (and, at $\mathrm{pp}=0$, on cubic-first
with shear).

*Recommendation.* State the classification for strict jets and record $\Sigma$ as what literal P5 allows. The user
should choose; the mathematics of both is below.

## 2. The classification

Throughout: a closed embedded axis of length $2\pi g$, $k>0$, definite Hessian, common real profiles, mean gauge,
$c_{03}=0$. "Conic" means, with $\lambda=n/\omega$ and a real parameter $v$,

```math
K=A+\sqrt{A^2-1}\cos2\omega(l-l_0),\quad A>1,\qquad \sigma=\frac{D\log k}{\omega},\qquad
\tau=\omega\Big(v-\frac1K\Big),\qquad I_2=\omega\big(v+(\lambda-1)A\big).
```

**Theorem 1 (strict jets; one hypothesis (K) open).** A strict fourth-order QS jet about a closed embedded axis is
one of the following, up to Euclidean motions, gauges, arclength phase and reflection.

**(a) Axisymmetric.** The axis is a circle and $N=0$. In the Frenet frame of the circle all coefficients of the
embedding, of $b$ and of $\beta$ are independent of $l$. No transported pair is present. Moreover:
- $w_0\ne0$: $2I_2=n\big(k^{-2}+k^2(1+\sigma^2)\big)$, and the six rows are polynomial conditions on constants;
- $w_0=0$: $I_2=0$, $p_\psi(0)=p_{\psi\psi}(0)=0$, $\beta_1=0$, $2I_4=j_2\big(k^{-2}+k^2(1+\sigma^2)\big)$; $\beta_2,\beta_3$
  are solved; $b$ through 4, $k$, $\sigma$, $j_2$ and three shape constants $f_2,f_3,f_4$ are free.

Every jet over a circular axis is of this kind (this half also holds for literal jets).

**(b) Not axisymmetric.** Then $p_\psi(0)\ne0$, $w_0\ne0$, $mw_0\in\mathbb Z$ for some $m\le3$, the axis is nowhere
locally a circle, and the leading data lie on one conic for all $l$. The jet is a point of one of three curves:

| Curve | $\lambda$ | Transport | Shear | Equations | Source |
|---|---|---|---|---|---|
| $\Gamma_0$ | 1 | none | $j_2=n(1-2AI_2^2)/4$ | M23's $F_4=D_4=0$ | `3a5e47e5`; shear value: [§3.6](#36-quadratic-first-transport-with-shear-the-surface-sigma) |
| $\Gamma_1$ | 1 | quadratic pair $V=n(1-2AI_2^2)/4\ne0$ | $0$ by (R4) | $F=D_1=0$ | `cba99382` |
| $\Gamma_3$ | 2 | cubic pair, index one, $b_C\ne0$ | $j_2=\omega(H\omega^2-1)/2\ne0$ | $F_s=G_s=0$ | here, [§3.3](#33-cubic-first-transport-with-shear-on-the-conic); needs (K) |

and at that point the principal normal lines at two successive curvature extrema **meet at an angle in $\pi\mathbb Q$**
(or coincide). On each curve the meeting points are discrete; whether any meeting angle is rational is not decided
(`b99627ae`, M185). Embeddedness at such points is not decided either.

Everything else that moves fails to close: X31's $a=2$ point ($\Gamma_3$ at $b_C=0$, `3a5e47e5`), X158's point
($\Gamma_3$ at $j_2=0$, `ad58b373`), the two $\lambda=4/3$ points with shear ([§3.3](#33-cubic-first-transport-with-shear-on-the-conic), numerical), the four geometries
at $p_\psi(0)=0$ (`4211353a`).

**(K), the open hypothesis.** *With a cubic first pair, $j_2\ne0$ and $p_\psi(0)\ne0$, the leading data of a moving
arc lie on a conic.* For $j_2=0$ this is X158 Lemma L (`ad58b373`). For $j_2\ne0$ it is not proved; see
[§3.5](#35-the-reduction-to-the-conic-with-shear). Without (K), case (b) may contain further cubic-first geometries.

**Stratum by stratum.**

| Stratum | Conclusion | Proof |
|---|---|---|
| circular axis, any $w_0$ | (a) | [§3.1](#31-the-jet-over-a-circle-w_0ne0), [§3.2](#32-the-jet-over-a-circle-w_00), here |
| $w_0=0$ | axis is a circle | `365e972e` (X166 §5); stated there for fields, see [§6](#6-what-failed-or-is-unfinished) |
| $w_0\ne0$, $p_\psi(0)=0$ | circle | `4211353a`; uses (R4), (R5$_0$) for $j_2=0$ with transport |
| $mw_0\notin\mathbb Z$, $m\le3$ | circle | `365e972e` §3 |
| no transport, any shear | $\Gamma_0$, or the $a=2$ point (no closure) | `3a5e47e5` |
| first pair | impossible | degree-3 radial equation gives $j_2=0$ (inside P5), then `cba99382` |
| quadratic first | $\Gamma_1$ | (R4) gives $j_2=0$, then `cba99382` |
| cubic first, $j_2=0$ | one point, no closure | `ad58b373` |
| cubic first, $j_2\ne0$ | $\Gamma_3$, two $\lambda=4/3$ points (no closure) | here, on the conic; **(K)** |
| constant curvature on an arc | $k,\tau,\sigma$ constant | `121e6f10`; with a cubic pair X158 T §2 (its inputs do not see $j_2$: [cubic_shear.txt](brief/cubic_shear.txt)) |
| closure on $\Gamma_0,\Gamma_1,\Gamma_3$ | lines meet at an angle in $\pi\mathbb Q$ | X151 [periodic.md](../X151/periodic.md); residue `b99627ae` |

**Proposition 2 (literal jets).** Drop (R4). On the matched conic ($\lambda=1$) with a quadratic pair
$c+id=V\,i\,(K-A+iK\sigma)$ and shear, the P5 rows hold iff

```math
F_q:=(A^2-1)\big[4y^2v^2(3Av^2+A-2v)+2y(4v^2-1)\big]-3A+8v=0,\qquad V+j_2=\tfrac n4(1-2AI_2^2),
```

with $y=n^2$, $v=I_2/n$, and $j_2$ the rational function of $(A,v,n)$ in [sigma_scan.txt](sigma_scan.txt) (pivot
$48A^2(3AI_2^2-1)$). This surface $\Sigma$ has closed embedded non-circular members. So **literal P5 does not force
axisymmetry on a closed axis**. (Exact for the rows; numerical for closure.)

On conics $\Sigma$ is all of it. By M277's Theorem F ([pairs.md](../M277/pairs.md), exact, a parallel lane's CLAIM) a
pair of degree at most two passes literal third order on a conic only in four cases. Second pair at $\omega=n$:
this is $\Sigma$'s family. Second pair at $\omega=-n$: fails level 4 for every pair and shear, since
$C_{42}[4,0]=\tfrac{48}5\omega^3$, $C_{43}[3,1]=-\tfrac{16}5\omega^2$ (exact,
[quad_shear_m1.py](quad_shear_m1.py) → [quad_shear_m1.txt](quad_shear_m1.txt)). First pair at $\omega=\pm n/2$: the
degree-3 radial equation is inside P5 and gives $j_2=0$, then `cba99382`. Off the conics the reduction of
quadratic-first transport with shear is not proved.

## 3. Proofs and evidence

### 3.1 The jet over a circle, $w_0\ne0$

Let $k$ be constant and $\tau=0$.

1. *The tilt is constant.* Riccati is $Dx=x^2+c_0$ with $x=-n\sigma$ and
   $c_0=n^2(1-K^{-2})+2n(n/K-I_2)/K$ constant. A periodic solution of an autonomous scalar equation is constant.
   Then Riccati is the relation $2I_2=n(k^{-2}+k^2(1+\sigma^2))$ of Theorem 1(a).
2. *No pair survives.* All particular rows are now constants. The pairs enter their first rows linearly, with
   coefficients that do not contain $j_2$ (exact, X162's engine on constant data with free shear:
   [circle_pairs.py](circle_pairs.py) → [circle_pairs.txt](circle_pairs.txt)):
   - $Q_2=Q_2^{\rm part}+\tfrac23(pa+nb)$ and $pa+nb=\Re\big((p-in)(a_0+ib_0)e^{inl}\big)$ is constant only if the
     pair vanishes, since $n\ne0$;
   - then $C_{32}=C_{32}^{\rm part}-d/2$ with $c+id\propto e^{2inl}$: zero;
   - then $5C_{43}=5C_{43}^{\rm part}+3c_3-a_3$ with frequencies $3n$ and $n$: both zero.
3. *The shape is constant.* With $\beta$ particular, the recurrence of [X162 §3](../X162/disk.md) solves the tangent,
   normal and binormal parts of $X_m$ algebraically from lower data (pivots $m,-2k,1/k$) and $f_m$ from $c_1=0$
   (pivot $-(m-1)mnk/(m+1)$). Constant input gives constant output, by induction on $m\le4$.

So $X(u,v,l+s)=\rho_sX(u,v,l)$ for the rotation $\rho_s$ of the circle: the jet is axisymmetric. $N=0$ as in
[X166 §1](../X166/core.md#1-disk-and-leading-geometry). Level: proof (short), using the ACCEPTED recurrence; the
increments of step 2 are exact. No use of (R4): a first pair is removed by $Q_2$, which contains no shear.

### 3.2 The jet over a circle, $w_0=0$

[circle0.py](circle0.py) → [circle0.txt](circle0.txt) rewrites X162's Cartesian recurrence with no division by $n$:
$\sigma$ is a variable, $\omega=j_2q$, $\beta_1,\beta_2,\beta_3$ and $f_2,f_3,f_4$ are free functions of $l$. Exact.

1. Degree-1 curl pairing: $k^2D\sigma=2I_2$. Periodicity gives $I_2=0$ and $\sigma$ constant.
2. Radial equation. Degree 1: $D\beta_1=-2\,\mathrm{pp}\,u$, so $\mathrm{pp}=0$ and $\beta_1$ is constant. Degree 2:
   $D\beta_2=0$. Degree 3: $D\beta_3=-q\,(j_2R\beta_1+2\,\mathrm{pp2}\,u)$, so $\beta_3$ is constant and
   $j_2\beta_{1,u}=0$, $j_2\beta_{1,v}=-2\,\mathrm{pp2}$.
3. Terminal polynomials $\sum_ic_i^{(m)}u^{m-1-i}v^i$, $m=2,3,4$: $c_0^{(m)}=\frac{mk}{m+1}Df_m+(\text{no }f_m)$, and
   $c_i^{(m)}$, $i\ge1$, contain neither $f_m$ nor $Df_m$. All other shape parts are solved algebraically.
4. Induction: if everything below is constant, $Df_m$ is a constant, hence zero. So the whole jet is constant in the
   Frenet frame: axisymmetric.
5. The constants. $m=2$: $c_1=-\beta_{1,u}/3$, $c_0=\tfrac{2k}3Df_2+\beta_{1,v}/3+2I_2$. So $\beta_1=0$, and then
   $\mathrm{pp2}=0$ by step 2. $m=3$: $c_0+c_2$ gives $2I_4=j_2\big(k^{-2}+k^2(1+\sigma^2)\big)$; $c_1,c_2$ solve
   $\beta_2$. $m=4$: four equations solve the four coefficients of $\beta_3$ (pivots $1/5,-3/5,3/5,-1/5$).

The freedom of the flux label at closed lines is visible as the free constants $f_2,f_3,f_4$: at $n=0$ the equation
$c_1^{(m)}=0$ no longer fixes $f_m$. It is a freedom inside axisymmetry. The brief's linear vacuum test
([zero_transform_orders.txt](brief/zero_transform_orders.txt)) agrees.

Input from outside: that $w_0=0$ forces a circle (`365e972e`).

### 3.3 Cubic-first transport with shear on the conic

Engine: X87's recurrence on X158's conic ring, with `Sources(r, dict(j4=0))` so that $j_2$ stays free
([conic_shear.py](conic_shear.py)). Pivots are checked by multiplication. Exact.

**Which ratios.** On a conic the particular $C_{43}$ is a polynomial of degree $\le4$ in $k$ with period
$\pi/|\omega|$. A pair of index $h$ is $(a_C+ib_C)Z^{h\lambda/2}$, $Z=K-A+iK\sigma$, so $h\lambda/2\in\{1,2\}$:

| $(\lambda,h)$ | Result | File |
|---|---|---|
| $(2,1)$ | the curve $\Gamma_3$ below; an added index-three pair vanishes ($C_{43}[6,0]$, $C_{42}[6,0]$) | [conic_solve.py](conic_solve.py), [curve.txt](curve.txt) |
| $(4/3,3)$ | $b_{3C}=4\omega^3/243$ forced; exactly two real points | [conic_solve43.txt](conic_solve43.txt), [res43.py](res43.py) |
| $(4,1)$ | impossible: $b_C=36\omega^3=12\omega^3=-252\omega^3/11$ | `conic_shear.py 4 1` |
| $(2/3,3)$ | impossible: $C_{42}[4,0]=16\omega^3/135\ne0$ | `conic_shear.py 2/3 3` |

The last two do not involve $j_2$.

**$\Gamma_3$.** Write $W=\omega$, $y=W^2$, $I_2=W(v+A)$, $n=2W$, $H=Av^2+5A+6v$. After X158's eight lower pivots:

```math
Q_2[-2,0]=-\tfrac{16}3W\Big(j_2-\tfrac W2(HW^2-1)\Big).
```

At $j_2=0$ this was the constraint $W^2H=1$. Now it solves $j_2$, and $W$ is free. The cubic pivots give $a_C=0$,
and every remaining Laurent coefficient is a multiple of

```math
F_s=(A^2-1)\big[12(v^2+1)(3Av^2+11A-2v)\,y^2+4(5v^2-22)\,y\big]-(3A-8v),
```

except $Q_4[-2,0]=G_s$ (cubic in $y$, 46 terms, [curve.txt](curve.txt)). So $\Gamma_3=\{F_s=G_s=0\}$, a curve.

*Agreement with third order.* A cubic-first jet is particular through level 3, so its conic must lie on X31's
third-order hypersurface $H(n,\omega,A,J)=0$ (`1c5c866f`; M277 [components.md](../M277/components.md), entry `x31`).
Indeed, exactly ([x31_match.py](x31_match.py) → [x31_match.txt](x31_match.txt)), with $\omega=W$, $J=Wv$:

```math
Q_3[-2,0]=\frac{W}{3A}\,H(2W,W,A,Wv)\quad(\lambda=2),\qquad
Q_3[-2,0]=\frac{2W}{15A}\,H(\tfrac43W,W,A,Wv)\quad(\lambda=\tfrac43).
```

So $F_s=H/W$ at $\omega=n/2$: $\Gamma_3$ is the curve cut out of X31's third-order surface at $\omega=n/2$ by the one
fourth-order equation $G_s=0$, the pair and the shear being solved.

$\operatorname{Res}_y(F_s,G_s)=A^2(A^2-1)^2(v^2+1)\,P(A,v)$ with $P$ irreducible over $\mathbb Q$ of bidegree $(7,13)$.

Real points with $A>1$, $W>0$ (numerical continuation, [closure_scan2.txt](closure_scan2.txt)): two components.
- $\alpha$: from $A\to1$ ($v\approx0.371$, $W\approx1.13$) to $A\to\infty$ ($v\to-0.95$, $W\sim A^{-1/2}$). $b_C>0$, $j_2>0$.
  $p_\psi(0)$ changes sign at $A\approx1.610$.
- $\beta$: from $A\to\infty$ ($v\to0.95$) down to a fold at $A\approx1.0876$ and back to $A\to\infty$ ($v\approx0.26A$,
  $W\to0$). On it:
  - $j_2=0$ at $(A,v,W)\approx(2.05147,1.17004,0.22313)$: X158's point (boxes of [sharpness.md](../X158/sharpness.md));
  - $b_C=0$ at $(1.10478,0.46401,0.15037)$: X31's $a=2$ point ($A=1.1047775\ldots$, $J/\omega=0.4640089\ldots$,
    $\omega^2=0.0226128\ldots$, [X31](../X31/fourth_complete_theorem.md)), where $j_2=-0.0606$;
  - $p_\psi(0)=0$ at $A\approx1.1074$.

**Second engine.** [cross_check.py](cross_check.py) → [cross_check.txt](cross_check.txt): X162's Cartesian rows with
free shear and the cubic kernel, evaluated with 50 digits on the explicit conic data at three points of $\Gamma_3$
($j_2=0.42,\ 0.12,\ -0.016$). All six residuals are below $10^{-45}$.

**The two $\lambda=4/3$ points.** $n=4W/3$, $I_2=W(v+A/3)$. $(A,v,W^2)=(1.00008024386,\ 0.372188491660,\
6.82590857371)$ with $j_2=1.79703$, and $(2.09728605032,\ 0.792792474799,\ 0.0828398728826)$ with $j_2=0.036114$.
They are the real roots $A>1$ of a degree-58 factor of the iterated resultant; the other real roots do not solve all
three equations. Level: exact elimination, numerical root selection (30 digits). Second engine
([cross_check_43.py](cross_check_43.py) → [cross_check_43.txt](cross_check_43.txt)): at both points, polished to 50
digits, all nine remaining engine-1 equations vanish ($<10^{-45}$) and X162's six raw rows vanish (relative
$<10^{-49}$). There $b_{3C}=0.2936$ and $0.000392$.

### 3.4 Closure

For every conic $\tau=\omega(v-1/K)$, so the frame system (1) of [X158 sharpness.md](../X158/sharpness.md) applies
unchanged. $k,\tau$ are even and $\sigma$ odd about each extremum, so one period acts by two half turns about the
extremal principal normals (X151 [periodic.md](../X151/periodic.md)). Closure after some repeats iff these lines meet
at an angle in $\pi\mathbb Q$ or coincide. Let $z$ be the triple product of the two normals with the scaled
displacement. The pair has the period of the conic, so $w_0=\lambda m/2$ after $m$ periods and the resonance
condition holds by itself.

- $\Gamma_3$ ([closure_scan2.txt](closure_scan2.txt), RK4, float64, $A\le14$). $z$ is not identically zero on either
  component and changes sign:
  - on $\alpha$ 12 times, at $A\approx1.2812,\ 2.3538,\ 3.5347,\ 4.7061,\dots,13.8775$, with meeting angles
    $/\pi\approx0.788,\ 0.281,\ 0.679,\ 0.344,\dots$;
  - on the first half of $\beta$ at $A\approx1.7850,\ 3.0513,\ 4.3547,\dots$ (angles $/\pi\approx0.768,\ 0.325,\ 0.650$);
  - on the second half of $\beta$ ($W<0.18$) about 160 times, with nearly parallel lines. Accuracy there is lower.
  So the meeting set is discrete and looks infinite, as on $\Gamma_0,\Gamma_1$. X158's point has $z=0.0855\ne0$ and
  X31's point $z\approx0.137$: neither is a meeting point, as known.
- $\lambda=4/3$ points ([points43.py](points43.py)): $z=-1.2269$ and $-0.2401$, stable under refinement. Skew lines.

Level: numerical. No meeting point is certified by intervals.

### 3.5 The reduction to the conic with shear

X158 gets the conic from Theorem A (algebraicity) and Lemma L (places). Both are written at $j_2=0$. I reran X158's
own checker with $j_2=Hn$ symbolic ([audit_log.py](audit_log.py), [audit_lift.py](audit_lift.py); exact).

| Step of X158 Lemma L | With shear |
|---|---|
| §3 leading logarithmic faces (3), (4) | unchanged: the leading values of $Q,C,M,N,A'$ do not contain $j_2$ |
| §4 ratio $-3/4$, divergent spin, (5) | unchanged: indicial determinant and $A'_1+3JN_1=93n^3/320$ |
| §4 ratio $-1$, divergent spin, (6) | **changed**: $C_1=\frac{n^2}{8t}(-4H+4Pt^4-P-2t^4+t^2+1)$, $N_1-\frac{12Jnt}5C_1=-\frac{2i}5Hn^3$ |
| §4 ratios $-2/3,-7/16$; §5 comparison with the profile table (2) | not audited; the table shifts by $-H/5$, $H/3$ (X151 level5.md) |
| Theorem A | not audited (X153 keeps $j_2$; X158's extension was not rerun) |

Reading of the changed line. With $H\ne0$, a divergent-spin place of ratio $-1$ needs $N_1\ne0$:
- the first harmonic alone is now excluded there (it starts at order three), without X151's global argument;
- a **third harmonic is required** there, with amplitude fixed by $H$. At $j_2=0$ this case was impossible.

So the one configuration that X158's method does not exclude with shear is: third harmonic, divergent spin
($\tau\sim t\,k$ at large curvature), ratio $-1$. The natural candidate is X151 J's "quadratic in a sinusoid"
([spin.md (J4)](../X151/spin.md#a-quadratic-in-a-sinusoid)), on which pairs of index one and three are polynomial.

**The sinusoid is empty at third order (exact).** In a parametrization without inverse polynomials
($t=T/e$, $\zeta=Z/e$, $e=1-c^2=1/v$, $M=me$):

```math
K=\frac{T^2-T-M}{Mc},\qquad Z^2=(1-c^2)(T+M)-T^2,\qquad DT=-nZ,\quad DZ=n\big(T-\tfrac{1-c^2}2\big),\qquad
x=-n\sigma=\frac{n(T-1)Z}{T^2-T-M},
```

and $\tau$ from Riccati with $I_2$ free. Then $f=K(1+\sigma^2)+1/K$ is affine in $T$ and $\tau\sim k$ at large
curvature (checked by the engine): this is (J4) with ratio $-1$.

1. [sinusoid.py](sinusoid.py): X87's recurrence on this ring, shear free. Level 2 gives 9 coefficient equations,
   level 3 gives 42 more. The cubic pairs do not enter these levels.
2. [sinusoid_solve.py](sinusoid_solve.py) → [sinusoid_solve_3.txt](sinusoid_solve_3.txt): $b_{11}=0$, $c_{21}=c_{03}$,
   and $b_{20},b_{02},\mathrm{pp},c_{30},c_{12},I_4,j_2$ are solved with pivots that are monomials in $c,M,n$. Left over:
   two level-2 polynomials $G_1,G_2$ and four level-3 polynomials in $(c,M,n,I_2)$. Ten further level-3 equations are
   multiples of $G_2$.
3. [sinusoid_p4.py](sinusoid_p4.py) → [sinusoid_p4.txt](sinusoid_p4.txt): with $N=n^2$, $\rho=I_2/n$ one has
   $G_i=Nq_i(\rho)+k_i$ and $k_2=16M^2c^3\ne0$. So $N=-k_2/q_2$ and $E_0=q_1k_2-q_2k_1$ is quadratic in $\rho$.
   Eliminating $\rho$ from the four level-3 polynomials gives four irreducible $S_i(c,M)$ of bidegrees
   $(32,10),(34,13),(32,10),(28,8)$.
4. [sinusoid_p4_gcd.py](sinusoid_p4_gcd.py) → [sinusoid_p4_gcd.txt](sinusoid_p4_gcd.txt) (FLINT, over $\mathbb Z$):
   $\gcd_c$ of the three resultants $\operatorname{Res}_M(S_4,S_i)$ is
   $c^{58}(c^2-1)^{104}(c^2+3)^2(7c^2+9)^4$.

So a solution needs $c\in\{0,\pm1\}$ or $c^2\in\{-3,-9/7\}$. None has a real moving arc:
- $c=0$ is not in the family; $c=\pm1$ gives $f=\mp2$ constant, and $f=K(1+\sigma^2)+1/K\ge2$ with equality only
  at $K=1$, $\sigma=0$: no motion;
- on a real moving arc $f$ is real and not constant, $T-1=(f+c+1/c)/\alpha$ with $\alpha=(1-c^2)/(cM)$, and $K$ is a
  real quadratic in $f$ with leading coefficient $1/(\alpha(1-c^2))$ and next coefficient
  $(\alpha+2(c+1/c))/(\alpha(1-c^2))$. For $c^2$ real this makes $\alpha$ and $c+1/c$ real; for $c^2<0$ that
  forces $c^2=-1$.

**Proposition 3.** *No real moving arc of the sinusoid family (J4) satisfies Riccati and $Q_2=C_{32}=Q_3=0$, whatever
the profile constants and the shear.* In particular no cubic-first jet lives on it. (This also rejects the sinusoid
in X151 J without its order-one profile formulas.)

Second engine: [cross_check_sinusoid.py](cross_check_sinusoid.py) → [cross_check_sinusoid.txt](cross_check_sinusoid.txt).
At a real point of $\{G_1=G_2=0\}$ ($c=3$, $M=1/2$) X162's Cartesian rows give $Q_2=0$ to $10^{-47}$, and $C_{32}$,
$Q_3$ agree with engine 1 to $10^{-44}$ at three arclengths and are of size $10^3$–$10^4$.

**What is still missing for (K).** X158 L §4 puts a ratio $-1$ divergent-spin arc on the sinusoid through X151's
compact-curve argument (J1)–(J4). With shear and a third harmonic three steps of that argument are not available:
1. the exclusion of the fractional exponent $3/2$ (X151 uses $N$ through order $5/2$; the third harmonic now enters
   $N$ from order one, with amplitude fixed by $H$);
2. "all infinities have the same type": the comparison uses the profile table at $H=0$;
3. X158 L §5 (no ordinary pole beside a bounded logarithmic pole) uses the same table.

If these three transfer, Proposition 3 closes the divergent case and (K) holds.

Two remarks that locate the open case.
- X151's local equations at a ratio $-1$ divergent-spin place already carry $H$
  ([spin.md, "Local restrictions"](../X151/spin.md#local-restrictions)): order one of $C$ gives
  $4H=(2g+1)(2Pg-P-g+1)$ and order one of $N$ gives $0=(2g+1)(2Pg-P-g+1)$ on the particular branch. A first harmonic
  does not reach order one, so **with shear such a place needs a third harmonic**; then the $N$ equation fixes its
  amplitude instead. The open configuration is therefore exactly: $(a_3,b_3)$ of index three active, $j_2\ne0$, and
  at least one logarithmic place with $T/k\to t\ne0$ and ratio $-1$.
- The place is consistent at order one. On a solution $N=(a_1-3a_3)/5$ and $DN=nA'$, so the dominant third
  harmonic cancels in $A'+3JN$ and the particular series must have $(A'+3JN)_1=0$. This is the test that excludes
  ratio $-3/4$ (X158 (5)). At ratio $-1$ it holds identically once $C_1=0$: $A'_1=-3JN_1$, $N_1=-\tfrac{2i}5Hn^3$
  (exact, [audit_lift2.py](audit_lift2.py) → [audit_lift2.txt](audit_lift2.txt)). So no order-one obstruction
  exists; at order two the resonant coefficient $\mathcal X_2$ and new profile constants enter, and a local
  contradiction is not to be expected without the global argument.
- For a closed axis (K) would follow from M277's statement (*) "every real periodic third-order solution with moving
  curvature on the particular branch is a conic" ([M277 classification.md §5](../M277/classification.md)), because
  the cubic pairs do not enter levels 2 and 3. (*) is unproved as well.

### 3.6 Quadratic-first transport with shear: the surface $\Sigma$

[quad_shear.py](quad_shear.py) → [quad_shear.txt](quad_shear.txt). Same engine, $\lambda=1$, pair
$(a_{2C}+ib_{2C})Z$ in $\beta_2$, $j_2$ free, P5 rows only. Exact.

- $a_{2C}=0$ and $b_{2C}=V=\tfrac n4(1-2AI_2^2)-j_2$. At $j_2=0$ this is `cba99382`'s forced amplitude. Shear trades
  against the pair, as in [X166 §4](../X166/core.md#4-eliminating-the-last-shear-coefficient-on-the-matched-geometry)
  one order higher.
- $C_{42}[0,0]$ is linear in $j_2$ with coefficient $\propto A^2(3AI_2^2-1)$ and solves it.
- $Q_4[-4,0]$ and $Q_4[-2,0]$ are multiples of $F_q$. Nothing else remains.
- Consistency with the graph: setting $j_2=0$ gives $F=D_1=0$; setting $V=0$ shifts the second equation by
  $12A^2(2AI_2^2-1)(3AI_2^2-1)$, which is exactly `cba99382`'s relation between $D_1$ and $D_0$.

**Closure on $\Sigma$** ([sigma_scan.py](sigma_scan.py) → [sigma_scan.txt](sigma_scan.txt), numerical). On a grid of
27106 points of $\Sigma$ the separation $z$ changes sign in 2767 cells; the meeting angle on them covers
$(0.003,0.974)\,\pi$. One branch of the meeting curve runs through $A\in(1.42,2.08)$, $v\approx0.5$; on it $V$ changes
sign between $A=1.54$ and $1.60$, which is M185's meeting point on $\Gamma_0$ ($1.569<A<1.570$).

**A closed example** ([sigma_closed.py](sigma_closed.py) → [sigma_closed_2_3.txt](sigma_closed_2_3.txt)): Newton on
$z=0$, angle $=2\pi/3$:

| | |
|---|---|
| $A$, $v=I_2/n$, $n=\omega$ | $1.920607394135139$, $0.472017231296819$, $0.813577692533716$ |
| $j_2$, $V$, $p_\psi(0)$, $p_{\psi\psi}$-coefficient pp2 | $0.8036056501$, $-0.7154295112$, $0.2516890467$, $0.3051253214$ |
| periods, length, $w_0$ | 3, $11.5843613$, $3/2$ |
| closure defect, Frenet frame defect | $1\cdot10^{-11}$, $2\cdot10^{-11}$ ([frenet_check.py](frenet_check.py), plain Frenet RK4, two step sizes) |
| the same in 40-digit arithmetic | residual of the two closure equations $2\cdot10^{-41}$; closure defect $1.6\cdot10^{-40}$; Jacobian determinant $-0.6156$, singular values $6.27,\ 0.098$ ([sigma_closed_hp.txt](sigma_closed_hp.txt)) |
| curvature range | $[0.530,\ 1.887]$ |
| least distance between non-neighbouring points | $0.153$ (diameter $2.43$): embedded |
| strength profile | $b_{11}=c_{21}=e_{31}=e_{13}=0$ (stellarator symmetric), rest in [cross_check_sigma.txt](cross_check_sigma.txt) |

[sigma_closed_hp.py](sigma_closed_hp.py) repeats the Newton iteration with mpmath's Taylor integrator: quadratic
convergence to $A=1.920607394135041561166478321688787$, $v=0.4720172312968257813072123537077473$,
$n=0.8135776925337082721107413930689633$. The root is nondegenerate, so it persists under small errors: this is
strong numerical evidence, not an interval proof. Embeddedness: arcs shorter than $\pi/k_{\max}=1.66$ cannot meet
themselves, and sampled points further apart than $L/40=0.29$ stay $0.153$ apart (sample spacing $0.016$).

[cross_check_sigma.py](cross_check_sigma.py): X162's Cartesian engine with free shear and the quadratic kernel; the
six raw rows vanish at this point to 50 digits ($<10^{-48}$) at three arclengths.

The same file prints the obstruction to (R4): the resonant source of the degree-4 radial equation has amplitude
$2j_2|V|\sqrt{A^2-1}=1.885\ne0$. No $\beta_4$ exists. This jet is fourth-order QS in the literal sense and is not
the truncation of any fifth-order equilibrium jet.

### 3.7 Sufficiency

The recurrence solves $[E]_m$, the longitudinal equation and the determinant with nonzero pivots, and $c_1=0$ for
$f_m$ (pivot $\propto n$). The engines assert these after solving. What remains of the angular equation is the
terminal polynomial, i.e. the rows. So for $n\ne0$: Riccati and the six rows hold identically in $l$ **iff** the jet
exists, and the engine's reconstruction is the jet. On $\Gamma_3$, the $\lambda=4/3$ points and $\Sigma$ the rows
vanish identically (all Laurent coefficients), so each datum extends to a whole literal fourth-order jet. For
$\Gamma_0,\Gamma_1$ this is in `3a5e47e5`, `cba99382`. At $n=0$ the same holds with $f_m$ free
([§3.2](#32-the-jet-over-a-circle-w_00)).

## 4. Evidence table

| Result | Level | File |
|---|---|---|
| Circle fibre, $w_0\ne0$ | proof; pair increments exact | §3.1, [circle_pairs.txt](circle_pairs.txt) |
| Circle fibre, $w_0=0$: structure and constants | exact | [circle0.txt](circle0.txt) |
| $\Gamma_3$: pivots, $F_s$, $G_s$, resultant | exact | [curve.txt](curve.txt) |
| $\Gamma_3$ in a second engine | numerical, 50 digits, 3 points | [cross_check.txt](cross_check.txt) |
| $\Gamma_3\ni$ X158's and X31's points | numerical, 5–6 digits | [closure_scan2.txt](closure_scan2.txt) |
| $\lambda=4/3$: two points | exact elimination, numerical roots | [conic_solve43.txt](conic_solve43.txt), `res43.py` |
| $\lambda=4/3$ points in a second engine | numerical, 50 digits | [cross_check_43.txt](cross_check_43.txt) |
| Level-3 constraint $=$ X31's $H$ at $\lambda=2,4/3$ | exact | [x31_match.txt](x31_match.txt) |
| $\lambda=4$, $2/3$ impossible | exact | `conic_shear.py` |
| Meeting points on $\Gamma_3$; none at the $4/3$ points | numerical (RK4) | [closure_scan2.txt](closure_scan2.txt), `points43.py` |
| X158 L with shear: which faces change; order-one consistency of the open place | exact | `audit_log.py`, `audit_lift.py`, [audit_lift2.txt](audit_lift2.txt) |
| Sinusoid (J4): no third-order solution on a real arc | exact | [sinusoid_solve_3.txt](sinusoid_solve_3.txt), [sinusoid_p4.txt](sinusoid_p4.txt), [sinusoid_p4_gcd.txt](sinusoid_p4_gcd.txt) |
| Sinusoid rows in a second engine | numerical, 50 digits | [cross_check_sinusoid.txt](cross_check_sinusoid.txt) |
| $\Sigma$: pivots, $F_q$, $V+j_2$ | exact | [quad_shear.txt](quad_shear.txt), [sigma_scan.txt](sigma_scan.txt) |
| No literal jet with a second pair at $\omega=-n$ | exact | [quad_shear_m1.txt](quad_shear_m1.txt) |
| Closed embedded example on $\Sigma$ | numerical ($10^{-40}$, nondegenerate root) | [sigma_closed_2_3.txt](sigma_closed_2_3.txt), [sigma_closed_hp.txt](sigma_closed_hp.txt) |
| Its rows in a second engine | numerical, 50 digits | [cross_check_sigma.txt](cross_check_sigma.txt) |

Reproduce, from the repository root (each a few seconds to two minutes; `closure_scan2.py` ten minutes):

~~~sh
export SW_MEM_GB=2
for f in circle0 circle_pairs curve cross_check x31_match res43 points43 cross_check_43 audit_log audit_lift audit_lift2 quad_shear quad_shear_m1 sigma_scan closure_scan2
do swarm/sw run M278 swarm/M278/$f.py || exit 3; done
swarm/sw run M278 swarm/M278/conic_shear.py 4 1
swarm/sw run M278 swarm/M278/conic_shear.py 2/3 3
swarm/sw run M278 swarm/M278/sigma_closed.py 1.92 0.472 2 3
swarm/sw run M278 swarm/M278/frenet_check.py swarm/M278/sigma_closed_2_3.json
swarm/sw run M278 swarm/M278/sigma_closed_hp.py swarm/M278/sigma_closed_2_3.json
swarm/sw run M278 swarm/M278/sinusoid.py 2,3,4 1 3
swarm/sw run M278 swarm/M278/sinusoid_solve.py swarm/M278/sinusoid_eqs_2,3,4_13.json 3
swarm/sw run M278 swarm/M278/sinusoid_p4.py swarm/M278/sinusoid_solved_2,3,4_13.json
swarm/sw run M278 swarm/M278/sinusoid_p4_gcd.py
swarm/sw run M278 swarm/M278/cross_check_sinusoid.py
swarm/sw run M278 swarm/M278/cross_check_sigma.py swarm/M278/sigma_closed_2_3.json
~~~

(`res43.py` reads `conic_solve43.txt`; the sinusoid scripts read each other's JSON in the order given.)

## 5. What this says about the structure (heuristic unless marked)

- **Shear and a transported pair are one degree of freedom, two degrees apart.** A pair of degree $j$ and $j_2$ meet
  in the radial equation at degree $j+2$. An order-$d$ jet sees that equation only for $j\le d-3$. For $j=d-2$ the
  pair and the shear coexist and add one parameter. At $d=4$: $\Sigma$ (surface, $j=2$). For $j=d-1$ the coupling
  needs a non-symmetric $b_{d+1}$, so nothing forbids it at order $d$: $\Gamma_3$ (curve, $j=3$).
- **$\Gamma_0$ and $\Gamma_1$ are two sections of one surface**, by the exact relation $V+j_2=\frac n4(1-2AI_2^2)$
  (exact). Likewise X31's point and X158's point are two points of one curve $\Gamma_3$ (exact rows, numerical
  identification).
- **Each fourth-order stratum is a third-order family cut by fourth-order equations.** $\Gamma_3$ and the
  $\lambda=4/3$ points lie on X31's third-order surface $H=0$ at $\omega=n/2$ and $3n/4$ (exact); $\Sigma$ lies in the
  four-parameter third-order family on the matched conic. The cubic pair and the shear are then solved, and one
  ($\Sigma$, $\Gamma_3$) or three ($\lambda=4/3$) fourth-order equations remain.
- Every moving fourth-order geometry found so far is a conic: an ellipse of constant shape $A$ turning at the rate
  $\omega=n/\lambda$ against the Frenet frame, $\lambda\in\{1,2,4/3\}$.
- For the main goal nothing changes: exact fields are rigid (`9bf982ee`), and (R4) holds for any actual field.

## 6. What failed or is unfinished

- **(K) is not proved.** Scope: cubic-first, $j_2\ne0$, $p_\psi(0)\ne0$. Shown: on the conic ansatz the list is
  complete; X158 L §3 and the $-3/4$ part of §4 survive; the local ratio $-1$ exclusion fails; the sinusoid itself is
  empty (Proposition 3). Not shown: the three transfer steps listed at the end of
  [§3.5](#35-the-reduction-to-the-conic-with-shear). Until then case (b) of Theorem 1 may miss cubic-first
  geometries with a third harmonic and shear.
- **Quadratic-first with shear off the conics** (literal jets only): no reduction to a conic is proved. On conics
  $\Sigma$ is complete (Proposition 2).
- **$w_0=0$ forces a circle** is taken from `365e972e`, proved for fields with $E=o(r^3)$. Its proof (X156's two
  moments) uses finite-order inputs, so the jet version is plausible, but I did not re-derive it for jets.
- **Constant-curvature arcs with a cubic pair and shear**: X158 T §2 through X85. X85 is stated "for all profile
  constants" and its engine keeps $j_2$ free (`swarm/X85/cc_jets.py`); the pair increments contain no shear
  ([cubic_shear.txt](brief/cubic_shear.txt)). So this step transfers; I did not rerun X85.
- **X158 L §4, ratios $-2/3$ and $-7/16$ with shear**: their exclusion uses indicial minors of the leading faces of
  $Q,C,M$, which contain no $j_2$ (audit above). Not rerun.
- No interval certificate for any meeting point or for the closed example on $\Sigma$ (40 digits and a nondegenerate
  Jacobian, but no enclosure). Embeddedness is a sampled distance with a margin, not a proof.
- Runs stopped by a limit (not results): the sympy Gröbner basis in `conic_solve43.py` (replaced by `res43.py`);
  `closure_scan.py` at $A>100$, under-resolved (replaced by `closure_scan2.py`).
- No cluster request was made.

## 7. Not pursued; what I would do next

1. **Prove (K)**: the three transfer steps of §3.5. Step 1 is one indicial computation in X158's `logarithmic.py`
   with the third-harmonic term of $N$ added (its amplitude is $-2iHn^3/5$ at order one). Steps 2, 3 need the profile
   table with $H$ (X151 [level5.md](../X151/level5.md) "Excluding mixtures" has the shifts $-H/5$, $H/3$ for the
   particular branch). A day; referee-heavy.
2. The level-4 equations on the sinusoid are computed (`sinusoid_eqs_2,3,4_13.json`, 103 equations) but not needed.
3. **Decide the convention with the user**, then certify the closed example on $\Sigma$ by interval Taylor
   integration (X158's `closure.py` does this for one point). Half a day.
4. Third order: done by M277 during this run ([pairs.md](../M277/pairs.md), Theorem F).
5. Meeting points on $\Gamma_3$ with intervals, and the $A\to\infty$ asymptotics of the meeting angles (they
   approach $\pi/2$ on $\alpha$).

## 8. On the rules and the brief

- The brief's table and its "precise form" disagree (§1). Neither is wrong; the table is the strict notion.
- `rules/COMMON.md` asks for PID-based kills; a command moved to the background by the harness runs in another
  process namespace and cannot be seen or killed from later commands. Two of my runs ended only at their time limit.
