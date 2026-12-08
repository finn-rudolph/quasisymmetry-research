# M158 result: the curve ends at $t=0$ as one computed table of cones (S3-1)

Lane M158, 7 Dec 2026, 16:32-20:30, cores 0-3. Everything is **exact over $\mathbb Q$, internally checked**: two
engines for the rows in every chart, one enumerator with an exact tiling check, and two decision routes (Singular
through `qslib.singular`; sympy). Files: `swarm/M158/fan/`.
Regenerable data (pickles, full JSON) in `scratch/M158/`; compact cell lists in `fan/curve_cells.json`,
`fan/refined_cells.json`.

## 0. Summary (most important first)

1. **No new cone.** The fan of the raw rows at a curve place over $t=0$ ($h_F\ne0$, $\delta\ne0$, all profiles free)
   has exactly the surviving cones of [58f63063]: types (i), (ii), (iii) with M137's/X73's leading data. Nothing for
   a gap in (N).
2. **The case split is now a computation** (curves, $h_F\ne0$). Exponents $(m,d,w)$ = pole orders of $x,\ell,z$ in
   units of $\nu(T)$, $T=\sqrt t$. Five raw rows decide everything: the slope row ($D(a)-D_a$, i.e.
   $Dx=h_F-x^2+\beta tz$), $C_3$, $W_{11}$,
   $W_{30}$, $W_{31}$ (the coarsest deciding fan: 161 cells; $H_{30},H_{40}$ cut nothing more, $H_{44}$ is not used).
   Every cell is either excluded by finite algebra, or is one of the cells listed below. The exclusions are by a unit
   ideal (93), or because no rational exponent lies in the open cell (47). All 140 are decided twice: by Singular
   after a presolve, and by sympy over $\mathbb Q$ without one (`fan/decide2.py`, `.txt`). Positive controls on the
   21 survivors (`decide2_controls.txt`): the second route finds the two exponents $w=0$ and non-unit ideals on 16
   more; 3 time out at 60 s. The cells that are not excluded are
   - 14 leaf cells: type (i) bounded spin and $z\equiv0$ ($R\in\{1,2\}$), the wall $w=1$ ($R=2$, or $R=\tfrac43$ with
     $Z^2=4$), type (ii) ($d=1$, $L^2=-1$, $m\in\{0,-1\}$, $w\in\{0\}\cup(-\infty,-1)$ or $z\equiv0$; the $m=-1$ cells
     hold no place at $h_F\ne0$, see the table), type (iii)
     ($m=d=1$; the three residues, including $57904X^2+3711=0$ at $w=1$);
   - 7 **cancellation cells** ($w=d>1$, one Frenet quadrupole $c$ or $d$ has no pole of the nominal order). Two are
     M137's U2/B2 loci ($(m,m,m)$, $m>1$; $(0,d,d)$, $d>1$); the other five are the same cancellation with $x\to0$ or
     $x\equiv0$. They are closed by two **quadrupole charts** (primary $x,\ell,c$ or $x,\ell,d$; with $x\equiv0$
     also), computed the same way, and an exact cross-chart check. The check passes with either of two engines for
     the quadrupole charts.
   Exhaustiveness is a rerunnable, exact statement (§6). In every plane the pieces of the refinement are checked to
   tile the domain (positive areas that add up, pairwise disjoint interiors, one top group per row on each closed
   piece). Every cell is then a piece, an edge piece or a vertex, and all of them are sampled. A random coverage test
   agrees (0 misses).
3. **Two engines agree key by key.** Engine 1 (X78's face engine + an exact curve substitution) and engine 2 (frame
   rows at the section $K=1$, own parser, symbolic exponents, Euler jets) give identical group dictionaries for all
   13 raw rows (up to the gauge power of $T$; factor 1), and so for the polarized rows the fan uses. The quadrupole
   charts have their own pair of engines (2c and 3, §3). So every face, and every leading equation of every cell, is
   computed twice. The enumerator is shared (§4).
