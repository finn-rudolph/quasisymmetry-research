# M293 result: hypothesis (K) with shear

Lane M293, 20 Dec 2026, 10:33–14:45 EST (Fable 5.2 until 12:19, then Opus 5.5). All levels are **internally
checked** (one engine, X151's rows), so CLAIM until a referee re-derives them. "Exact" means exact arithmetic over
$\mathbb Q$ (Singular, FLINT).

## Most important first

**(K) is not proved, but it is reduced to a short explicit list. All of it is local and computable.** The split is
by the extreme active harmonic $m$.

1. **$m=1$ (first harmonic only): (K) holds with shear,** by transfer arguments (§3.2, §4). There is no new gap.
   - $H\ne0$ kills every divergent place:
     - at $r=-1$: $N_1=-\tfrac{2i}5g^2H/n\ne0$, but the first harmonic starts at order 3;
     - at $-3/4$: this needs $e=4$;
     - at $-2/3$, $-7/16$: exponent count.
   - X151 Theorem P's "Excluding mixtures" already carries $H$, and its inputs do not see the pair.
   - So the data lie on the $\lambda=2$ conic ($\Gamma_3$).
   - What this rests on, as before: X158 L §§1–3, Theorem A (read, not rerun with shear), X85, X151 Theorem P.
2. **$m=3$ (third harmonic active).**
   - **(a) The configuration M278 left open is locally impossible for real $g$.** That configuration is a
     logarithmic place with $r=-1$, divergent spin and shear.
     - The three pair identities of X158 (2), imposed as exact constraints on the formal series, leave no solution.
     - Six equations at order 6 suffice: $M_3,M_4,M_5,B_5,M_6,B_6$.
     - Exact unit ideals over $\mathbb Q$ (§2):
       - 13 rational $g$;
       - the brief's fractional branch $z^{3/2}$ at $g=-1/4$;
       - the exceptional $g=-1,-1/7,-1/13,-1/4$ and $2g^2+21g+2=0$.
     - The other exceptional values give unit ideals mod two or three primes (CLAIM); over $\mathbb Q$ there was no
       answer in 400–1500 s (§2.3). These are $g=-1/6$, $6g^2+115g+10=0$ and $2g^2+61g+5=0$.
     - No global (J1)–(J4) step is needed.
     - With $g$ symbolic: the exact system is in git, and its Gröbner basis is on the cluster (5 jobs). Slices cannot
       rule out isolated special $g$; this run can.
   - **(a′) Non-real $g$ at the same place: every slice tested is excluded, but the family is not** (§2.4,
     [cplx.py](cplx.py)).
     - Exactly, for every non-real $g$: the reality of the profiles at orders 0 and 1 forces $P=g/(2g+1)$, $H=1/4$
       and $d=-9\,\mathrm{Re}\,g-\tfrac12$, and it fixes $W$. The reality system is nonsingular, with determinant
       $b^2|2g+1|^2/4$ ([reality.py](reality.py)).
     - **Corollary (exact): a non-real place needs $j_2=n/4$**, since $H=j_2/n$ is a global constant. It also needs
       $d=3\Delta+1$, with $I_2$ and $b_{20}$ fixed by $(\Delta,b_{11})$: a codimension-4 corner of profile space. For
       every other profile only real $g$ occurs, and then $b_{11}=0$; (a) applies.
     - Order 6 then gives the unit ideal over $\mathbb Q$ at 17 slices $g=a+ib$. Nine of them have real part at a
       special real value: $\pm1/2$, $-1/4$, $-1/6$, $-1$, $0$ or $-1/7$. Mod 32003 and 65521 agree. Order 5, with only $M_4,M_5,B_5$,
       is enough at the six slices tested.
     - Scope: a slice sees only generic $(a,b)$. Special curves in the $(a,b)$-plane are not excluded.
   - **(b) Bounded places.**
     - The only bounded logarithmic places are $r=-3/4$: bounded $r=-1$ would need an $h^{1/2}$ exponent, and
       $r=-1/2$ has $e=6>4$.
     - At $r=-3/4$, $M$ forces $X_{4/3}=0$ when $H\ne0$ (exact).
   - **(c) No ordinary pole lies beside a bounded $r=-3/4$ place: all three types are excluded, exactly over
     $\mathbb Q$** (X158 §5 with $H$; §3.3).
     - Linear tilt, $Y^2=-1/9$ and $Y^2=5/583$: unit ideals with the bounded side through $h^4$ (21 s and 53 s).
     - Fast: $H=-65/48$, and the system is zero-dimensional through $h^4$. Through $h^5$ it is a unit ideal over
       $\mathbb Q$ in two independent conversions: [partner34.py](partner34.py) in 232 s and
       [partner34b.py](partner34b.py) in 1332 s. Mod 32003 and mod 65521 agree.
     - Linear tilt with divergent spin is excluded by X151 Theorem K (read, not rerun).
3. **What remains for (K)** (all for $m=3$, all local):
   - real $g$: the cluster run with $g$ symbolic (isolated special $g$);
   - non-real $g$, only at the shear $j_2=n/4$: $(a,b)$ symbolic (special curves in the $(a,b)$-plane);
   - over-$\mathbb Q$ confirmation for $g=-1/6$ and the fields $6g^2+115g+10$, $2g^2+61g+5$;
   - Theorem A with shear (read, not rerun).

   If these close, then for $m=3$ the only logarithmic places are bounded $r=-3/4$ places with no ordinary pole
   beside them. X158's period argument then puts the data on the $\lambda=4/3$ conic with an index-three pair. These
   are M278's two isolated points, which do not close. That step was read, not rechecked with shear.

## 1. Setting and the constraints

Notation of [X151 spin.md](../X151/spin.md): $z=t/(nk)$, $x=JnX$, $p=JnV$, $T=gU/(nz)$,
$D=-Jn(V-X)z\,d/dz$, $(X_0,V_0,U_0)=(1,0,1)$ at $r=-1$, $W=nI_2$, $H=j_2/n$. The rows $Q,C,M,N,A,B$ are X151's
reduced rows. [probe2.py](probe2.py) checks that X151's scratch polynomials C430, C420, Q40 are identical to X158's
$N,A,B$ (`pole7.build(True)`).

On a cubic-first solution ([X158 theorem.md (1)–(2)](../X158/theorem.md#1-the-change-to-level-five)):

```math
N=\tfrac15(a_1-3a_3)=b_3E_3+b_1E_1+b_1'E_1^{-1}+b_3'E_3^{-1},\quad DE_m=-mJnE_m,\qquad A=DN/n,
```
```math
B=-2Jn\big[(V+2)(b_1E_1-3b_3E_3)+(V-2)(b_1'E_1^{-1}-3b_3'E_3^{-1})\big].
```

- The last identity is $nB+p(3nN+DA)-5n^2A-D^2A=0$ with $p=JnV$.
- In the chart $E_m=z^{-m}\exp(-m\int w\,dz/z)$, where $w=\delta/(1-\delta)$ and $\delta=V-X+1$. Each term is a
  power series in $z$ with coefficients polynomial in the state.
- The amplitudes $b_1,b_1',b_3'$ are unknowns. The leading amplitude is $b_3=N_1=-\tfrac{2i}{5}g^2H/n$, so the
  third harmonic is active at the place iff $H\ne0$.

Engine: [local.py](local.py) (rational $g$), [loc2.py](loc2.py) (rational or number-field $g$, series in
$z^{1/\mathrm{den}}$, resonant coefficients kept as unknowns), [place.py](place.py) and [gelim.py](gelim.py)
($g$ symbolic, canonical denominators in $g$). Order one: $V_1=U_1=P$, $X_1=2$; $Q_1,C_1,M_1$ solve $d,H,b_{20}$:

```math
4H=(2g+1)(2Pg-P-g+1),\qquad d=(g+\tfrac12)P-\tfrac{19g+1}2,\qquad 72b_{20}=\dots
```

This agrees with X151's order-one formulas. Equations with a unit pivot (a function of $g,n$ alone) are solved for
$c_{12},I_4,c_{21},e_{40},e_{31},b_1,e_{22},e_{04},\mathrm{pp2},b_1'$. Every such pivot is a unit off the
exceptional set $\Lambda$ below.

## 2. The local exclusion at ratio $-1$ (real $g$)

### 2.1 Generic $g$

**Slices** (exact, over $\mathbb Q$, unit ideal with the guard $H\ne0$):
- $g=1/3$ (order 7; [elim.py](elim.py));
- $g=-3,-2,-1/3,1/7,1/2,2,5,-5/7,3/11$ ([out/batch_generic.txt](out/batch_generic.txt));
- $g=-29/16$ ([out/batch_exc2.txt](out/batch_exc2.txt));
- $g=1/3,-3,5/7,-2/9$ again from the symbolic equations ([cluster/gb_job.py](cluster/gb_job.py) `--fix`,
  [out/gb_test](out/gb_test)).

Each slice takes 10–30 s. At $g=1/3$ order 5 is not enough and order 6 is
([out/subsets_1_3.txt](out/subsets_1_3.txt)). $g=-1/2$ gives $H\equiv0$.

**Symbolic $g$** ([out/gelim_6_real.txt](out/gelim_6_real.txt), [out/sym_real_6.json](out/sym_real_6.json); 20 min,
3 GB). The inverted $g$-factors through order 6 give the exceptional set

```math
\Lambda:\ g(4g+1)(6g+1)(g+1)(13g+1)(7g+1)(2g^2+21g+2)(6g^2+115g+10)(2g^2+61g+5)=0 .
```

- Structure ([structure.py](structure.py)): $B_5+\tfrac25M_3=-\tfrac2{4095}g(g+1)(7g+1)(13g+1)\,L_1$. Here
  $L_1=(1152g^2+3240g+2088)W+(1896g^3+5550g^2+2031g-507)P-180g^3-455g^2+1136g+667$ is linear in $W$.
- Resultant elimination ([biv.py](biv.py)–[biv4.py](biv4.py)): $W$ by $L_1$, $\rho_3$ by $M_3$, $n^4$ by $M_4$,
  $X_2$ by a 257-term factor $\Phi$. This leaves three polynomials in $(P,g)$, with cores of 1909, 1863 and 2968
  terms ([out/biv3.txt](out/biv3.txt)).
- Their common zeros were not computed. The univariate gcd run was killed at the 12:19 pause.
- On the workstation no Gröbner basis finished with $g$ a variable:
  - Singular mod 32003, 600 s;
  - Singular over $\mathbb Q$, 1200 s;
  - msolve 0.11.0, 480 s.

  Hence the cluster requests ([cluster/README.md](cluster/README.md)):
  - `gb_real_p`: jobs 33844568 and 33844570;
  - `gb_real_q`: job 33844849;
  - `unit_msolve`: jobs 33844572 and 33844573.

  Expected answer $[1]$.

### 2.2 Fractional exponents

$H$ enters the rows one order below the leading face. So at a first non-integer exponent $R$ the linear system is
X151's, which contains no $H$. Its overdetermined minors have the gcd

```math
R(R-4)^2(R-2)(R-1)(2R-3)^2(5R-3)(4R^2-8R+7)
```

([X151 spin.md](../X151/spin.md#local-restrictions)). So at **any** order the only first non-integers are:
- $3/2$, at $g=-1/4$;
- $3/5$, at $g=-1$. X151's obstruction at order $6/5$ uses $Q,C,M$ there, where $H\cdot z^1$ cannot reach.

The branch $3/2$ at $g=-1/4$: series in $z^{1/2}$ through $z^6$, with free coefficients at $z^{3/2}$ (two), $z^2$
and $z^3$. The result is the **unit ideal** ([out/loc2_quarter_den2.txt](out/loc2_quarter_den2.txt)). This contains
the brief's local solution $(P,W,H)=(-5/14,-59/56,25/112)$ of order $5/2$, and the integer branch at $g=-1/4$.

### 2.3 Exceptional $g$

| $g$ | result | file |
|---|---|---|
| $-1/4$ | unit (both branches) | [out/loc2_quarter_den2.txt](out/loc2_quarter_den2.txt) |
| $-1$ | unit (integer branch; $3/5$ excluded as above) | [out/batch_exc2.txt](out/batch_exc2.txt) |
| $-1/7$, $-1/13$ | unit | [out/batch_exc2.txt](out/batch_exc2.txt), [out/batch_exc.txt](out/batch_exc.txt) |
| $-1/6$ | unit mod 65521 and 49157 (order 6), mod 32003 and 65521 (order 7): CLAIM. Over $\mathbb Q$: no answer (order 6, 400 s; order 7, 1500 s) | [out/batch_modp.txt](out/batch_modp.txt), [out/batch_exc2.txt](out/batch_exc2.txt), [out/batch_m16_q7.txt](out/batch_m16_q7.txt) |
| $2g^2+21g+2=0$ | unit over $\mathbb Q$ (876 s); mod 32003, 65521, 49157 | [out/batch_quad.txt](out/batch_quad.txt), [out/batch_modp.txt](out/batch_modp.txt) |
| $6g^2+115g+10=0$ | unit mod 32003, 65521, 49157: CLAIM. Over $\mathbb Q$: no answer (900 s) | [out/batch_quad.txt](out/batch_quad.txt), [out/batch_modp.txt](out/batch_modp.txt) |
| $2g^2+61g+5=0$ | unit mod 32003, 65521, 49157: CLAIM. Over $\mathbb Q$: no answer (900 s) | [out/batch_quad.txt](out/batch_quad.txt), [out/batch_modp.txt](out/batch_modp.txt) |
| $0$ | not a divergent-spin place | |

### 2.4 Non-real $g$ (slices)

The places in question are never real: $x\to Jn$ is imaginary. So $g$ need not be real. X151 obtained
$g\in\mathbb R$ from $P=(g-1)/(2g-1)$, which was forced by $N_1=0$. That equation is gone here: $N_1$ is the
amplitude of the third harmonic.

**Engine** ([cplx.py](cplx.py)): loc2 in complex mode, so $b_{11}$ and $c_{03}$ are free.
- The slice is $(g-a)^2+b^2=0$. Together with $S^2+1=0$ this covers $J=\pm i$ and $g=a\pm ib$.
- Conjugation is $S\to-S$, $g\to2a-g$, $P\leftrightarrow\bar P$. The profile constants, $n$ and $W$ are real.
- Reality is imposed at orders 0 and 1 only:
  - $\Delta$ real gives $b_{11}=-3S(g-a)$, that is $b_{11}=\pm3b$ for $S=\pm i$;
  - $c_{30}$ real solves $c_{03}$;
  - $d,H,b_{20}$ real give three linear equations, solved for $P,\bar P,W$.
- Later profile jets are left without their reality. That is a relaxation, so a unit ideal excludes the slice.

**Reality fixes the order-one data, for every non-real $g$** (exact, sympy: [reality.py](reality.py),
[out/reality.txt](out/reality.txt)). The input is the order-one output of [place.py](place.py) in complex mode, with
$g$ symbolic ([order1_complex.py](order1_complex.py), [out/order1_complex.txt](out/order1_complex.txt)):

```math
d=(g+\tfrac12)P+3Sb_{11}-\tfrac{19g+1}2,\qquad 4H=(2g+1)(2Pg-P-g+1),\qquad \Delta=-\tfrac12-3g+Sb_{11}.
```

Write $g=a+ib$ with $b\ne0$, and $S=\pm i$. Then:
- $\Delta$ real gives $b_{11}=\pm3b$. Then $c_{30}$ real gives $c_{03}=c_{21}\mp(58ab+4b)/3$.
- Put $t=P(2g+1)-g$. Then $d$ real says $t\in\mathbb R$.
- Moreover $4H=t(2g-1)+1$, so $H$ real says $t=0$.
- Hence
  ```math
  P=\frac g{2g+1},\qquad H=\frac14,\qquad d=-9a-\tfrac12 .
  ```
- $b_{20}$ real then fixes $W=-(176a^3+388a^2+176ab^2+256a+212b^2+41)/(72|2g+1|^2)$.
- The $3\times3$ reality system in $(\mathrm{Re}P,\mathrm{Im}P,W)$ has determinant $b^2|2g+1|^2/4\ne0$. So there is no
  degenerate branch.
- $H=j_2/n$ is a constant of the configuration. So **non-real places occur only when $j_2=n/4$**.
- More is true. The leading face gives $g=(Sb_{11}-\Delta-\tfrac12)/3$, so $g$ is fixed by the profile constants
  $\Delta=b_{02}-b_{20}$ and $b_{11}$:
  - $g$ is real iff $b_{11}=0$;
  - otherwise $a=-(\Delta+\tfrac12)/3$ and $b=\pm b_{11}/3$.
- A non-real place therefore needs four relations among the profile constants: $j_2=n/4$, $d=3\Delta+1$, and the
  values of $W=nI_2$ and $b_{20}$ above in terms of $(\Delta,b_{11})$. That is a codimension-4 corner, parametrised
  by $(a,b)$.

The slice values in [out/cplx_diag.txt](out/cplx_diag.txt) agree. For example, at $g=1/3+i/2$:
$P=(19+9i)/68$, $W=-3289/3672$, $d=-7/2$.

**Results** (equations $M_4,M_5,B_5,M_6,N_6,B_6$; free coefficients in $U_2$, $U_3$; guards $H\ne0$, $n\ne0$):

| $g$ | order | mod 32003, 65521 | over $\mathbb Q$ |
|---|---|---|---|
| $1/3+i/2$ | 6 | unit | unit |
| $-2+i$, $1+2i$, $-1/4+i/3$, $3+i/5$, $-5/7+3i/2$, $2/3+7i/4$ | 6 | unit | unit |
| $1/3+i/2$, $-2+i$, $1+2i$, $5+7i$, $-1/6+i/2$, $i$ | 5 ($M_4,M_5,B_5$ only) | unit (mod 32003, first slice) | unit |
| real part at special real values ($\Lambda$, $\pm1/2$): $-1/2+i$, $-1/2+i/10$, $1/2+i$, $-1/4+i$, $-1/6+i/2$, $-1+i$, $i$, $i/3$, $-1/7+2i$; also $5+7i$ | 6 | unit (mod 32003) | unit |

Files: [out/cplx_6.txt](out/cplx_6.txt), [out/cplx_6_q.txt](out/cplx_6_q.txt),
[out/cplx_6_special.txt](out/cplx_6_special.txt) and [out/cplx_5.txt](out/cplx_5.txt). At order 5 three
equations suffice, whereas the real case needs order 6 (§2.1); the fixed $P$ and $W$ make the place more rigid. In all, 17 slices give unit ideals over $\mathbb Q$, and
$H=1/4$ at every one. Each Gröbner basis takes under 1 s.

**Scope.** These are exact statements at 17 points of the $(a,b)$-plane. A rational slice sees only the generic
fibre. It does not exclude curves where a `linear_units` pivot vanishes, nor curves along which the order-6 system has a
solution. The reality step has no such curve, since its determinant is nonzero for $b\ne0$. So for non-real $g$ the exclusion is **heuristic for the family.** The fast
slices suggest that a computation with $(a,b)$ symbolic is feasible (§7).

## 3. X158 §5 with shear

### 3.1 Which logarithmic places remain

- X158 §3's leading faces do not contain $j_2$ (M278 audit), so $r\in\{-1,-1/2,-3/4,-2/3,-7/16\}$.
- The pole order of $N$ is $e=m/|r|\le4$, where $m$ is the extreme active harmonic.

| | $m=1$ | $m=3$ |
|---|---|---|
| divergent $r=-1$ | $N_1\propto H$ but the harmonic starts at order 3: $H=0$, excluded | §2 (real $g$); §2.4 (non-real $g$, slices) |
| divergent $r=-3/4$ | needs $e=4$: impossible | X158 (5), unchanged (M278) |
| divergent $r=-2/3,-7/16$ | exponent count, §4 | $e>4$ |
| bounded $r=-1$ | allowed | $h^2N\ni h^{1/2}$; the state has only $h^1,h^{3/2}$: impossible |
| bounded $r=-1/2$ | allowed | $e=6>4$ |
| bounded $r=-3/4$ | $\widehat N\ne0$ needs $e=4$: impossible | allowed |

Bounded $r=-1$ uses the indicial roots $1,3/2$ of [X151 level5.md](../X151/level5.md), which contain no profiles.

### 3.2 First harmonic ($m=1$): transfers

- The bounded poles have $r\in\{-1,-1/2\}$. One $r$ for all, since $E$ differs.
- (P1) of X151 level5.md comes from $Q,C,M$ at orders 0 and 1, and from $N$ at order 0. $H$ is solved from $C_0$
  (`bounded5.pilot`).
- The first harmonic enters $h^2N$ only at $h^{3/2}$ ($r=-1$) or $h^1$ ($r=-1/2$). So (P1) holds with the pair.
- X151's "Excluding mixtures" already includes $H$:
  - the shifts $-H/5$ and $H/3$;
  - the $H$ column of the second-row table.
- It uses $Q,C,M$ at the bounded pole. At the partner it uses $N$ only at orders below $z^7$, where the pair's bounded
  change cannot enter (X158 §1).
- So no ordinary pole coexists. $f$ and $G$ are constant, and X158's period argument leaves $r=-1/2$, the
  $\lambda=2$ conic ($\Gamma_3$).
- Level: argument; no new computation.

### 3.3 Third harmonic ($m=3$): bounded $r=-3/4$

The engine is [bounded.py](bounded.py) (series in $h^{1/3}$, with the pair targets in $N,A,B$). It gives
([out/bounded_34_3.txt](out/bounded_34_3.txt), [bounded_small.py](bounded_small.py)):
- $c_{30}-c_{12}=1/16$ and $Z=\lim nT=(16H-4W+2d-1)/4$;
- with $\mathcal A=X_{4/3}$:
  ```math
  M_{4/3}=-2\mathcal A n^2(3H+d-1),\qquad M_{8/3}=-\tfrac23\mathcal A^2n^2(d-1)(12H+4d-1),
  ```
  so $H\ne0\Rightarrow X_{4/3}=0$ (exact; the pair rows $A_{7/3},B_{7/3}$ agree).

Partners ([partner34.py](partner34.py)): X151's `Infinity` and `fbase`, with $E=-1/4$ and the bounded value
$c_{30}-c_{12}=1/16$. The bounded side uses $Q,C,M$ only. Each type pins $H$:
- fast ($d=4$): $H=-65/48$;
- linear $Y^2=-1/9$ ($d=-8/9$): $H=-245/432$;
- linear $Y^2=5/583$: $H=-72608895/5438224$.

The Gröbner bases of bounded side plus partner, with guards $H\ne0$, $n\ne0$ (Singular):

| bounded side through | fast ($d=4$) | linear $Y^2=-1/9$ | linear $Y^2=5/583$ |
|---|---|---|---|
| $h^2$ | dim 2 | dim 1 | dim 1 |
| $h^4$ | dim 0 over $\mathbb Q$; mod 32003 agrees | **unit** over $\mathbb Q$ (21 s) | **unit** over $\mathbb Q$ (53 s) |
| $h^5$ | **unit** over $\mathbb Q$ (232 s; second engine 1332 s); unit mod 32003 (4 s) and 65521 (5 s) | | |

Files:
- $h^2$: [out/partner34_2.txt](out/partner34_2.txt);
- $h^4$: [out/partner34_4.txt](out/partner34_4.txt); the second engine [partner34b.py](partner34b.py) repeats the
  $Y^2=-1/9$ unit in 81 s ([out/partner34b_4_0.txt](out/partner34b_4_0.txt)) and the fast mod-32003 basis
  ([out/partner34b_4_f_p32003.txt](out/partner34b_4_f_p32003.txt));
- $h^5$: [out/partner34_5f.txt](out/partner34_5f.txt) (rows $C_0,M_0,M_1,Q_2,M_2,M_3,M_4,M_5$ of the bounded side, with
  $p_{c30},C_3,C_4$ of the partner); the second engine over $\mathbb Q$ is in
  [out/partner34b_5_f.txt](out/partner34b_5_f.txt), and mod $p$ in
  [out/partner34b_5_f_p32003.txt](out/partner34b_5_f_p32003.txt) and
  [out/partner34b_5_f_p65521.txt](out/partner34b_5_f_p65521.txt).

In the fast case through $h^4$ the solution set is finite. The next row, $M_5$, is incompatible with it.
The bounded side is a relaxation, since it drops the pair rows, so each unit ideal is valid as it stands.

**So, when $m=3$, no ordinary pole of $k$ lies beside a bounded $r=-3/4$ place** (exact, internally checked). The
fourth type, linear tilt with divergent spin, is excluded by X151 Theorem K. That theorem was read, not rerun with
shear.

## 4. Transfers by argument

- **Ratios $-2/3$, $-7/16$** (first harmonic only). X158 L §4 needs only that the state has integer exponents below
  $9/2$ (resp. $48/7$). That is an indicial statement about the leading face, which contains no $H$. Against it,
  $N/k^4$ must start at $z^{5/2}$ (resp. $z^{12/7}$). Shear changes neither. With $m=3$, $e>4$.
- **Ratio $-3/4$, divergent**: X158 (5) is unchanged (M278's audit, exact).
- **X85** (constant curvature with a cubic pair): X85's engine keeps $j_2$ free (`swarm/X85/cc_jets.py`, `PROFILES`).
  Its theorem is "for all profile constants". The cubic increments contain no $j_2$ (M278
  [brief/cubic_shear.txt](../M278/brief/cubic_shear.txt)).
- **Theorem A** (algebraicity): X153's reductions keep $j_2$ inside a profile combination. In
  `swarm/X153/horizon.py` the $j_2$-coefficient of $R$ is asserted to be $3n^{-1}x^2Y^2(u^2+v^2)$ and is absorbed
  into `combo`. X158's Theorem-A scripts never set $j_2=0$; only `conic.py`, `curl_check.py` and `logarithmic.py`
  do. **Not rerun.**

## 5. What this says about the structure (heuristic)

- **The three pair identities are a local rigidity.** From order four on, each order brings four constraints
  ($M,N,A,B$) and no new unknowns. Once the pair amplitudes and the free profiles are used up, a moving place is
  overdetermined.
- That is why the ratio $-1$ divergent place dies locally with shear. At $j_2=0$ it took X151 a global compact-curve
  argument.
- On the bounded side, shear turns each of X158's leading contradictions into one equation for $H$. The bounded pole
  then has to supply further equations ($X_{4/3}=0$, $Q_2$, $M_2$, $M_3,\dots$).
- **Non-real $g$ is more rigid than real $g$.** Reality at order one already fixes $P$ and $W$, and pins the global
  shear to $H=1/4$. Three equations at order 5 then suffice at every slice tested; real $g$ needs six at order 6. The
  non-real branch is thus a codimension-4 corner of profile space, not a second generic family.

## 6. What failed or is unfinished

- Symbolic-$g$ Gröbner basis (real $g$): on the cluster, not finished.
  - `gb_real_p`: jobs 33844568, 33844570;
  - `gb_real_q`: job 33844849;
  - `unit_msolve`: jobs 33844572, 33844573.

  The workstation runs gave no answer: Singular mod 32003 in 600 s, over $\mathbb Q$ in 1200 s, msolve in 480 s.
- Over $\mathbb Q$, no answer: $g=-1/6$ (order 6 in 400 s, order 7 in 1500 s); $6g^2+115g+10=0$ and
  $2g^2+61g+5=0$ (900 s each). Mod primes all
  three are units (CLAIM).
- Non-real $g$: the order-one reduction is exact (§2.4), but the exclusion is by slices only. $(a,b)$ symbolic was
  not attempted.
- Theorem A with shear: read, not rerun. X151 Theorem K (linear tilt with divergent spin): read, not rerun.
- Killed by the 12:19 pause, so not results: biv5.py (gcd of the $(P,g)$ resultants) and two exceptional batches.
- msolve 0.11.0 crashes (SIGSEGV) on the fixed-$g$ input, and the master build is not reachable here.
- No run of this lane is still going.

## 7. Next steps

1. **Non-real $g$, $(a,b)$ symbolic.** By §2.4 the order-one data are explicit:
   - $P=g/(2g+1)$, $H=1/4$, $d=-9a-\tfrac12$;
   - $W$ and $b_{20}$ as in [out/reality.txt](out/reality.txt);
   - $b_{11}=3S(\bar g-g)/2$ and the $c_{03}$ value.

   So the family needs the series with $g$ and $\bar g$ symbolic ([place.py](place.py) with `real=False`). The
   inverse symbols must then allow factors in $\bar g$ too, at least $2\bar g+1$. Then substitute the values above
   and run a Gröbner basis in $(g,\bar g,\text{resonant coefficients},n,\text{amplitudes})$ with the pivot guards.
   The slices take under 1 s, so this should be smaller than the real symbolic run. Expect $[1]$ off a finite list of
   curves, which are then sliced.
2. Read the cluster results (real $g$ symbolic). $[1]$ closes §2.1 for all real $g$ off $\Lambda$.
3. Run over $\mathbb Q$, longer or on the cluster:
   - $g=-1/6$ at order 7, where 1500 s was not enough ([batch2.py](batch2.py) `7 32003 <timeout> -1/6`);
   - the fields $6g^2+115g+10$ and $2g^2+61g+5$.
4. Rerun X158's Theorem A checks with an assertion that $j_2$ stays symbolic. Do the same for X151 Theorem K.
5. Not pursued: the period argument for $m=3$ beside bounded $r=-3/4$ places, rechecked with shear. Here it was
   read only.
