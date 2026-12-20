# M309 result: the strict hierarchy at zero transform on the circle, P6 to P8, against Grad–Shafranov

Lane M309, 20 Dec 2026, 12:17–14:17 EST. Setting: $n=w_0/g=0$, circle axis, all data constant along the axis,
$j_2\ne0$, X162 `disk.md` conventions, M278's strict notion. Every computation below is exact (sympy /
python-flint over $\mathbb Q$). The order-5 comparison with GS (item 8) is on sample points of the profiles only,
so it is a CLAIM. Everything is internally checked only; nothing here has been refereed.

## In one paragraph

**The strict hierarchy converges to Grad–Shafranov, but it lags by two orders.** On the circle fibre, a strict
$P_N$ jet has $b$ and $f$ through degree $N-3$ equal to the Boozer-disk image of an axisymmetric Grad–Shafranov
equilibrium with $\iota(0)=0\ne\iota'(0)$. This is exact and symbolic for $N=5,6,7$, and holds at rational
sample points of the profiles for $N=8$. It holds modulo the residual Boozer gauge
$\vartheta_B\to\vartheta_B+t(\psi)$. The data of degrees $N-2$ and $N-1$ ($b_{N-2},b_{N-1},f_{N-2},f_{N-1}$) are
not read by any strict condition, so they stay free. So at every fixed order the strict fibre is **strictly larger**
than the set of truncations of equilibria. The odd ("up-down asymmetric") freedom found by the brief's first test is
**not genuine**: it is exactly the orbit of $t_1q$ at degrees 3–4 and of $t_2q^2$ at degree 5. In the up-down
symmetric gauge every odd quantity vanishes, as Grad–Shafranov predicts. The structural reason: the $m$-rows read
$\beta_{m-1}$ only through $R\beta_{m-1}/(m+1)$, and $(\mathrm R_{m+1})_0$ reads it only through $j_2qR\beta_{m-1}$.
Eliminating $\beta_{m-1}$ between them gives one condition set on $b_{m-2},f_{m-2}$. It matches GS at degree $m+1$,
which fixes $\psi_{m-1}$. That is the degree in which $b_{m-2}$ and $f_{m-2}$ live.

