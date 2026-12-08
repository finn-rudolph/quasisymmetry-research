# Review of M158: the curve and surface ends at $t=0$ as one table of cones (S3-1)

Referee: Claude Opus 5.5, 7 Dec 2026, cores 0-3. I read `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md` and
the scripts in `fan/`. Then I did two things:
- **Reran the lane's §6 commands** on a copy, with outputs in `scratch/M158ref/lane/`. Every transcript reproduces
  line for line, timings aside. This covers `curve_s3`, `table`, `decide2`, `refined`, `cross_check`,
  `rows_exact_raw`, `engine2_raw`, `polar_check`, `engine3c`, `slope3c`, `refined3`, `cross_check3` and
  `surface_wline`. `rows_exact` was run at $N=26$, the lane's transcript is at $N=40$, and the sha256 is the same
  (80a721d6…). The 13 certificates all PASS with today's `swarm/M155/check.py` (commit 4534478). All of this takes
  about 4 min, plus 87 s for the certificates. Transcript: `review/lane_rerun.txt`.
- **Re-derived the curve fan independently** (`review/`), and in different coordinates. Transcripts:
  `review/runs/`.

**Summary.** The lane is right. At $h_F\ne0$, the places over $t=0$ of a $D$-invariant curve fall exactly into the
cells of the pole table [58f63063]: no cone is missing and none is extra. My own engine finds the same leaf cells
with identical profile-free ideals. It uses X88's exporter, my own curve substitution, my own enumerator, $h_F$ kept
symbolic, and two other charts. It also confirms, by a different route, that the lane's seven cancellation cells
contain no place. The curve case split at $h_F\ne0$ is now an exact, independently re-derived computation (verdict
1, ACCEPTED). It is not yet a certificate: the "fan" chart kind of §8 does not exist.

What still links the table to [c398917b]'s certificates by hand:
- the face lemma;
- the chart cover;
- the cross-chart step;
- one line per leaf (cell ⊂ the certificate's normal form);
- for type (ii), X75's arclength lemma. The fan supplies its hypotheses, not the normal form $\nu(t)=2$, $V(0)=1$.

The surface half adds no closing (CLAIM, not re-derived).

## My independent fan (`review/`)

- **Rows.** X88's exporter (`swarm/X88/raw.py`: X88's section, raw pivots) gives the raw $C_3$, raw $W_{11}$
  (`L4_W11`, not the solved $D_e$), $W_{12}$ and $W_{21}$. The lane's engines are X78's face engine (engine 1) and
  M157's `fj.py` section (engine 2). All three share only the raw files X64 `C3.txt` and X73 `res_L45.json`, the
  canonical level-4/5 rows.
- **Slope row.** $S=D(a)-D_a$ with $D_a$ from M146's `field.txt`. In chart A it equals $Dx-(h_F-x^2+\beta tz)$
  exactly (`engA.py`, `S == Sz`).
- **Polarization.** Mine is my own, in X88's section: $P_\pm=W_{12}\pm t\,W_{21}$. Any combination of rows is a row,
  so the gauge only affects sharpness, never soundness.
- **Curve substitution** (`eng.py`, `engA.py`). $T=\sqrt t$ and $D=-\tfrac\ell2\theta$. Each primary $P$ gets
  log-jets $y_P=\theta\log P\to-o_P$ and $q_{jP}=\theta^{j-1}y_P\to0$. The Riccati jets are Laurent polynomials in
  the primaries (in $c,d$ only, which are primaries in M4); in chart A, where $c,d$ are derived, each row is cleared
  by $c^{N_c}d^{N_d}$.
- **Charts and cover** (`fan.py`, `run_fan.py`).
  - **M4**: the primaries are $x,\ell,c,d$, and the linear relation $\ell-2x+2c+2d=0$ is itself a row. Sub-chart
    $x\equiv0$. Here $c,d\not\equiv0$ on $U=\{tcd\ne0\}$; $\ell\not\equiv0$ because $t\to0$ forces $t$
    nonconstant.
  - **A**: the primaries are $x,\ell,z$, with guard rows $c$, $d$ (nominal leading coefficient $\ne0$).
    Sub-charts $x\equiv0$ and $z\equiv0$.
