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
     - No global (J1)–(J4) step is needed.
     - With $g$ symbolic: the exact system is in git, and its Gröbner basis is on the cluster (5 jobs).
   - **(b) Bounded places.**
     - The only bounded logarithmic places are $r=-3/4$: bounded $r=-1$ would need an $h^{1/2}$ exponent, and
       $r=-1/2$ has $e=6>4$.
     - At $r=-3/4$, $M$ forces $X_{4/3}=0$ when $H\ne0$ (exact).
   - **(c) Ordinary poles beside them (X158 §5 with $H$).**
     - Both linear-tilt types are **excluded**: unit ideals over $\mathbb Q$, with the bounded side through $h^4$
       (§3.3).
     - The fast type pins $H=-65/48$ and leaves a zero-dimensional system through $h^4$. RESULT PENDING at $h^5$.
3. **What remains for (K)** (all for $m=3$):
   - non-real $g$ at the $r=-1$ divergent place (§2.4; not computed);
   - the fast partner (§3.3);
   - $g=-1/6$ and the fields $6g^2+115g+10$, $2g^2+61g+5$ over $\mathbb Q$ (unit mod primes: §2.3);
   - the cluster run with $g$ symbolic.

   If these close, the $m=3$ data lie on the $\lambda=4/3$ conic with an index-three pair: M278's two isolated points,
   which do not close.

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
| $-1/6$ | **no answer** (Singular, 400 s, 10 equations) | [out/batch_exc2.txt](out/batch_exc2.txt) |
| $2g^2+21g+2=0$ | unit mod 32003 (2 s) and over $\mathbb Q$ (876 s) | [out/batch_quad.txt](out/batch_quad.txt) |
| $6g^2+115g+10=0$, $2g^2+61g+5=0$ | PENDING | [out/batch_quad.txt](out/batch_quad.txt) |
| $0$ | not a divergent-spin place | |

### 2.4 Non-real $g$ (open)

The places in question are never real: $x\to Jn$ is imaginary. So $g$ need not be real. X151 obtained
$g\in\mathbb R$ from $P=(g-1)/(2g-1)$, which was forced by $N_1=0$. That equation is gone here: $N_1$ is the
amplitude of the third harmonic.

With real profiles the order-zero and order-one values give, for $J=i$, $g=a+ib$:
- $b_{11}=3b$;
- $c_{03}-c_{21}$ fixed by the reality of $c_{30}$;
- $\mathrm{Im}\,d=\mathrm{Im}\,H=\mathrm{Im}\,b_{20}=0$. These are three real linear equations in $(\mathrm{Re}P,\mathrm{Im}P,W)$.

So for $b\ne0$, $P$ and $W$ are functions of $(g,\bar g)$, and only $(X_2,\rho_3,n^4)$ remain free. Counting:
- the six equations above, with $b_{11}\ne0$ in the rows, have three unknowns over the two-parameter family
  $(g,\bar g)$;
- this is overdetermined by one, the same margin as the real case.

**Not computed.** It needs the series with $b_{11},c_{03}$ free ([place.py](place.py) has `real=False`), the
reality substitution with $\bar g$ an independent variable, and a Gröbner basis in $(g,\bar g,X_2,\rho_3,n^4)$.

## 3. X158 §5 with shear

### 3.1 Which logarithmic places remain

- X158 §3's leading faces do not contain $j_2$ (M278 audit), so $r\in\{-1,-1/2,-3/4,-2/3,-7/16\}$.
- The pole order of $N$ is $e=m/|r|\le4$, where $m$ is the extreme active harmonic.

| | $m=1$ | $m=3$ |
|---|---|---|
| divergent $r=-1$ | $N_1\propto H$ but the harmonic starts at order 3: $H=0$, excluded | §2 (real $g$) |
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

The Gröbner bases of bounded side plus partner:
- through $h^2$: dimensions 2, 1, 1. No contradiction yet ([out/partner34_2.txt](out/partner34_2.txt)).
- through $h^4$: PENDING ([out/partner34_4.txt](out/partner34_4.txt)).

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

## 6. What failed or is unfinished

- Symbolic-$g$ Gröbner basis: on the cluster, not finished.
- $g=-1/6$: no answer (Singular, 400 s).
- Two quadratic exceptional fields: PENDING.
- Non-real $g$ (§2.4): not computed. Until then the local exclusion of §2 holds only for real $g$.
- §3.3: PENDING.
- Theorem A: not rerun.
- Killed by the pause, not results: biv5.py (gcd of the $(P,g)$ resultants) and two exceptional batches.

## 7. Next steps

1. Non-real $g$: generate `gelim.py 6 complex`, substitute the reality values, and run the Gröbner basis in
   $(g,\bar g,X_2,\rho_3,n^4)$ on the cluster. About 2 h of work.
2. $g=-1/6$: order 7 mod $p$ first (batch2.py), then over $\mathbb Q$.
3. §3.3: more partner equations ($M,N$ at order 3 of the linear partner; fast $C$ at order 5), as in X151's
   `slow_res.py`.
4. Rerun X158's Theorem A checks with an assertion that $j_2$ stays symbolic.