## 1. Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | **Radial equation at $n=0$, degrees 6, 7, 8.** With $S=(G+\omega I)/b^2$ and $G$ from $G_\psi+\omega I_\psi=-p_\psi\langle S\rangle$: $D\beta_6+q[j_2R\beta_4+j_4qR\beta_2]=\mathrm{pp}(S_6-\langle S_6\rangle)+\mathrm{pp2}\,q(S_4-\langle S_4\rangle)+\mathrm{pp4}\,q^2(S_2-\langle S_2\rangle)$; $D\beta_7+q[j_2R\beta_5+j_4qR\beta_3+j_6q^2R\beta_1]=\mathrm{pp}\,S_7+\mathrm{pp2}\,qS_5+\mathrm{pp4}\,q^2S_3+\mathrm{pp6}\,q^3S_1$; degree 8 likewise (at pp $=0$). Degrees 1–5 reproduce M294 verdict 1. On the strict P5 fibre: $(\mathrm R6)_0$: $j_2R\beta_4=\mathrm{pp4}\,q(S_2-\langle S_2\rangle)$, $S_2-\langle S_2\rangle=\frac{4b_{20}-1}2(u^2-v^2)$, so **the brief's guess is right**. $(\mathrm R7)_0$: $j_2R\beta_5=\mathrm{pp4}\,qS_3+\mathrm{pp6}\,q^2S_1-j_4qR\beta_3$. $(\mathrm R8)_0$: $j_2R\beta_6=\mathrm{pp4}\,q(S_4-\langle S_4\rangle)+\mathrm{pp6}\,q^2(S_2-\langle S_2\rangle)-j_4qR\beta_4$. | exact; own sympy code, closed forms asserted, with $\beta_d(l)$ general functions through degree 7 | `radial.py` → `radial.txt`, `radial8.py` → `radial8.txt` |
| 2 | **$(\mathrm R_{N+1})$ is vacuous at $P_N$** (the brief's claim, checked). $\beta_{N-1}$ is read only by the $m=N$ rows. At odd degree $R$ is invertible (degree 5: $\det=225$). At even degree the image of $R$ is the zero-mean forms, and every right side has zero mean and a factor $q$. At $P_{N+1}$ the $m=N$ rows fix $R\beta_{N-1}$, and $(\mathrm R_{N+1})_0$ becomes a condition. | exact | `radial.txt`, `solve.txt` |
| 3 | **Strict P6 fibre.** The $m=5$ rows (rank 5) give $I_6=j_4+\tfrac{j_2}4(8b_{20}^2-12b_{20}+7)$ and $\beta_4$ mod $q^2$. Then $(\mathrm R6)_0$ (rank 4) gives $c_{30}=\tfrac{96b_{20}^2-68b_{20}+59}{96}$, $c_{12}=-\tfrac{96b_{20}^2-188b_{20}+61}{32}$ and $c_{21}=c_{03}=-f_3$. **Free:** $b_{20}$ (equivalently pp4), $j_2,j_4$, the gauge line $f_3$, all of $b_4$ (5), $f_4$, all of $b_5$ (6), $f_5$. They are not read on the fibre. | exact | `solve.py` → `solve.txt` |
| 4 | **Strict P7 fibre.** The $m=6$ rows read $\beta_5$ as $R\beta_5/7$ ($\det=225/7^6$), so $\beta_5$ is unique. $(\mathrm R7)_0$ has rank 6 in $(e_{40},\dots,e_{04},f_4,\mathrm{pp6})$. Odd part: $e_{31}=e_{13}=4f_3(b_{20}-1)$, $f_4=-f_3(2b_{20}-1)$. Even part: $e_{40},e_{22},e_{04}$ are explicit in $(b_{20},j_2,j_4,\mathrm{pp6})$ (`solve.txt`), with pp6 existential. So one even parameter is left in $b_4$, and it is pp6. **Free:** $b_{20},j_2,j_4$, the pp6 line, the gauge $f_3$, $b_5,f_5,b_6,f_6$. | exact | `solve.txt` |
| 5 | **Strict P8 fibre** (gauge $f_3=0$). The $m=7$ rows read $(R\beta_6/8\mid I_8)$, rank 7, which fixes $I_8$ (it reads $j_6$ and pp6) and $\beta_6$ mod $q^3$. $(\mathrm R8)_0$ has rank 6 in $(b_5,f_5)$. Odd part: $g_{41}=g_{05}=-f_5$, $g_{23}=-2f_5$. Even part: $g_{50},g_{32},g_{14}$ are explicit in $(b_{20},j_2,j_4,\mathrm{pp6})$, with no $j_6$ and no pp8. **Free:** $b_{20},j_2,j_4,j_6,\mathrm{pp6}$, the gauge $f_5$, $b_6,f_6,b_7,f_7$. | exact | `rows8.py`, `solve8.py` → `solve8.txt` |
| 6 | **The odd lines are gauge.** $\vartheta_B\to\vartheta_B+t(\psi)$ keeps the Boozer form ($\beta\to\beta-It'$; X162 `disk.md` §1). On the disk it rotates $(u,v)$ by $t$, so $F\mapsto F-tR F$ to first order. This is exact through degree 4 for $t=t_1q$ and through degree 5 for $t=t_2q^2$. With $Y_2=-(2b_{20}-1)uv$ taken from the engine, the orbit through the symmetric point is $(c_{21},c_{03},f_3,e_{31},e_{13},f_4)=t_1(1,1,-1,-4(b_{20}-1),-4(b_{20}-1),2b_{20}-1)$ and $(g_{41},g_{23},g_{05},f_5)=t_2(1,2,1,-1)$. Even data do not move. These are exactly the odd solution lines of items 3–5. | exact | `gauge.py` → `gauge.txt` |
| 7 | **Grad–Shafranov → Boozer disk at orders 3 and 4.** GS gives $\psi_3,\psi_4,\psi_5$ (own retyping of the M294 setting). The Boozer map is solved degree by degree in the symmetric gauge. Toroidal-flux compatibility fixes $FF'$ at $q^3$. Result: $b_{20}=1-C$, $b_3$, the even part of $b_4$, $I_4=j_2$ and $I_6$ **equal** the strict P6/P7 values, with $j_2=i_1/2$, $j_4=i_2/4$, $\mathrm{pp4}=P_2$, $\mathrm{pp6}=P_3$. All odd data vanish. | exact (symbolic in all profiles) | `gs3.py` → `gs3.txt` (PASS) |
| 8 | **Grad–Shafranov at order 5** ($b_5,f_5$; $\psi_6$, $\iota$ through $\psi^3$, $p_\psi$ through $q^4$). It is computed at $i_1=1$, which the exact scaling symmetry of GS allows. At rational sample points the even $b_5$ equals strict P8's, and $f_5$ and the odd $b_5$ vanish. | CLAIM (exact at sample points, two code paths at sample 1); §1a | `gs5f.py`, `gs5q.py` → `gs5f_*.txt`, `gs5q_1.txt` |
| 9 | **M278 open question 3, literal form** (optional task 5). Let $b_5$ (and $\beta_4$) depend on $l$. The $m=5$ rows read $b_5$ only through $\partial_lb_5$, linearly. $I_6$ is a constant, and the degree-4 radial equation forces $\beta_4$ constant. So these $\partial_lb_5$ combinations must vanish; for periodic $b_5$ their means vanish anyway. The $l$-mean of (R6) is then the QS $(\mathrm R6)_0$. **A strict P5 jet whose $b_3$ is off the P6 relations has no strict P6 extension, even with non-QS $b_5$.** It does have a literal P6 extension, QS or not, because the $m=5$ rows always have rank 5 and (R6) is not part of a literal jet. | exact for the rows; the step "$\beta_4$ constant $\Rightarrow$ the $b_5'$ terms vanish, then average (R6)" is a short argument | `rows_b5fun.py`, `oq3.py` → `oq3.txt` |

### 1a. Order 5 against GS (sample points)

GS is homogeneous of degree 2 in $(\iota,p_\psi,FF_\psi)$, so the disk data depend only on $i_2/i_1$, $i_3/i_1$
and $P_j/i_1^2$; $i_1=1$ loses nothing. At rational sample points of $(i_2,i_3,P_2,P_3,P_4)$ the GS disk values of
$b_2,\dots,b_5$ and $f_2,\dots,f_5$ equal the strict P5–P8 values. All 22 coefficients agree, the odd ones are 0,
and $f_4$ is fixed by toroidal-flux compatibility:
- sample 1, $(3/7,-2/5,5/11,-1/3,2/9)$: two code paths, `gs5q.py` (all orders solved at once) → `gs5q_1.txt` and
  `gs5f.py` (degree by degree) → `gs5f_1.txt`. PASS.
- sample 2, $(-1/5,3/4,-2/7,5/6,-7/3)$, where $i_3$ and $P_4$ also differ: `gs5f.py` → `gs5f_2.txt`. PASS.
- sample 3, $(11/13,-5/3,1/4,-3/8,6/5)$: `gs5f.py` → `gs5f_3.txt`. PASS.

The strict even $b_5$ does not read $j_6$ or pp8. So the samples also test that GS's $b_5$ does not depend on
$i_3$ or $P_4$. Evidence level: **CLAIM** (sample points) for the order-5 identity in the profiles; exact at each
point. The symbolic run `gs5.py` (§5) did not finish.

## 2. Exact statements

**P6** (circle, $n=0$, $j_2\neq0$, constant data). The strict P6 conditions are equivalent to: the strict P5
relations ($k=1$, $\sigma=0$, $f_2=b_{11}=0$, $b_{02}=3b_{20}-2$, $\mathrm{pp4}=-j_2^2(16b_{20}-17)/2$), and
$$c_{30}=b_{20}^2-\tfrac{17}{24}b_{20}+\tfrac{59}{96},\quad c_{12}=-3b_{20}^2+\tfrac{47}{8}b_{20}-\tfrac{61}{32},\quad
c_{21}=c_{03}=-f_3,\quad I_6=j_4+\tfrac{j_2}{4}(8b_{20}^2-12b_{20}+7),$$
with $\beta_{1..4}$ solved ($\beta_4$ up to $\langle\beta_4\rangle$). In the gauge $c_{03}=0$ of `disk.md` §1, the
cubic data are $b_3=c_{30}u^3+c_{12}uv^2$ and $f_3=0$. These are exactly GS's values.

**P7.** In addition:
$$e_{31}=e_{13}=4f_3(b_{20}-1),\qquad f_4=-f_3(2b_{20}-1),$$
$$e_{40}=\tfrac{15360b_{20}^3j_2^2-59008b_{20}^2j_2^2+90500b_{20}j_2^2-15360b_{20}j_2j_4-33823j_2^2+16128j_2j_4-768\,\mathrm{pp6}}{15360\,j_2^2},$$
with $e_{22}$ and $e_{04}$ in `solve.txt`. Eliminating the existential pp6 leaves two linear relations on the even
part of $b_4$. These are GS's values with $\mathrm{pp6}=P_3$ (the $q^3$ coefficient of $p_\psi$).

**P8** (gauge $f_3=0$). In addition, $g_{41}=g_{05}=-f_5$, $g_{23}=-2f_5$, and $g_{50},g_{32},g_{14}$ as in
`solve8.txt`.

## 3. What this says about the structure (graded)

- **Mechanism, first half (proved, short argument; any $n$, any axis).** In X87's `Geometry` the rows of shape
  degree $m$ are the coefficients of $\mathrm{proj}(m+1)=\big(E_2(m+1)-R\,E_1(m+1)/(m+1)\big)/q$. Here
  $E_1(d)=\sum_i i\,V_i\cdot Dx(d-i)-q\,[\beta S]_{d-2}$, and $E_2,E_3,E_4$ contain no $\beta$. The shape $V_m$ reads
  $\beta$ only through $E_1(m)$, that is through $\beta_{\le m-2}$. So $\beta_{m-1}$ enters the $m$-rows only as
  $+R(q\beta_{m-1})/((m+1)q)=R\beta_{m-1}/(m+1)$. In the same way $I_{m+1}$ enters, for odd $m$, only as
  $-I_{m+1}q^{(m-1)/2}$ (through $E_2\ni-[IS]_{m+1}$). The computed matrices agree: $R/6$ with the $I_6$ column at
  $m=5$, $R/7$ at $m=6$, $R/8$ with the $I_8$ column at $m=7$.
- **Mechanism, second half (exact at $m=4..7$, heuristic in general).** On the fibre the $m$-rows depend on
  $\beta_{m-1}$ through $R\beta_{m-1}/(m+1)$, as just shown. $(\mathrm R_{m+1})_0$ depends on $\beta_{m-1}$
  through $j_2qR\beta_{m-1}$. So the pair "rows $m$ + $(\mathrm R_{m+1})_0$" is one condition set without
  $\beta_{m-1}$. Its unknowns at top degree are $b_{m-2},f_{m-2}$, plus an existential pressure coefficient
  (pp4, pp6) when $m$ is even. Its rank is full except for one direction: the new pressure coefficient for even $m$
  (4 conditions at $m=4$, M294; 6 at $m=6$), and the gauge $t_{(m-3)/2}$ for odd $m$ (4 at $m=5$, 6 at $m=7$).
  This is the Boozer-disk form of GS at degree $m+1$, whose indicial factor $\iota_1^2\rho^{j+2}[(j^2-m^2)/4+j-1]$
  never vanishes (M294 review). That would explain why each order is fixed completely, as in GS.
- **The lag.** A $P_N$ jet carries $b,f$ through degree $N-1$. Its conditions reach GS degree $N$ only, which
  controls $b,f$ through degree $N-3$. So: strict $P_N$ = (GS truncation through degree $N-3$, mod gauge) ×
  (free $b_{N-2},b_{N-1},f_{N-2},f_{N-1}$). The image of strict $P_{N+2}$ in $P_N$ data is the GS truncation.
  This is exact for the $(b,f)$ data through degree 4 (symbolic), and holds at sample points through degree 5. In
  that sense the hierarchy converges, and **M278's strict notion is the right one at $n=0$ in the inverse limit, not
  at fixed order.**
- **Profiles.** New pressure coefficients enter one order after they could. pp4 is fixed at P5 by $b_{20}$. pp6 is
  existential at P7, where it parametrises the even $b_4$, and becomes jet data at P8 through $I_8$. $b_3$ does not
  depend on pp6 or $j_4$; $b_4$ depends on $j_4$ and pp6; $b_5$ depends on $j_4$ and pp6 but not on $j_6$ or pp8.
  GS shows the same pattern ($\psi_4$ reads $P_3+f_3$, and the toroidal-flux compatibility cancels it in $b_3$).
- **Reading of M278 Theorem 1.** At $n=0$ the jet classification at fixed order describes jets, not equilibria. A
  strict P6 jet with $b_4$ off GS's one-parameter family is strict, but it does not extend to strict P7.

## 4. What failed or was not shown, with scope

- Nothing failed. The brief's prediction "$b_{21}=b_{03}=f_3=0$" holds in the gauge $c_{03}=0$ and fails
  otherwise, but only by the gauge line.
- The general-$N$ statement in §3 is a pattern seen at $N=5..8$ plus a mechanism. It is not proved. A proof would
  show that, on axisymmetric constant data, rows $m$ + $(\mathrm R_{m+1})_0$ is the GS equation at degree $m+1$
  pushed through the Boozer map.
- Scope: circle fibre, $n=0$, $j_2\ne0$, constant data, $k>0$. Nothing here is about $n\ne0$, non-circular axes or
  $j_2=0$. On the guard locus $j_2=0$ the conditions read differently (every $(\mathrm R)_0$ loses its $\beta$ term).
- The GS→disk map uses $\partial(\psi,\vartheta_B)/\partial(a,c)=(F/R)(1+O(\rho^6))$, $b=(F/R)(1+O(\rho^6))$,
  binormal $=Z$, and $F=1+O(\rho^6)$. Each is derived in the `gs3.py` docstring. They are exact through the degrees
  used (map degree $\le5$ needs the determinant through degree 4 only).
- The $l$-gauge $\varphi_B\to\varphi_B+v(\psi)$ acts on $\langle\beta_d\rangle$ and on tangent components only; it is
  the free $d_{04}$ (P6) and $z_{06}$ (P8). Not analysed further.

## 5. Unfinished, pending

- No cluster requests.
- `gs5.py` (order 5 with symbolic profiles, everything solved at once) ran 50 min, hit `SW_TIMEOUT=3000` and gave
  no output: **unfinished, not a result**. `gs5f.py sym` (degree by degree) is the cheaper symbolic route. On the
  workstation it should take tens of minutes; it was not run for lack of time. `cmp8.py` would compare its output;
  it is unused.
- Sample 2 of `gs5f.py`: see `gs5f_2.txt` (status in NOTES.md).

## 6. Not pursued; next steps

- **A proof of the lag-2 statement for all $N$** (about a day of work). On constant data, show that the disk system
  (E1–E4 + radial equation) is GS with the Boozer map. Then show that rows $m$ + $(\mathrm R_{m+1})_0$ is its degree
  $m+1$ part. The identity "rows read $R\beta_{m-1}/(m+1)$" comes from $E_2-R E_1/d$ with $E_1\ni-q\beta S$, so it
  should be provable in general.
- **$n\ne0$ and non-circular axes** are where counterexamples to "strict = truncation" could still live (brief, "What
  we learn"). Here the lag is a feature of the jet indexing. It need not be special to $n=0$.
- **$j_2=0$ guard locus**, where $\iota'(0)=0$. There the GS indicial factor changes ($\iota_1=0$), and the strict
  conditions lose their pivots.

## 7. Reproduction (repo root; scratch outputs are regenerable, sha256 prefixes below)

| step | command | time | writes |
|---|---|---|---|
| 1 | `swarm/sw run M309 swarm/M309/radial.py` | 70 s | `scratch/M309/radial_fibre.json` `344eab32ccc61483` |
| 2 | `swarm/sw run M309 swarm/M309/radial8.py` | 215 s | `scratch/M309/radial_fibre8.json` `ee0866d888dbccb1` |
| 3 | `swarm/sw run M309 swarm/M309/rows.py` | 1 s | `scratch/M309/rows_circle_6.json` `90ff8c21e931d70b` |
| 4 | `SW_TIMEOUT=1800 swarm/sw run M309 swarm/M309/solve.py` | 40 s | `fibre_P6.json` `7d98c4d719c4beb0`, `fibre_P7.json` `1c8290f27a51aaff` |
| 5 | `swarm/sw run M309 swarm/M309/gauge.py` | 2 s | — |
| 6 | `SW_TIMEOUT=1800 swarm/sw run M309 swarm/M309/gs3.py` (after 4) | 340 s | — |
| 7 | `swarm/sw run M309 swarm/M309/rows8.py` | 10 s | `scratch/M309/rows_circle_7.json` `28b6c9b6820273ef` |
| 8 | `SW_TIMEOUT=2400 swarm/sw run M309 swarm/M309/solve8.py` (after 1, 2, 7) | 550 s | `fibre_P8.json` `bb5834a4a127129e` |
| 9 | `SW_TIMEOUT=550 swarm/sw run M309 swarm/M309/gs5f.py 3/7 -2/5 5/11 -1/3 2/9` (after 8) | 290 s | — |
| 10 | `swarm/sw run M309 swarm/M309/rows_b5fun.py`, then `swarm/sw run M309 swarm/M309/oq3.py` | 1 s, 20 s | `rows_circle_5_b5fun.json` `f4b60044ed299066` |

`boozer6.py` is `swarm/X87/boozer.py` with `STRENGTH[6]` added (`diff` shows nothing else). `rows8.py` adds
`STRENGTH[7]` and the profile names `j6 I8 pp6` at run time. Every transcript `*.txt` named above is in this
directory.