- **Cross-chart logic.**
  - M4 decides every cell where the top set of the linear row is not $\{c,d\}$.
  - On a cell where it is $\{c,d\}$, we have $\gamma=\varepsilon>\max(m,\lambda)$ and $C=-D$, and every such
    survivor has $\gamma>0>-2$. So $z$ has order $\gamma$ with $Z=4C$, and $c,d$ have nominal order $\gamma$ in
    chart A with leading coefficients $\pm Z/4\ne0$. The place therefore lies in guarded chart A.
  - Conversely, a place with $c_0d_0=0$ in chart A lies in an M4 non-cancellation cell.
- **Enumerator.**
  - Stage 0 is a breadth-first search over closed top sets in the full exponent space, with an exact LP (own
    Fraction simplex; no plane reduction, no box).
  - Later stages refine each surviving cell exactly: 2D envelopes inside a Cramer box with an area-sum tiling
    assertion, then 1D breakpoints, then points.
- **Decisions.**
  - Singular through `qslib.singular`, with $h_F$ symbolic. The Rabinowitsch guard is
    $X\,L\,(Z\text{ or }C,D)\,\delta\,h_F\cdot$(guard polynomials).
  - A unit ideal excludes the cell. Otherwise $E_2$ is eliminated to the cell coordinates and split into prime
    components over $\mathbb Q$. A linear component becomes a sub-piece and is decided again. A nonlinear
    0-dimensional component has no rational point.
  - No decision was unfinished.
- **Coverage test** (`coverage.py`, `runs/coverage.txt`). Random rational points: generic, on every cell's hull, and
  on that hull cut by a random tie. Each point's signature path must be recorded. Results: 5731 points (A), 1342
  (Az0), 935 (Ax0), 12268 (M4), 1782 (M4, $x\equiv0$), **0 misses**.

Results (`runs/fan_*.txt`, `runs/survivors_*.txt`). Rows: $S$, $C_3$, raw $W_{11}$, $P_+$, $P_-$. Times: M4 18 s,
A 14 s, the other charts 1-3 s.

| Chart | Cells per stage | Survivors |
|---|---|---|
| A (guarded) | 49 / 52 / 34 / 21 / 17 | 10: $(0,1,w<-1)$, $(0,1,0)$, $(-1,1,w<-1)$, $(-1,1,0)$, $(0,0,w<0)$, $(0,0,0)$, $(0,0,1)$, $(1,1,w<0)$, $(1,1,0)$, $(1,1,1)$ |
| Az0 ($z\equiv0$) | 13 / 11 / 6 / 6 / 6 | 4: $(0,1)$, $(-1,1)$, $(0,0)$, $(1,1)$ |
| Ax0 ($x\equiv0$) | 13 / 5 / 1 / 0 / 0 | none |
| M4 | 105 / 84 / 57 / 51 / 51 | 45: 13 non-cancellation, all leaves; 32 with top $\{c,d\}$, all with $\gamma=\varepsilon>0$ |
| M4, $x\equiv0$ | 25 / 11 / 5 / 3 / 3 | 3, all with top $\{c,d\}$, $\gamma=\varepsilon=2$ |

