# M154 result: the case table over $t=0$, and the surfaces at $h_F=0$

7 Dec 2026. Lane M154 (candidate M146-a with X89-b). Files are in `swarm/M154/`.

## 0. Summary (most important first)

1. **The open node at $h_F=0$ is closed** (CLAIM, exact, two engines for the decisive identity, a third derivation
   from the statement's chart rows in §6): no $D$-regular prime over $t=0$ with varying centre $X$ and a spin pole of
   order $0<w<1$. Proof: `subwall.md`. It is a $3\times3$ determinant at the first transverse order,
   $$H_{40}-\tfrac{13}2H_{30}+\tfrac{215}6C_3\equiv-\tfrac23\,x^2\,tz^2 ,$$
   the first transverse coefficient of the ACCEPTED bounded-spin theorem [a5f03b8f], read where $z$ has a pole.
2. **The same proof holds at every $h_F$ and in every dimension of $S$.** At $h_F\ne0$ it replaces the heaviest
   tangent entry of the surface proof (X78 5(b), sub-square-root interval at varying centre: Taylor flow, logs and
   analytic continuation; about 100 lines plus inputs) by about 35 lines and one transcript.
3. **X89-b** ("no surface of the statement at $h_F=0$") now has every node closed (§5). Two nodes are CLAIM: the
   wall $w=1$ (the brief's first test; second derivation in §6) and the sub-wall node (this lane). All others are
   ACCEPTED. So (T) at $h_F=0$, and with it (D), hold at CLAIM level.
4. **Problem 1** (§2): one framework, one chart, one table. It is a reorganization with shared entries, not one
   uniform proof. Curve places and surface primes share the framework, the face polynomials, the two leading faces
   of the $D$-regular block and the first coefficients of type (ii). The closing arguments differ, for a reason that
   can be stated (§2.3). The surface half becomes shorter (§7); the curve half does not change.
5. **Hypotheses** (§4): after this lane $h_F\ne0$ is used in two entries only: curve type (i) (it has an ACCEPTED
   $h_F=0$ replacement) and the wall $w=1$ (X83; its $h_F=0$ replacement is the first test).

## 1. Framework and chart

- **Framework.** M152 `lemma.md` Lemma 0 at a discrete valuation $\nu$ of $\mathbb C(S)$ or a finite extension with
  $\nu(t)>0$: shift, residue derivation $\bar\partial$, multiplier $\phi$; transversal ($\bar\partial=0$), tangent
  ($\bar\partial\ne0$), $D$-regular (shift $\ge0$). Clauses E (ramification), S, G (leading forms), C (curves),
  R ($D$-regular congruences).
- **Chart.** $\beta=-\delta/2$, $T=\sqrt t$, and
  $$x=a+\tfrac{\delta}2t,\qquad \ell=-\frac{Dt}t=2(x-c-d),\qquad z=2(c-d)-\beta t,\qquad Dx=h_F-x^2+\beta tz .$$
  (Checked against `statements/invariant_curves_surfaces.md`: $Dx=Da+\tfrac\delta2Dt$.) The thirteen polarized rows
  $C_3,W_{11},W_{30},W_{31},H_{3v},H_{4v}$ are polynomials in $T^{\pm1}$, $x$, the jets $D^j\ell$, $D^jz$, $\beta$ and the
  profiles. Orders at $\nu$, in units of $\nu(T)$: $m=-\nu(x)$, $d=-\nu(\ell)$, $w=-\nu(z)$.
- **The wall residue system** $\mathcal W_h$. At a $D$-regular $\nu$: residues $X,L$ of $x,\ell$, $\bar P$ of $Dz/z$,
  $B$ of $tz^2$, with $\bar\partial X=h_F-X^2$, $\bar\partial B=B(2\bar P-L)$, and thirteen face polynomials
  (`lane/faces_hsym.txt`, $h_F$ symbolic; generator `lane/faces_hsym.py`). On a curve $\bar\partial=0$ and
  $X^2=h_F$; on a surface at the generic prime of the $(t,x)$ projection $X$ is transcendental.

## 2. The case table over $t=0$

### 2.1 Which valuations

- **Curve.** $t$ is not constant, so $k=1/t$ has a pole on the normalization: a place with $\nu(t)>0$. Every place
  is transversal (M146 Fact 1, M152 Lemma 0(c)).
- **Surface, $t$ and $x$ algebraically independent.** $\nu$ is an extension of the generic valuation over $t=0$ of
  $\mathbb C(t,x)$; $x\in\mathcal O$ and its residue $X$ is transcendental (X84 `slope_projection.md`).
- **Surface, $x$ algebraic over $\mathbb C(t)$.** Entry A, which is not over $t=0$ (prime over $c+d=\infty$ at generic
  finite $t$). This is the one place where "one chart at $t=0$" fails. The brief asked to keep it as it is.

### 2.2 The table

"Shared" means: the same face or coefficient identity is used in both dimensions. Pointers and grades in the
columns "closed by" are from the sources (collected by a sub-agent of this lane in `lane/table_draft.md`, with
review verdicts; I read myself the files marked †).

| Entry | Condition at $\nu$ | Curve place (transversal) | Surface prime (generic over $(t,x)$) |
|---|---|---|---|
| **R** | $\ell$ and $Dx$ bounded ($D$-regular) | type (i): $X^2=h_F$, $\bar\partial=0$ | tangent, $\bar\partial X=h_F-X^2\ne0$ |
| R-lead (**shared**) | leading faces of $\mathcal W_h$ | spin-linear face $(L-2X)(3L-4X)$, trace $\bar P(X-\bar P)$ with $\bar P=wL/2$: M137 `a_proof.md`† family B | the same two faces with $\bar\partial\bar P$: `subwall.md` Step 1; X78 `logarithmic_unbounded.md`† |
| R.0 | $w\le0$ (bounded spin, $z\equiv0$ included) | $h_F\ne0$: $R\in\{1,2\}$, X75 `alt1.md` "Bounded spin". $h_F=0$: $x,\ell\to0$, M137 `b_proof.md`, X75 `alt1_zero.md`, `alt1_half.md`, `alt1_rone.md` | X78 `regular_center.md`† [a5f03b8f], all $h_F$; its first step is the identity $\Lambda$ of R.1 |
| R.1 | $0<w<1$ | closed by R-lead: $w\in\{0,1\}$ | **`subwall.md`** (this lane): $\Lambda\equiv-\tfrac23x^2tz^2$, all $h_F$ |
| R.2 | $w=1$ (wall) | $R=2$, or $R=\tfrac43$ with $\overline{tz^2}=4$: X75 `alt1.md` "Spin of order $\sqrt k$" | $h_F\ne0$: X83 `wall.md`† [1acb4528]. $h_F=0$: first test (`brief/`), §6 |
| R.3 | $1<w\le2$ ($w>2$ is impossible: level two) | excluded in the classification, M137 `a_proof.md`† family B | X78 `logarithmic_unbounded.md`† "Orders strictly greater than $\sqrt k$" [0d12eb98] 5(b), all $h_F$ at $X\ne0$ |
| **II** (**shared**) | $x$ bounded, $\ell$ has a pole larger than that of $Dx$ | type (ii): X75 `arclength.md`, `alt2.md`†; M152 `cert/curve_ii_full.json` | G-tr: the saturated foliation is transverse, the leaf is a curve germ of type (ii) ([b400eeac]†, X75 `orbit_closure.md` last section). Then see §2.4 |
| **III** | $x$ has a pole | type (iii): X75 `alt3.md` | does not occur ($x\in\mathcal O$) |
| **Lo** | $Dx$ has a pole at least as large as that of $\ell$ | cannot occur (§2.3) | X84 `slope_projection.md`† [0e11e0c0] (i): weighted residue, all $h_F$ |
| **A** | (not over $t=0$) $x$ algebraic over $\mathbb C(t)$ | – | X84 `algebraic_centre.md` [0e11e0c0] (ii), (iii), with X73 `one_slope.md`; all $h_F$ |

Every entry is closed once. All cited entries are ACCEPTED (verdicts in `lane/table_draft.md`), except: R.1 surface
(this lane, CLAIM) and R.2 surface at $h_F=0$ (first test, CLAIM). M146 Theorem 1 (surfaces over a position curve)
is not needed for exhaustiveness: if $x$ is algebraic over $\mathbb C(t)$ and $c+d$ is algebraic over
$\mathbb C(t,x)$, then $\dim S\le1$ (X84 REVIEW l. 83-86, per `lane/table_draft.md` caveat 1).

### 2.3 Why the two dimensions differ, entry by entry

- **Lo is surface-only.** On a curve $D=V\,d/dp$; if $\ell=-Dt/t$ has a pole of order $\lambda$ then $\nu(V)=1-\lambda$
  and $\nu(Dx)\ge\nu(V)>-\lambda$ for bounded $x$. So the pole of $Dx$ is strictly smaller than that of $\ell$.
- **III is curve-only** at the chosen prime, because $x$ is a coordinate of the base of the projection.
- **R.1 is surface-only.** At a transversal place the residue of $Dz/z$ is rigid ($\bar P=wL/2$), so the trace face
  fixes $w$. At a tangent prime $\bar P$ is a free element of $\kappa$ with $\bar\partial\bar P=\bar P(X-\bar P)$, which
  allows $\bar P=0$ at any $w$; the first transverse order is needed, and it is linear.
- **R.0 and R.2** use the same faces in both dimensions, but on a curve the residues are numbers and the recursion
  runs over all orders (clause C; unit ideals), while on a surface the residue curve moves and the exclusion is an
  elimination along $\bar\partial$ (X83) or a congruence recursion (X78). I see no common closing argument. The
  brief's hint (X83's scaled system has the lines $H\equiv1$, curve data, and $H\equiv0$, $h_F=0$) is correct at the
  level of the faces: `lane/faces_hsym.txt` is one file for $h_F=0$, $h_F\ne0$ and, with $\bar\partial=0$, the curve
  table. It does not give one elimination: at $H\equiv1$ the residue derivation vanishes and X83's resultant
  argument has nothing to differentiate.
- **Check of "shared"** (`lane/shared_faces.py`, `.txt`). Setting $\bar\partial=0$, $X=h_F=1$, $\bar P=wL/2$ in the same
  face file gives M137's curve table: bounded torsion $(L-2)^2(L-1)=0$; sub-wall: $(L-2)(3L-4)=0$, and at $L=2$ the
  trace is $-w(w-1)$; wall: the ideal $((L-2)(3L-4),\ (B-4)(L-2))$, i.e. $R=2$, or $R=\tfrac43$ with
  $\overline{tz^2}=4$; and the spin-free $C_3$ face is $h_{FF}+\omega_F+2\omega_G=6+\tfrac32L$, i.e. 9 at $L=2$ (the relation
  quoted from M155's brief, here from the face file).

### 2.4 Entry II for surfaces needs the first coefficients only (a reading, with an exact check)

`alt2.md` l. 28-31 states four coefficient identities "before any case split" on every type-(ii) leaf, with
$X=x(0)$ the value of $x$ at the pole: $[t^{-5}]W_{12}=-60v_1$, $[t^{-3}]W_{11}=8(3v_1z_0+z_1)$, and
$[t^{-4}]W_{12}|_{v_1=z_1=0}=12(h_F-2X^2)$. So on every type-(ii) leaf $X^2=h_F/2$. In G-tr the leaf through a
general point $p$ of the divisor has $X=X(p)$, and $X$ is not constant on the divisor. So G-tr is closed by these
three identities and the type-(ii) normal form of the leaf (`arclength.md` without its last paragraph, X75 REVIEW
addendum 2026-12-05). The long eliminations of `alt2.md` and the types (i), (iii) are then needed for curves only.
Evidence: the identities are in an ACCEPTED file; the composition is this lane's and unrefereed.

**Exact check from the statement's rows** (`lane/type_ii_first.py`, `.txt`). It reads the series of M152's generator
`swarm/M152/gen/curve_ii.py`: canonical type-(ii) chart $t=-p^2/4$, $D=V(p)\,d/dp$, $V=1+v_1p+\dots$,
$x=x_0+x_1p+\dots$, all constants symbolic. The series file is M152's cache `scratch/M152/curve_ii_eqs_7.pkl`, which
is not in the repository; a replay needs M152's generator first. Four coefficients:

- $[p^{-4}]R_1=-60v_1$, so $v_1=0$;
- $[p^0]$ of the $Dx$-equation: $x_0^2+x_1-h_F$;
- at $v_1=0$: $2\,[p^0](Dv\text{-equation})-\tfrac1{12}[p^{-3}]R_1=x_0^2-x_1$.

The sum of the last two is $2x_0^2-h_F$. So $x_0^2=h_F/2$ at every type-(ii) place, with no $\delta$, no profile
constant and no case split, at every $h_F$ (at $h_F=0$: $x_0=0$). Exact over $\mathbb Q$, internally checked; it
agrees with `alt2.md`.

## 3. The new entry

`subwall.md`: statement, Lemma 1 (precision of the faces when $\nu(z)<0<\nu(tz^2)$), Steps 1-3, remarks,
reproduction. Evidence: CLAIM. Engine 1 (`own_engine.py`): `lane/subwall_first.txt`, `lane/subwall_first_h.txt`.
Engine 2 (X78 `regular_transverse.py`): `lane/subwall_engine2.txt`. Parity fact (F1): `lane/supports.txt`,
`lane/supports_h.txt`. The identity on X78's own stratum is in the ACCEPTED `swarm/X78/regular_check.txt`
("parabolic first transverse H4-H3-C3 = -8/3*x^2*Y^2"). What is new is (i) Lemma 1: for $0<w<1$ every other term of
$C_3,H_{30},H_{40}$ has valuation above $\nu(tz^2)$; (ii) the stratum with $\ell_{GG},m_{GGG}$ free; (iii) the
derivation of $\bar\ell=2X$ from the spin-linear face instead of X75's cubic.

## 4. Hypothesis ledger

$\delta\ne0$ is $\beta\ne0$ in the chart. "Used" means the proof fails or is not written without it.

| Entry | $\delta\ne0$ | $h_F\ne0$ |
|---|---|---|
| Framework (M152 lemma, M146 §1) | no | no |
| Classification of curve places (M137 (A)) | yes ($\beta=1$ by dilation; $z$ is defined with $\beta$) | no |
| R.0 curve | yes | yes at $h_F\ne0$ ($X^2=h_F$ normalizes $X=1$); the $h_F=0$ branch is separate and ACCEPTED |
| R.2 curve | yes | yes (same file); $h_F=0$: corner $r=1/4$ of the $h_F=0$ branch |
| R-lead, R.1 curve | yes | no |
| R.0 surface [a5f03b8f] | yes ($\beta h_F=0$; at $h_F=0$: $W_{30}=-32\beta^3t^3$) | no |
| R.1 surface (`subwall.md`) | only to define $z$ and for level two; the three linear forms contain no $\beta$ | **no** |
| R.2 surface | yes ($\beta T$ columns of the transverse minor) | X83: yes (lengths rescaled by $\sqrt{h_F}$; $H=h_F/X^2$ transcendental). First test: written for $h_F=0$ |
| R.3 surface | yes | no at $X\ne0$ |
| II curve (type (ii)) | yes (the certificate's only guard) | no |
| II surface (G-tr) | through the type-(ii) identities | no |
| III curve | yes | no |
| Lo | yes ($-40\beta-52xP$; $-160\beta B/3$) | no |
| A | yes ($\beta C=0$) | no |

So: $\delta\ne0$ is used everywhere outside the framework. $h_F\ne0$ is used in the curve entries R.0, R.2 (with
ACCEPTED replacements at $h_F=0$) and in X83's wall proof (replacement: first test). Before this lane it was also
used, essentially, in R.1 surface (X78: "S_0 varying forces h = 0", continuation to $X_*=\pm\sqrt{h_F}$).

## 5. No surface of the statement at $h_F=0$ (X89-b)

Let $\delta\ne0$, $h_F=0$, $S$ a surface of the statement.

1. If $x$ is algebraic over $\mathbb C(t)$: excluded by A (X84 `algebraic_centre.md`, with X73 `one_slope.md`;
   ACCEPTED, $h_F$ enters as a parameter only).
2. Otherwise take $\nu$ over the generic point of $t=0$ of the $(t,x)$ projection; $X$ is transcendental.
   - $\ell$ has a larger pole than $Dx$: G-tr, excluded by [b400eeac] with the curve table (ACCEPTED, all
     constants), or by §2.4.
   - $Dx$ has a pole at least as large: Lo, X84 `slope_projection.md` (ACCEPTED, uniform in $h_F$).
   - Both bounded: $\nu$ is $D$-regular. Then $x,\ell\in\mathcal O$, $w\le2$ (level two), and
     - $w\le0$: [a5f03b8f] (ACCEPTED, all $h_F$);
     - $0<w<1$: `subwall.md` (**CLAIM**, this lane);
     - $w=1$: the first test, `brief/` (**CLAIM**; §6);
     - $1<w<2$ and $w=2$: X78 5(b) by-products (ACCEPTED; needs $X\ne0$, true here).
3. X83's "$X=0$" nodes do not arise ($X$ transcendental).

With X89 ((T) at $h_F=0$ reduces to surfaces: N = 0 [866bc8b6], dominance [5d4db2d5], X89 REVIEW v6) this gives (T)
at $h_F=0$, and by M144 REVIEW verdict 5 (accepted in outline) (D). **Grade of the composition: CLAIM**, resting on
the two CLAIM nodes above. A referee should read `subwall.md` (short) and the first test.

## 6. The wall $w=1$ at $h_F=0$: second derivation, and the sub-wall identity from the chart rows

Done by a fork of this lane (same context, own engine; "internally checked", not independent in the referee's
sense). Everything is in `lane/second/`; `lane/second/README.md` has the table of steps and the replay commands. I
replayed its ten comparison and conclusion scripts and `subwall_chart.py`: the transcripts reproduce (33 s).

**Engine and rows.** `lane/second/chart_engine.py`: truncated Laurent series in $T$ over python-flint, with its own
parser. Rows: the statement's `swarm/M146/attach/rows/field.txt` ($A$, $D_e$) and `rows_jet.txt` ($R_0..R_7$), with
the dictionary of §1 ($c,d=\pm Z/(4T)+(x-\ell/2)/2\pm\beta T^2/4$, $r_j=Q_j/c$, $Q_{j+1}=(D-\sigma)Q_j$). It does not
read `own_engine.py`, X64 `C3.txt` or X73 `res_L45.json`. Algebra: Singular Gröbner bases over $\mathbb Q(b)$ and
$\mathbb Q$, python-flint gcds, exact determinants; no resultants. **Limits:** the chart rows and the raw rows are
two reductions of the same source polynomials, so this is independent from the reduced equations on, not from the
source; and the fork had read `own_engine.py` before writing its engine.

**The first test, step by step (all exact over $\mathbb Q$; no disagreement):**

| Step of the first test | Second derivation | Transcript |
|---|---|---|
| The 13 faces at $h_F=0$ (and at $h_F=1$ against X83's file) | rebuilt from the chart layers: 13 of 13 identical polynomials. $C_3=8f(E_1)$, $W_{30}=2f(R_1)$, $W_{31}$ = next layer of $T^2R_2-R_1$, $H_{30}=\tfrac43f(R_0)+\tfrac B2(C_3+W_{11})$, $H_{4v}$ = polarizations of $R_3..R_7$ ($E_1$: the $A$-equation $r_2+s_2=2A$, $E_2$: $D\eta=D_e$) | `compare_h0.out`, `compare_h1.out`, `compare_H.out` |
| Reduced system $N=F\,G_0$, $J$, the field on $(b,l,p)$ | equal (all ratios 1) | `reduce_own.out` |
| Moving $b$ impossible (first test: resultants of degree 30 and 530) | Gröbner basis over $\mathbb Q(b)$ is $(1)$: on $F$ for $(F,J,EJ)$, on $G_0$ already for $(G_0,EG_0,J)$; controls without the derivatives are not units (vdim 4, 8) | `conclude_own.out`, `controls_own.out` |
| Constant $b\notin\{0,1,4\}$ | $(N,J,2Ep-El)$ at $p=l/2$ with the guard inverted is $(1)$ over $\mathbb Q$ | `conclude_own.out` |
| $B=1$: nothing; $B=4$: $L=\tfrac43X$ and $L=4X$ | the same (gcd in $\mathbb Q[l]$; at $B=4$ the faces of $W_{30},W_{31}$ vanish identically and the survivors come from $J$ and the fixed-point condition) | `special_own.out` |
| Profile strata of the two survivors | equal ideals (both inclusions), dimension 3 | `strata_own.out` |
| First transverse order: rank 8 for all free profiles | rank 8, both survivors, both signs of $Z$; the ideal of rank $<8$ in $\mathbb Q[\omega_G,\ell_{GG},m_{GGG}]$ is $(1)$; eight row types equal the first test's | `transverse_own.out`, `compare_transverse.out` |

Not recomputed: the first test's two resultants themselves (the Gröbner route replaces them). **Grade of the
$w=1$ node at $h_F=0$: still CLAIM** (two derivations inside one lane and its brief), but now with two engines from
two reductions of the rows and two elimination routes.

**The sub-wall identity from the chart rows** (`lane/second/subwall_chart.py`, `.txt`; exact over $\mathbb Q$). From
$E_1$, $R_0$ and $R_3..R_7$ alone, at $h_F=0$:
- the spin-free parts at $\ell=2x$ generate the stratum ideal of `subwall.md` Step 2 (both inclusions);
- first order in $(n_0,n_1,B)$: $8E_1$, $\tfrac43R_0$ and $H_s=\sum_jT^{2j}R_{3+j}$ give exactly the three linear
  forms of `subwall.md` Step 3; determinant $-2X^3/9$;
- **each single level-five row of the statement closes the node:**
  $R_{3+j}+c_j(-13R_0+430E_1)\equiv-c_jX^2B$, $c_j=\tfrac1{24},\tfrac16,\tfrac14,\tfrac16,\tfrac1{24}$;
- parity: for $E_1$, $R_0$, $R_3..R_7$ every term of $T$-layer 1 has odd $Z$-degree, so Lemma 1 holds for the chart
  rows as well. (In $R_0,R_3,R_4,R_6,R_7$ layer 1 also has terms without $\beta$; this does not matter for Lemma 1.)
- Not rederived there: the base $\bar\ell=2X$ and the trace; the chart's $C_3,W_{11},W_{30},W_{31}$ faces are identical
  polynomials to engine 1's, so Step 1 is the same computation.

## 7. Page count against the present proofs

Lines and words of the present proof files (`wc`, from `lane/table_draft.md`; about 450 words a page):

| Part | Lines | Words | Pages |
|---|---|---|---|
| Curves at $h_F\ne0$ (`a_proof`, `alt1` l. 1-186, `arclength`, `alt2`, `alt3`) | 585 | 6281 | 14 |
| Surfaces (X84, X83, X78 5(a), 5(b), C8, `regular_center`, `regular_position_prime`, `one_slope`, [b400eeac]) | 715 | 13486 | 30 |
| Together (the proof map counts about 1450 lines of 120 characters) | 1300 | 19767 | 44 |

With this lane's table:

| Change | Lines | Words |
|---|---|---|
| C8 not needed at transcendental $X$ (M153's pruning, not this lane's): `stationary_wall.md`, `wall_exceptional.md` | $-106$ | $-2745$ |
| R.1 surface: X78 `logarithmic_unbounded.md` l. 39-68 and `bounded_speed_divisor.md` (5(a), used only inside it at varying $X$) | $-106$ | $-3286$ |
| R.1 surface: `subwall.md` (statement, Lemma 1, Steps 1-3) | $+60$ | $+900$ |
| Surfaces after | about 565 | about 8350 |
| Curves after | 585 | 6281 |

So: curves unchanged; surfaces about 21% fewer lines and 38% fewer words than now (30 pages to about 19), of which
this lane's own part is the R.1 replacement (about 46 lines, 2400 words net). The surface half then contains no
Taylor flow, no logarithms and no analytic continuation (M152 clause F is not used). The one-table form does not
shorten the curve half, and the total (about 1150 lines) stays above 1000. The honest answer to "is it shorter" is:
by about 12% in lines and 26% in words, all of it in the surface half.

## 8. What failed or was not done

- **One closing argument for curves and surfaces: no.** Scope: I looked for a common exclusion in the $D$-regular
  block (R.0, R.2). The faces are common, the closing arguments are not (§2.3). What might still work: for R.2, a
  proof of the curve wall ($H\equiv1$) as the stationary points of X83's scaled field together with its normal
  bundle; I did not try it.
- **A certificate in M152's format for R.1: not done.** The congruence chart has one uniformizer with integer
  orders; R.1 has two independent small elements ($1/z$ and $tz^2$) with a real ratio of orders, and the argument is
  a rank statement modulo $\mu$. It would need a new chart kind ("two-scale congruence").
- **First idea, abandoned:** expansion of the wall system in the two small parameters $\sigma=\beta/z$ (order $w$)
  and $B=tz^2$ (order $2-2w$), with a crossover at $w=2/3$. It is not needed, because the even rows $C_3,H_{30},H_{40}$
  contain no pure $\sigma$ terms. My first estimate of the precision of the faces was wrong for the odd rows (their
  $\beta$-terms sit at relative order $w$, not $3-w$); `lane/supports.txt` corrected it. The proof uses the odd rows
  only through their leading faces.
- **Constant centre.** The determinant is $-2X^3/9$; at $X=0$ ($h_F=0$) nothing is shown. Those nodes stay open in
  X83's tree and are not needed here.
- **The optional rewrite of `algebraic_centre.md`:** not done.

## 9. Ideas not pursued

- **R.0 and R.1 with one leading step, as a certificate.** For every $w<1$ the spin-free faces of $C_3$ and
  $W_{31}$ hold. $C_3$ gives $\bar\partial L=c(X,L)$, linear in $L$; inserted in $W_{31}$ it gives a cubic $G(X,L)=0$
  (X75's mixed cubic, `regular_position_prime.md`, 138 lines, the largest remaining input of the surface $D$-regular
  block). The condition that a root of $G$ satisfies $\bar\partial L=c$ is $\operatorname{Res}_L(G,\ G_X(h_F-X^2)+G_Lc)\equiv0$
  in $X$: a finite computation in $(\omega_F,h_{FF},h_F\omega_G,h_F)$ from `lane/faces_hsym.txt`, which would replace
  the elliptic argument and give $\bar\ell=2X$ for bounded spin and sub-wall at once. One to two hours.
- **A shorter wall proof at $h_F=0$.** At $h_F=0$ the stratum of Step 2 is forced also at the wall if one first
  shows $L=2X$ or $L=\tfrac43X$ there; then the even $H$-rows are linear in few unknowns. Half a day.
- **§2.4 as a certificate:** the four coefficients are computed (`lane/type_ii_first.py`). Missing: a certificate in
  M152's format (a short prefix of `swarm/M152/cert/curve_ii_full.json` with the conclusion $2x_0^2=h_F$ instead of
  the unit ideal), and a referee's reading of the step "the leaf through a general point of the divisor is such a
  place with $x_0=X(p)$" in [b400eeac]. Under one hour.
