# M155 result: the checker for the leaves; rows 1 and 2 (X75 alternatives 1 and 3) exact over $\mathbb Q$

Lane M155, 7 Dec 2026, 09:20-13:20, cores 6-11. Everything below is **internally checked**: one checker
(`check.py`, a copy of M152's accepted checker with additions), generators of my own and of a fork of mine, negative
controls that fail as they must (25 rule controls, three per certificate). The referee should read
`lemma_addendum.md` (clauses T, P) and the new checker code listed in `FORMAT_M155.md`.

**M155-a (7 Dec, 16:20-17:05, cores 0-3): the referee's fixes, nothing new.** Internally checked.
- `check.py` closes the referee's fail-open rules (M155 REVIEW verdict 3):
  - X1: `normalize` and the `dilation`/`normalize` splits in a first-exponent chart need weight 0 for $\rho$;
  - X2: a first-exponent branch ends only with `exponent_identity`, `unit` or `open` (no `identity`);
  - X3, X4: a symbolic leading value is neither a constant nor shared with another series.
- The referee's nine probes (`review/exploits_m155.py`) are now controls X1-X7 in `controls_m155.py`. X1-X4, X5b, X6
  and X6b FAIL; X5 ($q^{31}$ beyond every declared coefficient) and X7 (a duplicated minors row) PASS, as the
  referee says they should.
- Texts corrected: errors 1-3 here (§0, §1.5, §2), with M157 REVIEW's reading of error 1; the `stratum` and
  `case_split` of `cert/alt3_first_exponent.json` (and `gen/row2/fe_cert.py`); `lemma_addendum.md` l. 102
  ($D(p)=p^{1+\kappa}\Phi$); `FORMAT_M155.md` §3 (the new rules, and why dilations are sound only at weight 0).
- Reruns with this checker:
  - all twelve certificates PASS, 1.1-10.9 s, at most 0.89 GB (`work/check_all_m155.txt`);
  - `controls_m155.py --certs`: 67 of 67 ok, that is 58 as before plus the 9 probes (`work/controls_m155_final.txt`);
  - M152's controls: 83 of 83 ok, including 35 exploits (`work/controls_m152_final.txt`).
- No certificate changed except the two text fields of `alt3_first_exponent.json`. The referee counted no
  `normalize`, `dilation` or `identity` in any first-exponent tree.

## 0. Summary

- **Checker** `check.py`, format "M155/1" (reads "M152/1"). The three checker items of M152 REVIEW (second addendum)
  are closed: a genericity Jacobian, the precision cut, and no `D(...)` of an alias in a coordinate's definition.
  New: **twisted jets** (the checker builds $c_{[j]},d_{[j]}$ itself; no division by $c$, $d$, so symbolic or zero
  leading coefficients of $c,d$ are fine) and a **first-exponent chart** with the steps `minors` and
  `exponent_identity` (a symbolic first exponent $\rho$ outside a semigroup). M152's eleven certificates still PASS;
  their row and certificate perturbations and all 35 exploits of M152's `controls.py --exploits` FAIL as before
  (83 of 83, with the final checker). 25 new negative controls cover the new rules, and each of the eleven distinct
  new certificates gets three more. The referee's 9 probes were added in M155-a (67 of 67 behave as required).
- **Lemma addendum** `lemma_addendum.md`: clause T (twisted jets) and clause P (first exponent outside a semigroup
  $\Gamma\ni1$, by an exact formal-jet expansion), with proofs and the hand hypotheses of a leaf.
- **Row 1 is done: ten certificates, all PASS, exact over $\mathbb Q$, 0.9 MB in total, each checked in 1-8 s.**
  X75's alternative 1 at $h_F\ne0$, every case of the brief's table:
  - bounded spin $R=1$, $R=2$: first exponent (no non-integral exponent), then coefficients through $t^3$ generate
    the unit ideal;
  - square-root spin $R=4/3$: the first exponent forces $\rho=3$ (and $W^2=1$), then $W_0=\pm1$ and the unit ideal;
  - square-root spin $R=2$: $W^2\ne1$ (this contains X75's $Z^2\notin\{1,4\}$ and $Z^2=1$) gives integral exponents
    and the unit ideal; $W^2=1$ (X75's $Z^2=4$) gives exponents in $\langle1,3/5\rangle$, and the chart in
    $r=t^{1/10}$ with $W_0=\pm1$ closes at $r^5$ by unit pivots alone.
  So the modular check of X75's referee for alt. 1 is replaced by exact certificates in the canonical chart.
- **Checker change for row 2:** a chart key `D_shift` $\kappa$ ($D(p)=p^{1+\kappa}\Phi$; $\kappa=-1$ at type (iii),
  where $D$ has a pole); clause P's proof is unchanged (`lemma_addendum.md`).
- **Finding (no URGENT item).** Rows 1 and 2 fit the canonical chart and the eight rows. The full row set is
  stronger than X75's first-exponent tables: for square-root spin $R=2$ it removes X75's $r=3/2$ ($Z^2=1$) and the
  quadratic roots; only $W^2=1$ keeps a fractional exponent ($3/5$). X75's $g$ factors reappear only with subsets of
  the rows, and no single subset gives all of them: $\{R_0,R_1,C_3,W_{11},D_a\}$ gives $4\rho^2-8\rho+7$,
  $\{R_1,R_3,C_3,W_{11},D_a\}$ gives $(2\rho-3)(6\rho^2-10\rho+3)$ (§3.1; corrected after M155 REVIEW, error 3).
- **Row 2 is done** (by a fork of mine): two certificates, PASS, exact over $\mathbb Q$ (743 KB, 1.4 s and 10.9 s).
  At a type-(iii) pole ($t=p^2$; $x,\ell,w\sim p^{-1}$) the leading equations reproduce X73's relations and the three
  residues $T=-9,\ 583/5,\ -57904/3711$ inside one certificate tree, and also the branch $W_0=\pm2X_0$ ($S=4$,
  $T=-154$, $\omega_F=0$), which is not in X73's table (corrected after M155 REVIEW, error 1, and M157 REVIEW: the raw
  $W_{11}$ excludes it, lowest coefficient $\pm116X_0^3$; M146's set carries $W_{11}$ only through its cleared $D_e$,
  whose leading coefficient has X88's pivot $c_0d_0=(4X_0^2-W_0^2)/4$). One first-exponent step covers all leading
  data ($g(\rho)$ of degree 15, only positive rational root 5), and coefficients through $p^1$ give the unit ideal in
  five branches, including the spinning end ($\beta^2=S$) and the branches $W_0=\pm2X_0$, where the $p^{-1}$
  coefficient of $c$ or of $d$ vanishes (one Frenet quadrupole has no pole there; the function itself need not
  vanish). So the modular check at the spinning end and X75's reality argument are no longer needed.
- **Rows 3-8: not started** (time; §4).

## 1. Results

### 1.1 Checker "M155/1" (internally checked)

`FORMAT_M155.md` lists every difference from "M152/1"; in short:

| Item | Rule | Evidence |
|---|---|---|
| 1. genericity | free coordinates among $t,c,d,a$ (minus those defined from the uniformizer alone; minus $t$ in congruence charts) = number of series; every series enters; the Jacobian determinant has a nonzero **numerical** leading coefficient (forward differentiation `JSer`) | controls G1 (referee's last probe $w\to x$), G2, G3 FAIL; M152's eleven PASS (e.g. alt. 2: determinant $\tfrac12p^{-1}$) |
| 2. precision cut | exact coordinates with a field check (in practice $t$) cut to an unknown tail at $K=\max(P-v(D(p))+1,\nu(t)+1)$; all residuals recomputed in the cut chart; every declared coefficient must stay within precision | enforced in every Laurent and first-exponent chart; all certificates (M152's eleven, my twelve) PASS with it |
| 3. aliases | in a coordinate's definitions `D(...)` only of a coordinate name | controls A1 (`cc = c`), A2 (D of a series) FAIL; A3 (helper `Dc = D(c)`) PASSes as it should |
| twisted jets | `jets: "twisted"`; residual = scale $\cdot c^md^nt^g\cdot$ basic, the checker converts and fails on a negative exponent | T1-T6 FAIL; cross-check: the checker's equations equal the brief writer's independent engine, 44 of 44 (`gen/compare_brief.py`) |
| first exponent | `kind: first_exponent`: exact formal jets, `name[m*]`, `name[rho]`, `minors`, `exponent_identity` with `semigroup`; `D_shift` (row 2); the PASS line prints the semigroup proved on each branch | P1-P13 FAIL (P11, P12: the real $W^2=1$ branch with a wrong semigroup; P13: alt. 3 without `D_shift`) |
| M155-a (review X1-X4) | first-exponent charts: dilations only with $\rho$ of weight 0; branch ends `exponent_identity`/`unit`/`open`; leading symbols not constants, not shared | the referee's X1-X4, X5b, X6, X6b FAIL; X5, X7 PASS (sound) |

Transcripts (M155-a checker): `work/controls_m155_final.txt` (67 ok), `work/controls_m152_final.txt` (M152's eleven
certificates as is, their row and certificate perturbations, 35 exploits: 83 ok), `work/check_all_m155.txt` (all
twelve M155 certificates, PASS lines with counts, wall time, memory). `controls_m152_copy.py` is M152's `controls.py` with two paths pointed at
M152's directory.

### 1.2 Lemma addendum (internally checked; for the referee)

Clause T: on $U=\{tcd\ne0\}$, $r_j=c_{[j]}/c$, $s_j=d_{[j]}/d$ at the true jets; every row and $D(y)-D_y$ times a
monomial in $c,d,t$ is a polynomial in $t,c,d,a,Dt,Da,c_{[j]},d_{[j]}$. Clause P: if some exponent of a series lies
outside $\Gamma$, the first one, $\rho$, makes all maximal minors of the first-variation matrix vanish at the leading
data; a $g(\rho)$ in the ideal with no positive rational root outside $\Gamma$ proves all exponents in $\Gamma$. The
formal order must be computed with the jets as independent symbols: a valuation bound from the series alone is too
low for square-root spin (all rows gave $0=0$; §4). Clause P allows $D(p)=p^{1+\kappa}\Phi$ for any fixed integer
$\kappa$ (the formal orders stay integral); row 2 uses $\kappa=-1$.

### 1.3 Row 1 certificates (all PASS, exact over $\mathbb Q$, internally checked)

| Certificate | Case | Chart | Closing | Size | Check |
|---|---|---|---|---|---|
| `alt1_R1_first_exponent.json` | bounded spin $R=1$, $w_0$ free | first exponent, $p=t$ | 5 pivots, 74 minors, $g=(\rho-2)(35\rho^2+4)$, 2 cofactors | 5.5 KB | 1.1 s |
| `alt1_R2_first_exponent.json` | bounded spin $R=2$, $w_0$ free | first exponent, $p=t$ | 4 pivots, minors, $g=\rho(\rho-1)(2\rho+1)$, 2 cofactors | 5.5 KB | 1.1 s |
| `alt1_R1_finite.json` | $R=1$, through $t^3$ | Laurent, $t=p$ | fork: 17 pivots, 4 derived pivots (lincomb), split $q=48w_0^2+13w_0\delta-246$; $q=0$: 9 resultants, gcd $(\delta-36)^2(\delta+36)^2$, split; 3 lifts | 391 KB | 1.7 s |
| `alt1_R2_finite.json` | $R=2$, through $t^3$ | Laurent, $t=p$ | fork: $D_a[1]/\delta$ gives $w_0=0$; 15 pivots, one lift (9 cofactors) | 268 KB | 1.3 s |
| `alt1_R4_3_sqrt_first_exponent.json` | square-root spin $R=4/3$ | first exponent, $t=q^2$, $W_t=qw$ | 4 pivots, minors, $g=\rho-3$ (7 generators) | 8.1 KB | 1.8 s |
| `alt1_R4_3_sqrt_finite.json` | $R=4/3$, integral in $q$ | Laurent, $t=q^2$ | pivots; $W_{11}[-1]/W_0^3\propto W_0^2-1$; split $W_0=\pm1$; pivots leave univariate quadratics in $\delta$; 2 tiny lifts | 9.6 KB | 8.2 s |
| `alt1_R2_sqrt_first_exponent.json` | square-root spin $R=2$ | first exponent, $t=q^2$ | split $W^2-1$: $=0$: $g=(\rho-3)(5\rho-3)(\rho-2)^2$, semigroup $\langle1,3/5\rangle$; $\ne0$: split $4W^2-1$: $=0$: $g=\rho-2$; $\ne0$: $g=\rho(\rho-1)(\rho-2)(\rho-3)(4\rho^2-8\rho+7)(6\rho^2-10\rho+3)$ from two minors (`gen/sqrt_res.py`) | 67 KB | 2.2 s |
| `alt1_R2_sqrt_finite_W2ne1.json` | $R=2$, $W_0^2\ne1$, integral in $q$ | Laurent, $t=q^2$ | 21 pivots, one lift (7 cofactors, 865 terms) | 111 KB | 5.9 s |
| `alt1_R2_sqrt_finite_W0p1.json`, `..._W0m1.json` | $R=2$, $W^2=1$, $W_0=\pm1$ | Laurent, $t=r^{10}$, exponents in $\langle3,5\rangle$ (coefficients at $r^1,r^2,r^4,r^7$ zero) | 26 unit pivots leave the constants $R_3[5]=-1/9,\dots$; unit with one cofactor | 8.4 KB each | 3.7 s |

The certificates' `case_split` states the hand steps and inputs: [58f63063] (X73's pole table: type (i), the spin
values $R\in\{1,4/3,2\}$, bounded or square-root spin; not regenerated, row 5), $h_F\ne0\Rightarrow X\ne0$ ($D_a$ at
order 0 is $X^2-h_F$ in all three charts; `work/check_X.txt`), the dilation normalizing $X=1$, the Hensel choice of
the uniformizer, and the link "first-exponent PASS $\Rightarrow$ the next chart" (§1.2 of `lemma_addendum.md`).
How the case tree closes:
- bounded spin: first exponent (integral) $\Rightarrow$ finite, for $R=1,2$;
- square-root spin $R=4/3$: first exponent ($\rho=3$) $\Rightarrow$ finite ($W_0=\pm1$ inside);
- square-root spin $R=2$: first exponent with $W^2=1$ / $W^2\ne1$ $\Rightarrow$ `_W2ne1` (hypothesis
  $W_0^2\ne1$) and `_W0p1`, `_W0m1` ($W=\pm1$ by hand; exponents in $\langle1,3/5\rangle$).

All transcripts: `work/check_all_m155.txt` (PASS lines with counts, wall time, memory).

### 1.4 Controls of the new certificates (internally checked)

For each of the eleven distinct certificates (the two $W_0=\pm1$ files are the same up to a sign): as is PASS; the
row $R_1$ perturbed by $t^{-1}c^3$ FAILs; the first stored cofactor $+1$ FAILs (`work/controls_m155_final.txt`). The row
perturbation $a^2h_F$ of $R_0$ (order above the formal order) and $R_2$ in the $R=1$ first-exponent certificate
(a row its closing does not use) do not change the result, as expected; the controls use a term that reaches the
data the closing uses.

### 1.5 Row 2: X75 alternative 3, pole type (iii) (PASS, exact over $\mathbb Q$, internally checked; a fork's work)

| Certificate | Chart | Closing | Size | Check |
|---|---|---|---|---|
| `alt3_first_exponent.json` | first exponent, $t=p^2$, $x=X/p$, $\ell=M/p$, $w=W_t/p$, $D(p)=-M/2$ (`D_shift` $-1$); leading values $X_0\ne0$, $M_0$, $W_0$ symbols | 5 pivots on leading equations ($M_0=-2X_0$, $\omega_F=10W_0^2-40X_0^2$, $\ell_{FG}$, $m_{FGG}$, $m_{GGG}$: X73's relations), one `lincomb`, the minors, one identity: $g(\rho)$ of degree 15 from the minor of rows $C_3,W_{11},D_a$; only positive rational root 5 | 427 KB | 1.4 s, 0.12 GB |
| `alt3_finite.json` | Laurent, $t=p^2$, integral exponents | coefficients through $p^1$; the leading factor $W_0(W_0-2X_0)(W_0+2X_0)(16W_0^2-64X_0^2+29)$ of the row $W_{11}$ of M146's set (= M146's cleared $D_e$; the factor $c_0d_0$ is X88's pivot, M157 REVIEW) split: $W_0=0$: $R_1-R_2\propto(9X_0^2+1)(583X_0^2-5)$, two lifts (2.3, 3.7 KB); $W_0=\pm2X_0$ (the $p^{-1}$ coefficient of $c$ or $d$ vanishes): a constant or two small equations; spinning end: `lincomb` gives $57904X_0^2+3711$, `reduce` modulo both quadratics, pivots, lift (109 KB; 2.5 MB without the reduction) | 316 KB | 10.9 s, 0.89 GB |

Dictionary (from (R1) of `statements/N_proof_nodes.md`, input): $x=a+\delta t/2$, $\ell=-Dt/t=2(a-c-d)+\delta t$,
$T=1/X_0^2$, $S=W_0^2/X_0^2$. The leading equations of M146's twelve residuals leave X73's three residues and the
branch $W_0=\pm2X_0$ ($T=-154$, $\omega_F=0$), which the next order excludes (`alt3_finite.json`, at $p^{-2}$). It is
not in X73's table because the raw $W_{11}$ excludes it at the lowest order (M157 REVIEW); M146's set has $W_{11}$
only through $D_e$, whose leading coefficient carries the pivot $c_0d_0$. (Corrected after M155 REVIEW, error 1.)
X75's indicial gcds ($\lambda-5$ at $T=-9$, $1$ at $T=583/5$) agree with the root 5. Hand steps in `case_split`: the
type-(iii) normal form of [58f63063] (poles of $x,\ell,w$ of order $\nu(t)/2$, $T\ne0$; not regenerated, row 5) and
the Hensel choice $p=t^{1/2}$. Transcript: `work/row2/check.txt`; reproduction: §8.

## 2. Coverage table (M152 `result.md` §2, updated)

"Regenerated" means a certificate in the canonical chart that a checker passes ("M152/1" or "M155/1"). Rows 1-8 of
the M155 brief are marked.

| Leaf | Clauses | Chart | Closing step (original → here) | Certificate | Status |
|---|---|---|---|---|---|
| [58f63063] pole type (i) (brief row 5) | E, S, C | Laurent | M137 faces / lex GB → – | – | not done (input of row 1) |
| [58f63063] pole type (ii) (row 5) | E, C | type-(ii) normal form | M137 → – | – (input of `curve_ii_full.json`) | not done |
| [58f63063] pole type (iii) (row 5) | E, S, G | static $(-2,1,1,1,1,1,2)$ | M146 §6.4 | `static_M146_6.4_scaling.json` (M152) 4 KB | first constraints PASS; the relations for $\omega_F,\ell_{FG},m_{FGG},m_{GGG}$ and the three residues $T$ (with the extra branch $W_0=\pm2X_0$, closed at $p^{-2}$) now come out of the leading equations inside the row-2 certificates; the valuations of the normal form stay input |
| [c398917b] $h_F\ne0$, alt. 2 (and all $h_F$) | E, C, S | Laurent $t=-p^2/4$ | (M152) pivots, eliminations, resultants, gcds | `curve_ii_alt2.json`, `curve_ii_full.json` (M152) | **PASS** (also under "M155/1") |
| **[c398917b] alt. 1 to its $h_F=0$ split (row 1)** | E, T, P, C | first exponent / Laurent in $t$, $t^{1/2}$, $t^{1/10}$ | X75: first-exponent tables, unit ideals (referee: mod 2 primes) → minors and $g(\rho)$ with stored cofactors; pivots, factor splits, stored lifts, resultants, gcds (exact over $\mathbb Q$) | ten files, 0.9 MB (§1.3), 1-8 s each, < 210 MB | **PASS, all cases** |
| **[c398917b] alt. 3 (row 2)** | E, T, P ($\kappa=-1$), C | first exponent / Laurent, $t=p^2$, $x,\ell,w\sim p^{-1}$ | X75: indicial gcds over $\mathbb Q[\lambda]$, order-3 recursion (spinning end mod primes), reality → leading equations, one $g(\rho)$, five-branch unit ideal through $p^1$ (exact over $\mathbb Q$) | `alt3_first_exponent.json` 427 KB, `alt3_finite.json` 316 KB; 1.4 s, 10.9 s | **PASS, all three residues** |
| [c398917b] arclength lemma | E, C | Laurent | X75 | – | not done |
| [a5f03b8f] (row 3) | E, R | congruence chart | $t$-adic recursion to $n=3$ | `dreg_a5f03b8f_first.json` (M152) 5 KB | first step PASS (also under "M155/1"); rest not done (time) |
| [1acb4528], [0d12eb98] 5(b) (row 4) | E, G, R, F | $D$-regular, moving centre | resultants over $\mathbb Q(b)$, 9×9 minor | – | not done (time) |
| [90f798f4] (row 6) | E, S, C | places over $x=\infty$, $t$ constant | top forms, resultant | – | not done (time) |
| [0e11e0c0] (i), (iii), one-slope (row 7) | E, S, G, R | surface | Newton polygon, 3×3 determinants | – | not done (time) |
| [866bc8b6] (row 8) | S | Newton polygon in $(z,h)$ | X89 `verify.py` | – | not done (time) |
| [5d4db2d5] M148 Prop. 2, Prop. 3 | S, E | static | (M152) | 7 files (M152) | PASS (also under "M155/1") |
| [0d12eb98] 5(a), C8 | – | – | – | – | not needed for (N) (M153 REVIEW verdict 1); not done |

**Counts for S2-6** (from the PASS lines; "pivots" counts exact substitutions, "recomputations" counts minors,
resultants and gcds recomputed by the checker).

| Certificate | Stored identities (cofactor terms) | Recomputations | Pivots | Other stored data | Splits / branches |
|---|---|---|---|---|---|
| alt1 R1 first exponent | 1 (3) | 1 (74 minors) | 5 | – | 0 / 1 |
| alt1 R2 first exponent | 1 (3) | 1 | 4 | – | 0 / 1 |
| alt1 R1 finite | 3 (114) | 11 (resultants and one gcd) | 17 | 4 `lincomb` (multipliers, 308 KB in one), `reduce` remainders (838 terms), `divide`s | 2 / 3 |
| alt1 R2 finite | 1 (5887) | 0 | 15 | – | 0 / 1 |
| alt1 R4/3 sqrt first exponent | 1 (127) | 1 (180 minors) | 4 | – | 0 / 1 |
| alt1 R4/3 sqrt finite | 2 (2) | 0 | 39 | 1 `divide` by $W_0^3$ | 1 / 2 |
| alt1 R2 sqrt first exponent | 3 (3833) | 1 | 4 | – | 2 / 3 |
| alt1 R2 sqrt finite, $W_0^2\ne1$ | 1 (865) | 0 | 21 | – | 0 / 1 |
| alt1 R2 sqrt finite, $W_0=\pm1$ (each) | 1 (1) | 0 | 26 | – | 0 / 1 |
| alt3 first exponent | 1 (2551) | 1 (minors) | 5 | 1 `lincomb` | 0 / 1 |
| alt3 finite | 5 (922) | 0 | 38 | 1 `lincomb`, 2 `reduce` (stored remainders) | 3 / 5 |

## 3. Structure (what the work shows)

### 3.1 Square-root spin: the full rows are stronger than X75's tables

The leading data of square-root spin are $x(0)=1$, $\ell(0)=R$, $W_t(0)=W$ ($W_t=t^{1/2}w$). Eliminating everything
but $(\rho,W)$ from the leading equations and all 180 minors (`gen/alt1.py sqrt_elim`):
- $R=4/3$: $\langle\rho-3,\ W^2-1\rangle$. So $W^2=1$ is forced ($\leftrightarrow$ X75's $Z^2=4$; $Z=2W$) and the first
  exponent would be the integer 3.
- $R=2$: $\langle(W^2-1)(\rho-2)(\rho-3),\ (\rho-3)(5\rho-3)(\rho-2)^2,\ (\rho-2)(W^2-1)(16W^2-1)(5W^2-1)\rangle$. So
  $W^2\ne1$ allows only $\rho\in\{2,3\}$, and $W^2=1$ allows $3/5$ (X75's $r=3/5$ at $Z^2=4$).
- With the minors of the rows $\{R_0,R_1,C_3,W_{11},D_a\}$ only, the nonzero branch gives
  $(\rho-2)(\rho-3)(4\rho^2-8\rho+7)$, and with $\{R_1,R_3,C_3,W_{11},D_a\}$ one gets
  $(\rho-2)(\rho-3)(2\rho-3)(6\rho^2-10\rho+3)$: X75's factors. The row $R_0$ removes $2\rho-3$ ($r=3/2$, $Z^2=1$,
  i.e. $W^2=1/4$), and $R_3$ removes $4\rho^2-8\rho+7$.
- The $W^2=1$ branch keeps $3/5$ with all 180 minors. Its finite test is nevertheless trivial: in $r=t^{1/10}$
  with exponents in $\langle3,5\rangle$, unit pivots alone reach a nonzero constant at $r^5$ ($=t^{1/2}$).

### 3.2 Closing pattern (what kept the certificates small)

- **Lifts over subsets.** Singular's lift over all 188 generators of the square-root first-exponent system exceeded
  1.5 GB; over the minors of five or six rows it takes seconds. The best subsets are rows whose first variation does
  not involve the profile constants ($R_1$, $C_3$, $W_{11}$, $D_a$: only $W,\rho$, and $\omega_F+\omega_G$ in the $A$
  column).
- **Structure before lifting.** $D_a[\rho]=(2-\rho)A$, so every minor with $D_a$ is $(2-\rho)$ times a $2\times2$
  minor; $C_3$'s $(U,W)$ entries carry $(\rho-3)$. Dividing these out by hand and lifting $g_0$ in
  $\langle P_1,P_2,\text{hypotheses}\rangle$ gave 57 KB of cofactors where Singular's lift of the full $g$ gave
  1.1 MB (and 83 MB with $\rho\ne2,3$ as extra hypotheses).
- **Split on the leading factor first.** $R=4/3$, integral: a lift without the split $W_0=\pm1$ gave 32 MB of
  cofactors; with the split, pivots leave univariate quadratics in $\delta$ and the certificate is 9.6 KB.
- **Strip units after pivots.** Without `strip_units`, unit pivots with slopes $\delta^k$ produced $\delta^{3306}$.
- **The fork's closings** (bounded spin, `gen/closing/README.md`): $R=2$ needs only $t^1,t^2$ equations for the lift
  (the $t^3$ ones only pivot $x_3,\ell_3,w_3$); $R=1$ splits on $q=48w_0^2+13w_0\delta-246$ and closes $q=0$ by a
  resultant chain and a gcd.

## 4. Failures and open items (with scope)

- **First attempt at clause P** (valuation-bounded dual numbers `DSer`, $a+p^\rho b$): the formal order bound was too
  low for square-root spin (spurious poles $\sigma\sim w$ cancel only as polynomials in the jets): every row gave
  $0=0$. Replaced by exact formal jets; DSer removed from the checker. Scope: none of the certificates used DSer.
- **Rows 3-8 not started** (time). Assessed: row 3 ([a5f03b8f], X78 `regular_center.md`) needs quotient symbols
  $s=S/t$, coefficient comparison in a transcendental residue $X$ and a valuation argument ($v(Y)\ge2v(t)$); row 6
  (X73 `constant_curvature.md`) needs exponent intervals ($u\sim Ux^p$, $p$ real) and the Frenet dictionary for $t$
  constant. Neither fits the present steps without a format extension.
- **Row 2's first-exponent certificate** carries 420 KB of Singular cofactors; an explicit construction as in
  `gen/sqrt_res.py` would shrink it (not done). Its finite certificate uses coefficients through $p^1$; fewer orders
  were not tried.
- **Hand steps not regenerated** (inputs, stated in each `case_split`): [58f63063]'s pole table (type (i); spin
  values; bounded or square-root spin), $h_F\ne0\Rightarrow X\ne0$ (checked: $D_a[0]=X^2-h_F$), the dilation, the
  Hensel choice of the uniformizer, $W^2=1\Rightarrow W=\pm1$, and the link between a first-exponent certificate and
  the next chart.
- **One engine.** The generators (mine, the fork's `elim.py`) and the checker share no code with X75, but the checker
  is the only verifier: internally checked.

## 5. Unfinished runs

None. Every certificate and control run above finished with the final checker (transcripts in `work/`).

## 6. Pending cluster requests

None.

## 7. Ideas and next steps

1. **Row 5 with the same machinery.** Rows 1-2 show that leading equations with symbolic leading coefficients,
   a first-exponent step and a short finite test reproduce X73's tables (residues, spin values) inside one
   certificate tree. The normal forms of [58f63063] themselves (row 5) could be certified the same way once the
   valuation case split ($\nu(t)$, orders of $c\pm d$) is written as charts with symbolic leading data.
2. **Row 3** ([a5f03b8f] to $n=3$): the congruence chart with twisted jets (true jets for free) and the first-exponent
   step for its Puiseux exponents.
3. A **"keep the smallest of several derivations"** generator (the fork's `--best`) would bring $R=1$'s finite
   certificate from 391 KB to about 30 KB.

## 8. Files and reproduction

- Checker and docs: `check.py`, `FORMAT_M155.md`, `lemma_addendum.md`; controls `controls_m155.py`,
  `controls_m152_copy.py`.
- Certificates: `cert/alt1_*.json` (ten, row 1), `cert/alt3_*.json` (two, row 2).
- Generators: `gen/alt1.py` (charts, first-exponent certificates for bounded spin, finite dumps, `sqrt_finite`),
  `gen/sqrt_dump.py`, `gen/sqrt_lift.py`, `gen/sqrt_res.py`, `gen/sqrt_cert.py` (square-root first exponent),
  `gen/sqrt_close.py` (square-root finite closings, with the fork's `gen/closing/elim.py`), `gen/closing/` (the
  fork's bounded-spin closings, README with dead ends), `gen/compare_brief.py`.
- Row 2 generators: `gen/row2/alt3.py`, `lift.py`, `fe_cert.py`, `close_tree.py` (the fork's).
- Data for reassembly: `work/sqrt_*_lift.json`, `work/sqrt_close_*.json`, `work/sqrt_R*_steps.json`, `work/row2/`.
- Reproduction (repository root, cores 6-8):

      swarm/sw run M155 swarm/M155/gen/alt1.py fe 2              # and fe 1 -> cert/alt1_R{1,2}_first_exponent.json
      swarm/sw run M155 swarm/M155/gen/alt1.py finite 2 3 swarm/M155/gen/closing/closing_R2.json   # (and R = 1)
      swarm/sw run M155 swarm/M155/gen/sqrt_dump.py 2            # (and 4/3); then sqrt_lift.py / sqrt_res.py:
      swarm/sw run M155 swarm/M155/gen/sqrt_lift.py 2 zero rows=1,8,10,11
      swarm/sw run M155 swarm/M155/gen/sqrt_lift.py 2 nonzero rows=0,1,8,10,11 "eq=4*W^2 - 1" tag=_z
      swarm/sw run M155 swarm/M155/gen/sqrt_res.py
      swarm/sw run M155 swarm/M155/gen/sqrt_lift.py 4/3 all rows=0,1,8,10,11
      swarm/sw run M155 swarm/M155/gen/sqrt_cert.py 2            # (and 4/3)
      swarm/sw run M155 swarm/M155/gen/alt1.py sqrt_finite 4/3 8 6     # dump; then
      swarm/sw run M155 swarm/M155/gen/sqrt_close.py swarm/M155/work/sqrt_R4_3_N8_eqs.json OUT.json --pm
      swarm/sw run M155 swarm/M155/gen/alt1.py sqrt_finite 4/3 8 6 closing=OUT.json
      #   R = 2, W0^2 != 1: sqrt_finite 2 8 6 nz [closing=...];  W^2 = 1: sqrt_finite 2 24 14 r5 W0=1 (and W0=-1)
      #   row 2 (each through swarm/sw run M155): gen/row2/alt3.py fe_dump; gen/row2/lift.py x all rows=2,4,5 tag=_r245;
      #   gen/row2/fe_cert.py; gen/row2/alt3.py finite 6 1; gen/row2/close_tree.py work/row2/fin_N6_eqs.json
      #   work/row2/close_tree.json; gen/row2/alt3.py finite 6 1 closing=swarm/M155/work/row2/close_tree.json
      swarm/sw run M155 swarm/M155/check.py swarm/M155/cert/<file>.json
      swarm/M155/work/run_final.sh                                # all certificates + controls (transcripts)
      swarm/sw run M155 swarm/M155/controls_m155.py --certs CERT.json:R1_W12:ti*c^3 ...