$E_1$ ($h_F=1$ for display only) is identical to the lane's `table.txt` on every leaf:
- $L^2+1$, and $X-2L$ at $m=-1$;
- $X^2-1$ and $(L-X)(L-2X)^2$ (through M4's $R=2$ cells with $c_0d_0=0$);
- at the wall: $(L-2X)(3L-4X)$, $(L^2-4)(Z^2-4)$, …;
- $2X+L$ and $5247L^4+2152L^2-80$;
- $2X+L$, $14476L^2+3711$, $14476Z^2+119795$.

In M4, type (iii) $(1,1,1,1)$ gives the same three residues (`check_iii_m4.py`, `.txt`).

Only the wall $(0,0,1)$ is the chart-A image of M4's cancellation cells, so those 35 cells hold places only on the
wall. M4 has no non-cancellation survivor with $\lambda>1$. So the lane's cancellation cells ($w=d>1$) contain no
place. This is a third route, beside the lane's two quadrupole engines.

Negative controls I ran on the way (not in git; `scratch/M158ref/`):
- With the solved $W_{11}$ ($D_e$) in place of the raw row, M4 keeps 59 survivors after three rows, against 45 with
  the raw row. Some are spurious, e.g. a 2-cell at $\lambda=-1$.
- Unpolarized $W_{12}$, $W_{21}$ leave more cells.
- Chart A without the guard rows leaves the $c_0d_0=0$ components undecided.

These are M157's and the brief's warnings, seen again.

## Verdicts

### 1. The curve case split at $h_F\ne0$ (decisive): ACCEPTED

**Statement.**
- **Setting.** Complex constants with $\delta\ne0$ and $w_0h_F\ne0$; the profile constants are free. $P$ is a place
  over $t=0$ of an irreducible $D$-invariant curve in the canonical chart $U=\{tcd\ne0\}$, with $D\ne0$ on the curve.
- **Notation.** $m,d,w$ are the pole orders of $x=a+\tfrac\delta2t$, $\ell=-Dt/t$ and $z=2(c-d)-\beta t$
  ($\beta=-\delta/2$), in units of $\nu(\sqrt t)$. $X,L,Z$ are their leading coefficients. $x\equiv0$ or
  $z\equiv0$ may occur; $x\equiv z\equiv0$ forces $h_F=0$. Normalize $h_F=1$ by the dilation; my decisions keep
  $h_F$ symbolic and give the same cells.
- **Conclusion.** $P$ lies in one of the following cells:
  - **(i)** $m=d=0$, $X^2=1$, $L\in\{X,2X\}$, and $w\le0$ or $z\equiv0$;
  - **(i), the wall:** $m=d=0$, $w=1$, and $L=2X$, or $L=\tfrac43X$ with $Z^2=4$;
  - **(ii)** $d=1$, $L^2=-1$ (so $\ell^2/k\to-1$), and $w\in\{0\}\cup(-\infty,-1)$ or $z\equiv0$. Here $m=0$, or
    $m=-1$ with $x\sim X\sqrt t$ and $X=2L$;
  - **(iii)** $m=d=1$, $L=-2X$, and either $w\le0$ or $z\equiv0$ with $(9X^2+1)(583X^2-5)=0$, or $w=1$ with
    $57904X^2+3711=0$ and $14476Z^2+119795=0$.
- **The rows.** All other exponents are excluded by the faces of five raw rows: the slope row, $C_3$, the raw
  $W_{11}$ and a polarized pair of $W_{12}$, $W_{21}$. $H_{30}$ and $H_{40}$ add nothing.

**Evidence.**
- The lane: `fan/curve_s3.txt`, `table.txt`, `decide2.txt`, `refined.txt`, `cross_check.txt`, `refined3.txt`,
  `cross_check3.txt`. All rerun identically (`review/lane_rerun.txt`).
- Mine: `review/runs/` (section above). It is independent from the equations on: a second exporter and a second
  section, its own substitution, polarization, charts, enumerator and decisions. Only the canonical raw files are
  shared.

**The four hand steps of §6, checked.**
1. **Chart list.**
   - The slope groups are $\tfrac m2LX$ at $m+d$, $-h_F$ at $0$, $X^2$ at $2m$ and $-\beta Z$ at $w-2$. I re-derived
     them.
   - For $m\ne0$ all four coefficients are nonzero, so the maximum must be a tie. This gives exactly the five planes
     $d=\pm m$, $w=m+d+2$, $w=2$, $w=2m+2$.
   - $x\equiv z\equiv0$ forces $h_F=0$. The quadrupole charts are complete because $c,d\not\equiv0$ on $U$.
2. **The box.** I read `bound_box`. With a common denominator $D$, every vertex has $|p|\le2D^2a_{\max}c_{\max}$,
   below $B=4D^2a_{\max}c_{\max}+10$. Every line passes within $Dc_{\max}$ of the origin, so every cell (rays and
   strips too) meets the box.
3. **Tiling and sampling.** I read `check_tiling`, `refine` and `sample_points`. `sample_points` takes centroids,
   all vertices, and the midpoints of every sub-edge between consecutive vertices lying on an edge. So every open
   1-cell and every 0-cell of the refinement is sampled.
4. **The face lemma (§1).** It is sound with the formal orders as they stand. A group whose limit vanishes adds 0 to
   the leading sum. "None occurs" is needed for sharpness, not for soundness.
5. **Cross-chart logic (§3).** On a cancellation cell, $E_1$ gives $c_0d_0=0$ (`table.py`: Singular radical
   membership, with $d\ne0$ among the guards where $d$ is free). So one quadrupole has true order $g<d$, and the
   place is a point of chart $c$ or $d$ (or $c_0$, $d_0$) with $d>1$ and $g<d$. `cross_check` finds none.

Puiseux exponents are rational (curve places), and $D=-\tfrac\ell2\theta$ holds exactly (clause C).

**Scope.**
- Covered: $h_F\ne0$, $\delta\ne0$; poles of $k$ only ($t\to0$), not zeros of $k$.
- Not covered: the profile-dependent data of [58f63063] ($\omega_F$ values, the $h_{FF}$ formula, the six
  $h_{FFF}$, the real elliptic corollary), and $h_F=0$.

**Missing for a certificate:** the fan chart kind (verdict 9).

### 2. The lane's bookkeeping: ACCEPTED (reproduced)

The lane reports 157 + 41 cells, a coarsest deciding fan of 161, and 140 exclusions (93 unit ideal, 47 with no
rational exponent in the cell). The 21 survivors are 14 leaf cells and 7 cancellation cells. The tiling checks
pass in every plane and stage, and the coverage self-check has 0 misses. sympy re-decides all 140 exclusions (93
agree, 47 agree).

These counts belong to the lane's chart and staging; mine differ (table above). The invariant is the set of leaves,
and it agrees.

### 3. The seven cancellation cells hold no place: ACCEPTED

There are three routes, and each passes:
- the quadrupole charts in engine 2c (`refined.txt`, `cross_check.txt`);
- the same charts in engine 3 (`refined3.txt`, `cross_check3.txt`);
- my M4 chart with guarded chart A, an independent route (above).

### 4. Two engines agree key by key: ACCEPTED (reproduced)

The rerun prints "ALL ROWS AGREE" (13 rows), "POLARIZED ROWS AGREE", and equality in charts $c$ and $d$.
`engine3c.txt` ends with "DISAGREEMENT". That comes from the charts $c_0$, $d_0$ ($x\equiv0$), and result.md §3
explains it: engine 1 eliminated $x$-derivatives by the field, so the rows differ by multiples of the slope row.
That explanation is right, and both row sets are valid there.

Independence is limited, and the lane says so in §8: the raw files are shared, there is one enumerator, and decide2
works on the same dictionaries. My engine (verdict 1) supplies the missing independence.

### 5. Closings: 13 certificates PASS; cell → certificate: ACCEPTED, with two clarifications

All 13 PASS today (`review/lane_rerun.txt`; `curve_ii_full` takes 50 s, the rest 1-9 s each). I read each
certificate's `stratum`, `chart` and `case_split`:
- `alt1_R1_*`, `alt1_R2_*`: $x,\ell$ bounded with limits $X$, $RX$, and $c-d$ bounded. This contains $(0,0,w\le0)$
  and $z\equiv0$. $R$ is now supplied by the fan.
- The sqrt-spin certificates: $t^{1/2}(c-d)\to W\ne0$. This is the wall $w=1$, with $R=2$ ($W^2\ne1$, $W=\pm1$) and
  $R=\tfrac43$. They do not even need the fan's $Z^2=4$.
- `alt3_*`: $x=X/p$, $\ell=M/p$, $c-d=W_t/p$ with $W_t$ holomorphic. This contains $m=d=1$, $w\le1$ and
  $z\equiv0$.
- `curve_ii_full`: $x$ bounded, $\ell$ unbounded, $c-d$ bounded. This contains $d=1$, $m\in\{0,-1\}$, $w\le0$ and
  $z\equiv0$.

The rows column of §5.1 is right. The alt certificates use $R_0..R_7$, $C_3=D(u)-D_u$, $C_v$,
$W_{11}=D(e)-D_e$ (cleared by $c^2d^2t^2$) and $D_a$. `curve_ii_full` uses $D_a$, $D_v$, $D_e$ and $R_0..R_7$,
with $D(u)-D_u$ among its field checks.

Clarifications:
- (a) **The $m=-1$ cells of type (ii)** ($x\to0$) survive the fan but contain no place at $h_F\ne0$. After its
  pivots, `curve_ii_full` gets $h_F=2x_0^2$, and its branch $x_0=0$ is $h_F=0$.
- (b) **The type-(ii) normal form** is still a hand input. `curve_ii_full` assumes $t=-p^2/4$, $D=V\,d/dp$,
  $V(0)=1$ and integral exponents in $p$. These come from X75's arclength lemma (ACCEPTED, X75 verdict 2), whose
  hypotheses ($\ell^2/k\to-1$, bounded torsion) the fan now supplies.

### 6. alt3's branches $W_0=\pm2X_0$ are excluded at leading order by the raw rows: ACCEPTED

On $(1,1,1)$, $c_0d_0=0$ means $Z^2=(2X-L)^2=4L^2$. But $E_1$ gives
$Z^2=-119795/14476\ne4L^2=-14844/14476$, in my engine as in the lane's. At $w<1$ these branches do not arise. The
certificate closes them anyway, so it stays valid. This agrees with [58f63063]'s round-17 note.

### 7. The raw $W_{11}$ is not expressible in M155/1: ACCEPTED (reading of the format)

`FORMAT_M155.md` §2: `basic` is a canonical row or $D(y)-D_y$ with $y\in\{u,v,e,a\}$, and clearing only multiplies.
With $32D_e=cdt\,W_{11}$ modulo $C_3$ (M157), $W_{11}$ would need a division by $cdt$.

### 8. Surfaces (§5.2, `surface_wline.py`): CLAIM for the R.0 exclusion; correct but empty otherwise

- **Reproduction.** The transcript reproduces. The method is sound for exclusions: free residues $L_k$, $S_j$ are
  weaker than the true $d$-relations, and $X$ is transcendental, so the coefficients in $X$ of the elimination ideal
  must vanish.
- **Not re-derived.** I did not re-derive "R.0 with $w<0$ or $z\equiv0$ excluded off a codimension-3 set of
  constants" (one engine), so it is a CLAIM. The rest of the table is "survives at the face level", which carries no
  weight.
- **What follows.** The conclusion "the surface closings stay the ACCEPTED hand proofs" is trivially right: nothing
  is replaced. II and Lo are not computed, and $w=2$ is not tested.

### 9. The "fan" chart kind of §8: sound in outline, incomplete as specified

Items (a)-(c) (cells with hulls, stored pieces for the tiling check, decision certificates) are necessary but not
enough. A checker must also:
1. **Compute the faces itself** from the canonical rows: symbolic exponents, log-jet limits
   ($y\to-o$, $q\to0$), formal orders. It must not trust stored faces.
2. **Check the cover.** The declared chart list must include sub-charts for identically zero primaries and the
   reason the others are nonzero ($U$, $t\to0$).
   - Either enumerate the full exponent space (LP over top sets, as in my stage 0), or check the plane reduction:
     off the declared planes one slope group is top, with a guarded-monomial coefficient.
   - Recompute the box itself.
3. **Check the cross-chart step:** the cancellation region of chart 1, defined by a radical membership with
   cofactors, must map into the excluded part of chart 2. Guard rows, as in my chart A, make this a plain
   implication between cells.
4. **Store decision certificates with the guards inside:** unit cofactors including the Rabinowitsch factor, and,
   for exponent exclusions, a member of $E_2$ with cofactors whose rational roots, found by the rational-root
   theorem, miss the open cell. A positive-dimensional $E_2$ needs certified linear components and sub-pieces.
5. **State the clauses it relies on:** rational exponents (curves only), $\delta\ne0$, and the $h_F$ normalization.
   Keeping $h_F$ symbolic costs nothing here (seconds) and removes the dilation step.

Since every decision takes seconds, recomputing in the checker is simpler than storing cofactors.

### 10. Structure (§7): heuristic, as the lane grades it; one sharpening

My run supports "one mechanism, one modification". With $c,d$ themselves as primaries and the linear relation as a
row (M4), the only undecided region is the cancellation of $c+d$, and the old chart $x,\ell,z$ decides it. Two
charts, $\{x,\ell,c,d\}$ and $\{x,\ell,z\}$, form a cover in which every leaf is decided.

## Errors and overstatements

1. **result.md §5.1, last paragraph** ("this fan replaces that input by a computation (the link … stays a one-line
   hand step per leaf …)"). This is true for (i), the wall and (iii). For (ii), `curve_ii_full`'s normal form
   ($\nu(t)=2$, $D=V\,d/dp$, $V(0)=1$, integral exponents) also needs X75's arclength lemma. Correct: "for (ii) the
   fan supplies the hypotheses of X75's arclength lemma ($\ell^2/k\to-1$, bounded torsion); the lemma gives the
   certificate's normal form."
2. **result.md §0 item 2 and the §2 table** list type (ii) with $m\in\{0,-1\}$ as leaves closed by `curve_ii_full`.
   That is right, but the $m=-1$ cells are empty at $h_F\ne0$ (`curve_ii_full`: $h_F=2x_0^2$). Add "the $m=-1$ cells
   are closed by the certificate's branch $x_0=0$, which forces $h_F=0$".
3. **result.md §1** ("a group whose limit vanishes stays in the maximum (none occurs …)"). This is not an error.
   Note that soundness does not depend on "none occurs".
4. **`fan/engine3c.txt`** ends with "DISAGREEMENT" and gives no hint that this is expected. result.md §3 explains
   it. A one-line note in the transcript would prevent a misreading.
5. **result.md §0 item 6 and §5.2**, the R.0 exclusion "off a codimension-3 set": one engine, not re-derived (CLAIM).

I found no mathematical error. Every file cited as evidence is in git (`git ls-files`; `fan_rows.py` is in `brief/`).
The JSON and pickles in `scratch/M158/` are regenerable. Nothing in `swarm/M158/` is over 2 MB.

## Relation to the graph

- **[58f63063] (pole table): new evidence, no contradiction.** The pole part at $h_F\ne0$ is now an exact, checked
  computation. Proposed entry:

  > [exact | ACCEPTED] (M158, round 18) The pole part at $h_F\ne0$ as a computed Newton-Puiseux fan. Fix complex
  > constants with $\delta\ne0$, $w_0h_F\ne0$, profiles free. At a place over $t=0$ of an irreducible $D$-invariant
  > curve in $U=\{tcd\ne0\}$, let $m,d,w$ be the pole orders of $x=a+\delta t/2$, $\ell=-Dt/t$ and
  > $z=2(c-d)-\beta t$ in units of $\nu(\sqrt t)$, with leading coefficients $X,L,Z$ ($x\equiv0$, $z\equiv0$
  > allowed). With $h_F=1$ by the dilation, the place lies in one of these cells:
  > - (i) $m=d=0$, $X^2=1$, $L\in\{X,2X\}$, $w\le0$ or $z\equiv0$;
  > - the wall: $m=d=0$, $w=1$, $L=2X$, or $L=4X/3$ with $Z^2=4$;
  > - (ii) $d=1$, $L^2=-1$, $w\in\{0\}\cup(-\infty,-1)$ or $z\equiv0$, and $m=0$, or $m=-1$ with $X=2L$ (empty at
  >   $h_F\ne0$ by `curve_ii_full`);
  > - (iii) $m=d=1$, $L=-2X$, with $w\le0$ or $z\equiv0$ and $(9X^2+1)(583X^2-5)=0$, or $w=1$ with
  >   $57904X^2+3711=0$ and $14476Z^2+119795=0$.
  >
  > No other cell contains a place. Rows: the slope row, $C_3$, the raw $W_{11}$ (not the solved $D_e$) and a
  > polarized pair of $W_{12}$, $W_{21}$. Where a Frenet quadrupole cancels, a second chart with the quadrupole as a
  > coordinate decides.
  >
  > Hand steps: the face lemma (M137 `b_proof.md`), the chart cover and the cross-chart step. Evidence: M158
  > `fan/curve_s3.txt`, `fan/table.txt`, `fan/refined.txt`, `fan/cross_check.txt`. The referee reran them
  > identically and re-derived them independently (X88's exporter, own substitution and enumerator, $h_F$ symbolic,
  > charts $\{x,\ell,c,d\}$ with the linear relation as a row and $\{x,\ell,z\}$ guarded by the nominal orders of
  > $c,d$): the same leaf cells and the same leading ideals (`swarm/M158/review/runs/`).
  >
  > Not covered: $h_F=0$, zeros of $k$, and the profile-dependent data. Grade: ACCEPTED (M158 REVIEW, verdict 1).

- **[58f63063], note "Open (M155 REVIEW, open question 2)".** It is partly answered. The case split is computed and
  independently checked, but not certified in M155/1 (no fan chart kind). For type (ii), the fan regenerates
  $\ell^2/k\to-1$ and bounded torsion without assuming them. X75's arclength lemma (integral exponents, $V(0)=1$) is
  not regenerated.
- **[c398917b] (algebraic (R5)): a note.** Proposed: "At $h_F\ne0$ the hand input 'the case split of [58f63063]' of
  the twelve M155 certificates and of `curve_ii_full` is an exact, independently re-derived computation (M158;
  M158 REVIEW verdicts 1, 5). Each fan leaf lies in one certificate's normal form. The type-(ii) cells with $x\to0$
  are empty at $h_F\ne0$ ($h_F=2x_0^2$). Remaining hand links: the face lemma, the chart cover, the cross-chart step,
  one line per leaf, and for type (ii) X75's arclength lemma."
- **[b5a0c4ca] (format M155/1):** no change. Verdicts 7 and 9 belong in its open items: the raw $W_{11}$ is not
  expressible, and there is no fan chart kind.
- **Surface facts** (R.0 [a5f03b8f], R.1 [e7997b82], R.2 [1acb4528], R.3 [0d12eb98], II, Lo): unchanged.

## Open questions

1. **A fan chart kind for `check.py`.** Specify and implement it with the clauses of verdict 9. Then [58f63063]'s
   pole part at $h_F\ne0$ becomes a checked certificate rather than a checked program.
2. **Type (ii) without the arclength lemma.** Can `curve_ii_full` be restated as a first-exponent chart (clause P)
   that starts from the fan's cell ($d=1$, $L^2=-1$, $m\in\{0,-1\}$, $w\le0$), with Puiseux tails and no assumed
   $\nu(t)=2$, $V(0)=1$? That would remove the last type-specific hand input of [c398917b] at $h_F\ne0$.
3. **Differential faces for surfaces.** At a tangent prime the residues satisfy $dX=h_F-X^2$, $L_k=d^kL$ and
   $S_{j+1}=dS_j+S_jS_1$. Does differential elimination on the initial forms, as opposed to finite algebra with free
   residues, exclude R.1-R.3 mechanically? If so, the surface half joins the same table.
4. **Is the cover $\{x,\ell,z\}\cup\{x,\ell,c,d\}$ a tropical basis at $h_F=0$ and for II/Lo?** That is, does no
   third modification ever become necessary? At $h_F=0$ this would serve (D).

## What it answers

The brief asked for:
- (1a) the curve fan, with exhaustiveness rerunnable;
- (1b) the surface fan;
- (2) closings in M155/1, or exactly why not;
- (3) the table.

Status of each:
- **(1a)** Done, and it holds up under an independent re-derivation.
- **(1b)** Done only for the $D$-regular $w$-line with free residues; II and Lo are not done. The answer, "finite
  algebra decides almost nothing on surfaces", is the expected one: rigid against free residue.
- **(2)** Answered by reuse plus the precise reason the format cannot do more (verdict 7). Nothing was regenerated.
  The brief asked to regenerate certificates whose leading equations do not come from raw rows; the lane shows that
  the artifact branches are closed anyway, so this is acceptable.
- **(3)** Given; correct with the two clarifications of verdict 5.

**Premise.** The brief targeted the right thing. For (N) only $h_F\ne0$ matters (the composition [2f15dd88]:
"(T) at $h_F\ne0$ ⇒ (N)"). At $h_F\ne0$, [58f63063]'s pole part was the largest hand input of [c398917b]'s curve
closings, and zeros of $k$ need no analysis there.

**What the table replaces in the proof of (N).** The hand classification of the poles of $k$ at $h_F\ne0$: the
types, the orders and the leading data (X73 `curvature_ends.md`, M137's 210 strata). In its place comes an exact
computation of five raw rows in one chart plus one modification, rerunnable in about 2 minutes and re-derived
independently. Nothing new can hide at $t=0$ on curves.

Not replaced:
- the face lemma;
- the cell-to-certificate links;
- X75's arclength lemma for type (ii);
- the 13 certificates themselves;
- all surface closings.

## Tools and techniques

- **The lane's: a Newton-Puiseux fan with symbolic exponents and exact tiling.** Faces come from symbolic exponents
  and log-jet limits. Exponent space is refined exactly, with a tiling check and sampling of every cell. Cells are
  decided by finite algebra under guards, with rational-root exclusions of exponents. This is reusable for $h_F=0$
  (keep $h$ symbolic, drop the dilation), for other levels, and as the generator of a fan certificate.
- **The quadrupole as a coordinate (tropical modification).** The lane's quadrupole charts and my M4 chart (all
  four Frenet quantities, with the linear relation as a row) do the same job. Together with a guarded chart
  $x,\ell,z$, M4 needs no special cancellation analysis: one line of cross-chart logic.
- **Lessons on the rows, confirmed again.**
  - Use raw rows, never solved residuals ($D_e$ carries the pivot $c_0d_0$).
  - Polarize $W_{12}\pm t^sW_{21}$ in the section at hand.
  - Clear $c^Nd^N$ only together with guard rows for the nominal orders of $c,d$.

## Important

- No accepted fact is shown wrong. The pole table's $h_F\ne0$ part is confirmed in full by an independent
  computation.
- For the graph merge: add the evidence entry above to [58f63063] and the note to [c398917b]. Mark the type-(ii)
  $x\to0$ cells as empty at $h_F\ne0$, and the type-(ii) normal form as resting on X75's arclength lemma.

## Next steps

1. **The fan chart kind** (about a day). Recompute the faces and decisions in the checker, keep $h_F$ symbolic,
   enumerate by LP in the full exponent space (this removes the plane-reduction and box hand steps), and use the
   two-chart cover with guard rows for the cross-chart step. My `review/fan.py` and `run_fan.py` are a prototype of
   the enumerator side (about 30 s for all charts).
2. **Type (ii) as a first-exponent chart** from the fan's cell (open question 2; half a day).
3. **Surfaces: differential faces** (open question 3). This is a research lane. It is the only route by which the
   surface half could become the same kind of table.
4. Optionally, the same fan at $h_F=0$ for (D).

## Files

My scripts and transcripts are in `swarm/M158/review/` (not committed):
- engines: `eng.py` (M4), `engA.py` (chart A);
- enumerator and decisions: `fan.py`, `run_fan.py`;
- survivor analysis and coverage: `analyze.py`, `coverage.py`;
- the M4 type-(iii) check: `check_iii_m4.py`, `.txt`;
- `runs/`: my fan in five charts, survivor ideals, coverage;
- `lane_rerun.txt`: the lane's commands, the diffs, the certificates.

Regenerable JSON is in `scratch/M158ref/`. To reproduce, per chart (about 40 s in all):

    FAN_TMO=120 swarm/sw run M158 swarm/M158/review/run_fan.py xz "Lin,S;xC3;xL4_W11;P+1;P-1" scratch/M158ref/final/xz.json
    FAN_TMO=120 swarm/sw run M158 swarm/M158/review/run_fan.py A "S,g:c,g:d;xC3;xL4_W11;P+1;P-1" scratch/M158ref/final/A.json

Use the same rows for `z` (as for `xz`) and for `Az0`, `Ax0` (as for `A`). Then run `analyze.py OUT.json hF1` and
`coverage.py OUT.json 20`.