4. **Closings.** Each leaf family is closed by existing certificates (12 of M155 in format M155/1,
   `curve_ii_full.json` of M152 in format M152/1; all 13 PASS with today's `check.py`, `fan/check_certs.txt`). Each
   certificate's normal form contains its cells (§5.1). Format limits:
   - M155/1's basic residuals are R0..R7 and $D(y)-D_y$, $y\in\{u,v,e,a\}$ (`FORMAT_M155.md` §2). $C_3$ enters raw
     ($D(u)-D_u=-C_3$), but $W_{11}$ enters only through the solved $D_e$. Clearing may multiply by $c^md^nt^g$ but
     never divide (clause T(iii)). $D_e$ carries the pivot $c_0d_0$ (brief; M157). $c_0d_0$ vanishes identically on
     the 7 cancellation cells of item 2. `alt3_finite`'s extra branches $W_0=\pm2X_0$ are the locus $c_0d_0=0$ at
     type (iii): there $c+d\sim2X$, so $c_0d_0=0$ means $c-d\sim\pm2X$. In the raw-row fan these points are
     already excluded at leading order: on the cell $(1,1,1)$, $E_1$ gives $Z^2\ne(2X-L)^2$. The certificate
     closes them at higher order, so it stays valid.
   - M155/1 has no step that certifies a subdivision of exponent space. The fan is therefore a checked program,
     not a certificate (§8).
5. **Structure.** The top split is the tropical (Newton-Puiseux) geometry of five rows; the only place where the
   initial forms do not decide is where a Frenet quadrupole cancels, and there a *tropical modification* (taking the
   quadrupole as a coordinate) decides at once. M137's 210 strata in 13 families become 161 cells in one chart, plus
   two quadrupole charts: the families U, U1, U10, B, B0 are the one chart, and U2*, B2* are the quadrupole charts.
6. **Surfaces** share the $D$-regular cones (the $w$-line, with the same breakpoints $\{0,1,2\}$ from the same
   rows). At a tangent prime the residues of $D^k\ell$ and $D^kZ/Z$ are free, and finite algebra of the same faces
   then excludes only R.0's $w<0$/$z\equiv0$ part, and only off a codimension-3 set of constants. Every other
   surface cone survives at the face level (§5.2, `fan/surface_wline.txt`). So the surface closings stay the
   ACCEPTED hand proofs, which use the derivation. II and Lo are not computed.

## 1. Setting

Chart of M154 §1: $\beta=-\delta/2$ (`b`), $T=\sqrt t$, $x=a+\tfrac\delta2t$, $\ell=-Dt/t$, $z=2(c-d)-\beta t$,
$Z=Tz$, $Dx=h_F-x^2+\beta tz$. Curve place (clause C): $D=-\tfrac\ell2\theta$, $\theta=T\,d/dT$, exactly. Write
$x=T^{-m}\xi$, $\ell=T^{-d}\lambda$, $Z=T^{1-w}\zeta$ with Puiseux series $\xi,\lambda,\zeta$ of nonzero limits
$X,L,Z$. By induction $D^k\ell=T^{-(k+1)d}P_k$, $D^jZ=T^{1-w-jd}Q_j$ with
$$P_k\to k!\,(d/2)^kL^{k+1},\qquad Q_j\to Z\,L^j\prod_{s<j}\tfrac{w-1+sd}2 .$$
So every monomial $T^kx^a\prod\ell_i^{b_i}\prod Z_j^{c_j}$ of a row is $T^{-o}$ times a convergent function, with
$o=c_0+am+c_dd+c_ww$ affine in $(m,d,w)$. **Face lemma** (as M137 `b_proof.md`): group by the affine order; the sum
of the limits of the groups of maximal order on the cell vanishes. This needs nothing about the corrections; a group
whose limit vanishes stays in the maximum (none occurs: engine 1 has no zero-limit keys, and engine 2's exact-jet key
set equals engine 1's, `engine2_exactjets.py`). The slope row is $Dx$ by the curve derivative minus the field:
groups $\tfrac m2LX$ at $m+d$, $-h_F$ at $0$, $X^2$ at $2m$, $-\beta Z$ at $w-2$.

**Charts** (`fan/curve_fan.py`): xz ($x,z\not\equiv0$), x ($z\equiv0$), z ($x\equiv0$); $x\equiv z\equiv0$ gives
$h_F=0$. In xz, $m=0$ is one plane $(d,w)$; for $m\ne0$ every coefficient of the slope row is nonzero, so a
surviving point lies on one of the five tie planes $d=-m$, $d=m$, $w=m+d+2$, $w=2$, $w=2m+2$ (each clipped to where
its pair is on top). Each plane is refined exactly by the rows' tie lines (polygon clipping in a box that contains
every vertex, Cramer bound); cells are the distinct signatures (top groups of every row); dimension and hull from the
ties. **Decision**: faces on the cell's hull, $h_F=1$ (dilation weight 2: `fan/weights.txt`), profiles that occur
linearly with a guarded-monomial coefficient solved, then Singular: unit ideal with guards $XLZ\beta\ne0$; else the
profile-free ideal $E_1$ and the exponent ideal $E_2$; rational roots in the open cell (Puiseux exponents are
rational). Rows are added in stages; a cell of stage $k$ is examined only if its parent survived (so the cells are
those of the rows actually used).

## 2. The curve fan (`fan/curve_s3.txt`, `fan/table.txt`)

| Stage | Rows | Cells examined | Excluded | Survive |
|---|---|---|---|---|
| 1 | slope, $C_3$, $W_{11}$ | 157 | 120 (87 unit ideal, 26 no rational exponent in the cell, 7 exponent conditions miss the cell) | 37 |
| 2 | $+W_{30},W_{31}$ | 41 (refinements of the 37) | 20 | 21 |
| 3 | $+H_{30},H_{40}$ | 25 | 0 | 25 |

Coarsest deciding fan: 120 + 41 = 161 cells. Survivors (stage 2), $h_F=1$, $L$ = leading coefficient of $\ell$, $R=L/X$:

| Leaf | Cells $(m,d,w)$ | Profile-free conditions $E_1$ | Closed by (curve) |
|---|---|---|---|
| (i) bounded spin | $(0,0,w)$, $w<0$; $(0,0,0)$ | $X^2=1$, $(L-X)(L-2X)^2=0$ | `alt1_R1_first_exponent` + `alt1_R1_finite`; `alt1_R2_first_exponent` + `alt1_R2_finite` |
| (i) $z\equiv0$ | $(0,0)$ | the same | the same four (spin series with free leading value) |
| (i) wall | $(0,0,1)$ | $(L-2X)(3L-4X)=0$, $(L^2-4)(Z^2-4)=0$, … | `alt1_R2_sqrt_first_exponent` + `_finite_W2ne1`, `_W0p1`, `_W0m1`; `alt1_R4_3_sqrt_first_exponent` + `_finite` |
| (ii) | $(0,1,w)$: $w<-1$, and $w=0$ (the only root of $w(w+2)(w+3)$ in the cell $-1<w<1$); $(0,1)$ $z\equiv0$; $(-1,1,w)$: $w<-1$, $w=0$; $(-1,1)$ $z\equiv0$ | $L^2=-1$; at $m=-1$ also $X=2L$ ($x\sim XT$) | M152 `curve_ii_full.json` ($x$ bounded, $\ell$ unbounded, $x_0$ free); the $m=-1$ cells ($x\to0$) are empty at $h_F\ne0$: after its pivots `curve_ii_full` gets $h_F=2x_0^2$, and its branch $x_0=0$ is $h_F=0$ (round 18's merge, M158 REVIEW verdict 5(a)) |
| (iii) | $(1,1,w)$, $w<0$; $(1,1,0)$; $(1,1)$ $z\equiv0$ | $L=-2X$, $5247L^4+2152L^2-80=0$, i.e. $(9X^2+1)(583X^2-5)=0$ | `alt3_first_exponent` + `alt3_finite` |
| (iii) $w=1$ | $(1,1,1)$ | $L=-2X$, $14476L^2+3711=0$, $14476Z^2+119795=0$ | the same |
| cancellation | $(0,d,d)$, $d>1$; $(m,m,m)$, $m>1$; $(m,-m,-m)$, $-2<m<-1$; $(m,2,2)$, $m<-2$; $(-2,2,2)$; $(-2,d,d)$, $d>2$; $x\equiv0$: $(2,2)$ | $Z^2=L^2$, or $Z^2=(2X-L)^2$ at $m=d$: $c_0d_0=0$ (checked: $c_0d_0\in\sqrt{E_1}$) | quadrupole charts, §3 |

All of M137's numbers reappear: $(L-2a_0)^2(L-a_0)$; $(L-2a_0)(3L-4a_0)$ and $(L-2a_0)(Z^2-4)$; $L^2=-1$ with
$q\in\{0\}\cup(-\infty,-\tfrac12)$ ($w=2q$); $(9X^2+1)(583X^2-5)$; $57904X^2+3711$, $14476Z^2+119795$ (here with
$L=-2X$); on $(m,m,m)$, $L=-2X/m$ is M137's U1 relation $L=-X/m$ ($k$-units), with the cancellation
$Z^2=(2X-L)^2$. The brief's $w$-line
($m=d=0$) is a line of this fan; with the four rows $C_3,W_{11},W_{30},W_{31}$ alone the brief's `fan_rows.py` gives
the same breakpoints $\{0,1,2\}$ and results (`fan/wline_four.txt`).

New against M137's statement (not against its content): the type-(ii) cells with $x\to0$ ($m=-1$, $X=2L$) are
separate cells here (M137's family B allows $a_0=0$ inside one family). Likewise the cancellation cells with
$x\to0$ ($(m,-m,-m)$, $(m,2,2)$, $(-2,d,d)$) are the case $a_0=0$ of M137's B2, and the cell $x\equiv0$ is the
$x\equiv0$ case. On these cells the order of $x$ is fixed by the slope row ($m=-d$ for $1<d<2$, $m=-2$ for $d>2$,
any $m<-2$ at $d=2$).

## 3. The cancellation cells and the quadrupole charts (`fan/engine2c.py`, `refined_fan.py`, `cross_check.py`)

On each cancellation cell $w=d>1$, and $E_1$ forces $c_0d_0=0$, where $c_0,d_0=\tfrac{X'}2-\tfrac L4\pm\tfrac Z4$
($X'=X$ if $m=d$, else 0) are the $T^{-d}$-coefficients of $c=\tfrac{x-\ell/2}2+\tfrac{z+\beta t}4$ and $d$
(`table.py`: radical membership by Singular, all 7 PASS). So one quadrupole has pole order $g<d$.

The chart $c$ takes $x$ (exact, $Dx$ by the canonical field $D_a+\tfrac\delta2D_t$), $\ell$ and $c=T^{-g}\kappa$
(Euler jets) as primary; $d=x-\ell/2-c$ and $z$ are derived; chart $d$ likewise; charts $c_0,d_0$ with $x\equiv0$.
Each is complete: $c,d\not\equiv0$ because the canonical chart lives on $U=\{tcd\ne0\}$ (clause T), so every place
has some order $g$ of $c$ and of $d$. Rows on the frame at $K=1$, exact jets, limits at the end (exact key sets). The slope row has up to
seven groups here, so all 21 tie planes are generated (44 planes in all). Result (`fan/refined.txt`): stage 1 202
cells, 148 excluded; stage 2 54 cells, 20 excluded, 34 survive; coverage 0 misses. **No survivor of a quadrupole
chart contains a point with $d>1$ and $g<d$** (`fan/cross_check.txt`, exact). Hence no place on a cancellation cell.

**Second engine for the quadrupole charts** (`fan/engine3c.py`, `.txt`). Engine 3 substitutes the charts into
engine 1's exact rows (X78's section), with its own derivation code; it shares nothing with `engine2c.py`. Results:
- charts $c$, $d$: the raw rows $C_3$, $W_{11}$, $W_{12}$, $W_{21}$ give equal group dictionaries in the two engines
  (34, 78, 265, 265 groups; offsets $0,0,-1,1$, factor 1);
- slope rows: equal to the hand formula in all four charts (`fan/slope3c.py`, `.txt`);
- charts $c_0$, $d_0$ ($x\equiv0$): the rows differ, legitimately. Engine 1 eliminated the derivatives of $x$ by the
  field, so at $x\equiv0$ its rows differ from the true ones by multiples of the slope row $h_F+\beta tz$ and its
  derivatives. Both are valid rows at such places. So the final line "DISAGREEMENT" of `engine3c.txt` is expected: it comes from
  these two charts (M158 REVIEW verdict 4; note added at round 18's merge).

So the whole quadrupole fan was rerun on engine 3 (`fan/refined_fan3.py`, `refined3.txt`):
- stage 1: 202 cells, 148 excluded;
- stage 2: 54 cells, 28 excluded, 26 survive. This differs from engine 2c because $W_{30},W_{31}$ come from
  another section;
- the tiling check passes, and the coverage test has 0 misses;
- **the cross-chart check passes again** (`fan/cross_check3.txt`).

Consistency between the charts (different coordinates, engine 1 against `engine2c.py`): at type (iii), $w=1$, chart
$c$'s leading equation $64L^2Z_c+192LZ_c^2+128Z_c^3+29L+58Z_c$ with $Z_c=X+Z/4$ vanishes modulo chart A's ideal.

## 4. Two engines (`fan/engine2.py`, `fan/engine2_raw.txt`)

(`fan/engine2.txt` is an earlier comparison of the polarized rows. It disagrees because those rows depend on the
section, and the run was stopped by the memory cap at the $H$ rows; it is superseded by `polar_check.txt`.)

Engine 2 shares only the raw files (X64 `C3.txt`, X73 `res_L45.json`) with engine 1: own parser, the section of
M157's `fj.py` ($K_0=u_0=1$, $\bar K_0=1/t$, twisted jets $c_{[j]},d_{[j]}$ in the canonical chart $t,c,d,a$), own
derivation with symbolic exponents. For all 13 raw rows ($C_3$, $W_{11}$, $W_{12}$, $W_{21}$, the four $H$ of level 4,
the five of level 5) the nonzero-limit group dictionaries equal engine 1's exactly, up to an offset of the $T$-order
(the gauge factor between the two sections, $-4$ to $4$) with factor 1. Engine 2 evaluates products of limits
(faster), which leaves zero-limit artifact keys; with exact jets (`engine2_exactjets.py`, $C_3$, $W_{11}$) the key
sets are equal, so the artifacts cancel. The polarized combinations depend on the section (each raw row has its own
gauge offset). So the rows the fan uses are rebuilt from engine 2's raw groups with each offset removed:
$W_{30}=W_{12}+W_{21}$, $W_{31}=W_{21}-W_{12}$, $H_{30}$, $H_{40}$ then equal engine 1's polarized groups exactly
(`fan/polar_check.py`, `.txt`: 211, 198, 133, 376 groups). The slope row needs no engine: $D_a+\tfrac\delta2D_t$ is identically
$h_F-x^2+\beta tz$ (checked symbolically, one line). Its groups follow from that identity by hand (§1).
Not independent: the enumerator is one program (with the exact tiling check of §6). The quadrupole charts have two
engines (§3), and every exclusion has two decision routes (`decide2.py`).

## 5. The table: cones × (curve closing, surface closing)

### 5.1 Curves (h_F ≠ 0)

| Cone (rows S, C3, W11, W30, W31) | Curve closing (certificate, PASS today: `fan/check_certs.txt`) | Rows the certificate uses |
|---|---|---|
| (i) bounded spin $w\le0$, $z\equiv0$, $R=1$ | `alt1_R1_first_exponent` + `alt1_R1_finite` | basic residuals $R_0..R_7$, $D(u)-D_u$ ($=-C_3$), $D(v)-D_v$, $D(e)-D_e$ ($W_{11}$ through the solved $D_e$), $D(a)-D_a$ |
| same, $R=2$ | `alt1_R2_first_exponent` + `alt1_R2_finite` | same |
| (i) wall $w=1$, $R=\tfrac43$, $Z^2=4$ | `alt1_R4_3_sqrt_first_exponent` + `_finite` | same |
| (i) wall $w=1$, $R=2$ | `alt1_R2_sqrt_first_exponent` + `_finite_W2ne1`, `_W0p1`, `_W0m1` | same |
| (ii), all its cells | M152 `curve_ii_full.json` (format M152/1; chart: $c+d=V/p+x$, $c-d$ bounded, $x_0$ free) | the same twelve, plus the field checks $D(t)-D_t$, $D(c)-D_c$, $D(d)-D_d$ |
| (iii), all its cells | `alt3_first_exponent` + `alt3_finite` ($Wt=p\,w$ holomorphic, so $w\le1$) | same as alt1 |
| 7 cancellation cells | quadrupole charts + `cross_check.py` (no certificate; §8) | S, C3, W11, W30, W31 in charts $c,d,c_0,d_0$ |
| 140 excluded cells | finite algebra of the faces (`curve_cells.json`, status per cell) | S, C3, W11 (120), + W30, W31 (20) |

The certificates take the case split of [58f63063] as hand input; this fan replaces that input by a computation (the
link "cell → certificate chart" stays a one-line hand step per leaf: the certificate's normal form is the cell's
exponents and leading data). For (ii) the fan supplies the hypotheses of X75's arclength lemma ($\ell^2/k\to-1$,
bounded torsion); the lemma gives the certificate's normal form ($t=-p^2/4$, $D=V\,d/dp$, $V(0)=1$, integral
exponents in $p$), which stays a hand input (M158 REVIEW verdict 5(b); corrected at round 18's merge).

### 5.2 Surfaces (generic prime over $t=0$ of the $(t,x)$ projection, $D$-regular block: $m=d=0$, $X$ transcendental)

The cones are the curve cones of the $w$-line (same rows, same polygons). The residue rules differ: at a tangent
prime $D^k\ell\to L_k$ and $D^jZ/Z\to S_j$ are free elements of the residue field, not $k!(d/2)^kL^{k+1}$ and
$\prod(w-1+sd)L/2$. `fan/surface_wline.py` takes engine 1's faces of $C_3,W_{11},W_{30},W_{31}$ with these rules
($h_F=1$; the slope row is not a row here, since $dX=h_F-X^2\ne0$ is the tangency). Faces that are linear in a free
jet with a nonzero coefficient are solved; then Singular eliminates the jets; $X$ transcendental over $\mathbb C$
means that every element of the elimination ideal must vanish identically in $X$.

| Cone | Curve side (§5.1) | Finite algebra of the faces at a tangent prime (`fan/surface_wline.txt`) | Surface closing (ACCEPTED hand proofs) |
|---|---|---|---|
| R.0: $z\equiv0$, $w<0$ | (i) bounded, $R\in\{1,2\}$ | excluded except on a constants locus: $L_1,L_2$ are fixed by $C_3$, $W_{31}$; then $W_{11}$, $W_{30}$ give a cubic in $X$, and its $X$-coefficients vanish only on a locus of codimension 3 in ($b$, 12 profiles) | [a5f03b8f] |
| R.0: $w=0$ | (i) bounded | survives at the face level (one face left in $A,L_0$; elimination ideal 0) | [a5f03b8f] |
| R.1: $0<w<1$ | excluded | survives at the face level (one face left in $L_0$) | [e7997b82] (`swarm/M154/subwall.md`) |
| R.2: $w=1$ | (i) wall, $R=2$ or $\tfrac43$ | survives at the face level for $A$ off finitely many values (one face left in $A,L_0,S_1$) | [1acb4528] |
| R.3: $1<w<2$ | excluded | survives: every face fixes a free jet ($S_1,S_2,S_3,L_1$). $w=2$ is not tested: there $\beta tz$ enters $dX$ | [0d12eb98] 5(b) ($1<w\le2$) |
| II | (ii) | not computed | [b400eeac], or M154 §2.4 ($x_0^2=h_F/2$, accepted in outline) |
| Lo | does not occur on curves | not computed | [0e11e0c0](i) (X84 `slope_projection.md`) |
| III | (iii) | does not occur ($x\in\mathcal O$) | – |

Rows used by the surface closings, as named in their knowledge-graph nodes (I did not read the proofs):
- R.0 [a5f03b8f]: $C_3$, $W_{30}$;
- R.1 [e7997b82]: $C_3$, $H_{30}$, $H_{40}$ ("the eight rows");
- R.2 [1acb4528]: $W_{11}$, $W_{30}$, $W_{31}$;
- R.3 [0d12eb98], II [b400eeac], Lo [0e11e0c0]: no row is named ("rows of levels $\le5$").

So on surfaces finite algebra of the initial forms decides almost nothing. Only R.0 with $w<0$ or $z\equiv0$ is
excluded, and only off a codimension-3 set of constants. Every surface cone needs the residue derivation, which is
what the hand proofs use. This is the computed form of "rigid versus free residue" (brief, M154 §2). The missing chart
kind is M152's congruence chart (clause R) with quotient symbols, two independent small elements $1/z$, $tz^2$ (R.1)
and resultant/Bézout steps over $\mathbb Q(b)$ (R.2) (as in the brief). I did not attempt a surface certificate.

## 6. Exhaustiveness: what a referee reruns (4 cores, < 2 GB, a few minutes in all)

    swarm/sw run M158 swarm/M158/fan/rows_exact.py 26          # exact rows; N=26 and N=40 give sha256 80a721d6...
    swarm/sw run M158 swarm/M158/fan/rows_exact.py 26 raw      # the 13 unpolarized rows (for engine 2)
    swarm/sw run M158 swarm/M158/fan/engine2.py raw            # two engines, 13 rows, key by key
    swarm/sw run M158 swarm/M158/fan/polar_check.py            # the polarized rows of the fan from engine 2's raw rows
    swarm/sw run M158 swarm/M158/fan/curve_fan.py "C3,L4_W11;W30,W31;H30,H40" scratch/M158/curve_s3.json
    swarm/sw run M158 swarm/M158/fan/table.py scratch/M158/curve_s3.json
    swarm/sw run M158 swarm/M158/fan/decide2.py scratch/M158/curve_s3.json   # second decision route (sympy)
    swarm/sw run M158 swarm/M158/fan/refined_fan.py c,d,c0,d0 "C3,L4_W11;W30,W31" scratch/M158/refined.json
    .venv/bin/python swarm/M158/fan/cross_check.py scratch/M158/refined.json
    swarm/sw run M158 swarm/M158/fan/decide2.py scratch/M158/curve_s3.json 60 controls
    swarm/sw run M158 swarm/M158/fan/decide2.py scratch/M158/refined.json 90 quad
    swarm/sw run M158 swarm/M158/fan/engine3c.py               # quadrupole charts: engine 3 against engine 2c
    swarm/sw run M158 swarm/M158/fan/slope3c.py                # their slope rows against the hand formula
    swarm/sw run M158 swarm/M158/fan/refined_fan3.py c,d,c0,d0 "C3,L4_W11;W30,W31" scratch/M158/refined3.json
    .venv/bin/python swarm/M158/fan/cross_check.py scratch/M158/refined3.json
    swarm/sw run M158 swarm/M158/fan/surface_wline.py          # surfaces, D-regular w-line

What the programs check:
- exactness of the rows ($N=26$ against $N=40$);
- the group dictionaries, in two engines;
- per plane and stage, an exact tiling check (`check_tiling` in `curve_fan.py`; transcripts `curve_s3.txt`,
  `refined.txt`):
  - the refinement pieces have positive area;
  - their bounding-box-overlapping pairs have disjoint interiors;
  - their areas add up to the domain's;
  - on every closed piece each row has one function that dominates all others at every vertex.

  So the closed pieces cover the domain, each with one signature. Every cell of the subdivision (2-, 1-, 0-dim)
  then contains a piece centroid, a midpoint of a split edge, or a vertex, and `sample_points` takes all of these;
- a random coverage test as a second, independent sample (0 misses);
- every decision: Singular fails closed, and rational roots are exact. Every exclusion is decided a second time by
  sympy, with no presolve and no Singular (`decide2.py`): the 140 of chart A (`decide2.txt`) and the 168 of the
  quadrupole charts (`decide2_quad.txt`); all agree.

What stays a hand step:
- the chart list (xz, x, z; the five tie planes; the quadrupole charts);
- the box: every vertex of the arrangement lies inside it (Cramer bound, with a common denominator for rational
  planes), and every line passes through it, so every cell meets it;
- the face lemma of §1;
- the cross-chart logic of §3.

Each is a few lines. The decisions of the 161 cells are not stored as cofactors; they are recomputed (about 40 s).

## 7. Structure (graded: heuristic, with the computation as evidence)

- The pole types are the tropical geometry of five rows. (i), (ii), (iii) are the cells $d=0$, $d=1$, $m=d=1$; the
  spin orders are the breakpoints $\{0,1\}$ of the $w$-line; $R\in\{1,2,\tfrac43\}$ and the type-(iii) residues are
  roots of the initial forms. Of the 157 + 41 cells, 140 are excluded by finite algebra of the initial forms alone.
- The only non-generic phenomenon is the **cancellation of a Frenet quadrupole** ($c_0d_0=0$): there the initial
  forms vanish on a component, and the right coordinate is the quadrupole itself. It is one mechanism (seven cells,
  a broken line in exponent space), and one modification decides it. The same factor $c_0d_0$ is the pivot of $D_e$.
  This is why solved residuals create spurious branches on $c_0d_0=0$ (M157; alt3's $W_0=\pm2X_0$), which the raw
  rows exclude at leading order.
- Curves and surfaces share the cones (the polygons do not see the residue derivation) and differ in the residue
  rules: rigid $\ell_k\to k!(d/2)^kL^{k+1}$, $Z_j/Z\to\prod(w-1+sd)L/2$ on curves; free residues at a tangent prime.
  This is the reason the surface closings need the derivation (§5.2).
- Rows: $H_{30},H_{40}$ (and so $H_{44}$'s breakpoint $w=\tfrac12$) play no role in the case split at $h_F\ne0$; the
  level-5 rows enter only through $W_{30},W_{31}$ and through the certificates' finite orders.

## 8. What failed, limits, the format

- **The fan is not a certificate in M155/1.** M155/1 certifies one chart and, with clause P, one first exponent; it
  has no step for "these cells cover exponent space" or for symbolic-exponent faces on a cell. Needed: a chart kind
  "fan" with (a) the list of cells as signatures with exact hulls, (b) the stored pieces of each plane, so the
  checker reruns the tiling check of §6, (c) per cell a stored Gröbner certificate (cofactors) or rational-root
  certificate. I did not write it.
- **Raw $W_{11}$ is not expressible in M155/1** (basic residuals: R0..R7 and $D(y)-D_y$; $W_{11}$ only through the
  solved $D_e$, and clause T(iii) allows no division by $c,d$). Where the pivot $c_0d_0$ of $D_e$ vanishes, the
  certificates carry extra branches (alt3's $W_0=\pm2X_0$ at type (iii); the raw-row fan excludes these points at
  leading order). The certificates remain valid
  (every branch is closed), so regenerating them is not needed for soundness, and I did not regenerate them. A raw
  basic residual `W11` (from X64/X73's files, cleared by $c^md^nt^g$) would remove the artifact.
- **Surfaces:** no surface certificate (§5.2: the chart kind is missing). The pole cones II and Lo are not
  computed. They need the orders of $x$ and $\ell$ at a tangent prime and the residue rules for their jets there,
  and I did not set these up.
- **Independence:**
  - two engines for the rows and faces in every chart (chart A: engines 1, 2; quadrupole charts: engines 2c, 3,
    with the cross-chart check passing on both);
  - two decision routes for every exclusion (Singular, sympy);
  - but one enumerator, and one engine for the surface test.
  - The quadrupole charts are also consistent with chart A at type (iii) and with M137 (U2*, B2*: every stratum
    excluded).

## 9. Unfinished runs; not done; ideas

Unfinished runs: none (every run above finished; no process of this lane is left).


- A "fan" chart kind for the checker (above): about a day; it would make [58f63063]'s case split a checked certificate.
- A second enumerator (e.g. full 3D cells by an exact LP, or M137's `cells.py` per plane): about 2 hours.
- The surface pole cones II and Lo in the same language. This needs their residue rules at a tangent prime; I
  estimate half a day.
- $h_F=0$ (out of scope): the program would need $h$ as a free variable (no dilation normalization).
