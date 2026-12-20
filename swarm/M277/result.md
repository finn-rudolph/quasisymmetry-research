# M277 result: third-order quasisymmetric solutions with a closed axis

**The complete classification was not obtained.** It is complete on the **conic stratum, on every branch and in each
of three stated conventions for pairs** (Theorems A and F), on $G\equiv0$, and on $\eta=0$. What is missing is one
statement, (*) in [classification.md §5](classification.md): *every real periodic third-order solution with moving
curvature is a conic*. Every periodic moving solution known is one.

Three findings are new; the first two change what other lanes rely on.

1. **A real vacuum third-order solution with moving curvature and periodic data** (Theorem C). The vacuum slice
   $\mathrm{pp}=I_2=I_4=0$ of X31's component is one real conic orbit, $A=3.7481243\ldots$,
   $\omega/n=1.0850228\ldots$, $n^2=1.0497683\ldots$ (degree 20 over $\mathbb Q$). Its existence, its uniqueness on
   the conic stratum and the **non-closure of its axis** are certified in interval arithmetic; four engines agree on
   the solution. It answers [`85a384b9`](../../knowledge/graph/85a384b9.md) negatively (P* is not the only
   non-Killing real vacuum solution of levels $\le4$); Q8 ([`4b1dee36`](../../knowledge/graph/4b1dee36.md)) stays open.
2. **Pairs with shear** (Theorem F, in answer to M278's pitfall). The three rows contain no monomial with both the
   shear $j_2$ and a pair variable. On conics a pair survives in exactly four cases; two of them
   (second pair at $\omega=-n$, first pair at $\omega=n/2$) are real families **even on a plateau** and were missing
   from my list; `m23` and `t_second` are two points of one line in $j_2$; and **every** conic with
   $\omega=-n/2$ passes the literal third order with a first pair of amplitude $2H/(WD)$, $H$ = X31's obstruction.

3. **Certified closed members beyond M23's class** (Propositions H, H′, I, I′): 22 closed third-order solutions on
   conics are proved to exist in interval arithmetic, 21 of them with embedding: ten force-free members of X31's
   component, six plateau solutions with an active first pair ($\omega=n/2$), six solutions with a second pair and
   shear at $\omega=-n$ (five embedded, one of them unknotted numerically). **Five are certified unknotted**: the
   force-free members with two, three and four cells and two first-pair members (three and four cells). A closed embedded axis need not be a stellarator axis in the usual sense: several
   members are torus knots (numerical).

The notion classified is **P4 of `b29712d1`** (X28 level 3). Its equivalence with "$|B|$ quasisymmetric through $r^3$
in some flux label" (`1728231a`) was not examined. For pairs the notion splits into three conventions (literal,
plateau, radial), defined in [pairs.md §1](pairs.md); every entry of the list says which it uses.

## Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | **Vacuum conic** (Theorem C): on the conic stratum the vacuum third-order solutions are exactly one real orbit up to reflection; periodic, moving curvature, not Killing, stellarator-symmetric; rigid among vacuum solutions; **axis not closed** (the two normal lines are skew: coplanarity product $-0.05294609\ldots\pm2\cdot10^{-32}$); fails P5. | CLAIM, internally checked. Elimination exact over $\mathbb Q$ on X31's ACCEPTED family; exact mod $p$ on two further engines (4 points, 3 primes; $R_j=0$, $j\le24$); real check to $6\cdot10^{-59}$; rigidity exact mod $p$ (one point); existence, uniqueness and non-closure in interval arithmetic (Krawczyk box $10^{-40}$, exact root isolation, X31's validated closing map) | [classification.md §4](classification.md), `vacuum_x31.py`, `vacuum_point.py`, `vacuum_tower.py`, `vacuum_real.py`, `vacuum_certify.py`, `conic_closure.py`, `vacuum_smallp.py` and their `.txt` |
| 2 | **Theorem F: conics with transported pairs, with or without shear.** A nonzero pair passes $Q_2=C_{32}=Q_3=0$ on a conic only as: second pair at $\omega=n$ (S+: $j_2$ free, $V=\tfrac n4(1-2AI_2^2)-j_2$, $I_4$ shifted by $A\,\delta j_2$; contains `m23` and `t_second`), second pair at $\omega=-n$ (S−: both phases free on X31's conics, moving only $c_{21},c_{30},c_{12}$), first pair at $\omega=-n/2$ (F−: every such conic; $j_2=0$ is `t_first`, zero amplitude is `x31`), first pair at $\omega=n/2$ (F+: $\mathrm{pp}$ from a quadratic). Never both pairs. Plateau slices of S− and F+ are real and new as third-order families. | exact over $\mathbb Q$ (X87 engine, 44 runs); the four families and two plateau slices checked on X162's rows at 13 real points to $2\cdot10^{-39}$; frequency argument by hand from the exact pair parts of the rows; the exclusion of pairs of index $\lvert d\rvert>5$ rests on X152 §4. Internally checked | [pairs.md](pairs.md), `pairs_shear.py`, `pairs/`, `pairs_analyze.py/.txt`, `pair_parts.py/.txt` |
| 3 | **Stratified list** of all known third-order components (hand-off to M278): 12 entries, each with orbit, constants, dimension, periodic and closed members, convention, evidence, check command, history. | each entry: grade of its source; all particular and plateau entries re-checked here exact mod $p$ with X162's rows; the four pair-with-shear entries as in 2 | [components.json](components.json), [components.md](components.md), `make_components.py`, `families.py` |
| 4 | **Propositions H, H′: closed, embedded, force-free third-order solutions with moving curvature and $G\ne0$ exist on the particular branch.** Ten members of `x31` are certified. Two cells: $A=1.50377045344968368$, $\omega=1.09889475171527119$, $J=1.01965889845364409$, $n=0.42794037430798200$, $w=ng=0.3894280$, length $5.7177317$; **unknotted, certified** (total curvature $2.14\pi<4\pi$; also winds once monotonically about a line). Three cells: $A=2.05989333522174661$, $\omega=0.91798410474603995$, $J=-0.29217368518453412$, $n=1.3527553477419913$, $w=2.2104228$; **unknotted, certified**; so is the first four-cell member ($A=1.42124587926864952$, $\omega=0.75500322663885961$, $J=-0.19564213954030075$, $n=1.43152359853053098$). The others: $p/q=\tfrac13,\tfrac23,\tfrac14,\tfrac14,\tfrac25,\tfrac27,\tfrac27,\tfrac37$; shapes (numerical): the second $\tfrac14$ and $\tfrac23$ unknotted, the second $\tfrac13$ a trefoil, $\tfrac25$ and $\tfrac27$ torus knots $(2,5)$, $(2,7)$, $\tfrac37$ a closed 3-braid. In all, 36 closed members with $\mathrm{pp}=0$ were found for 14 rational angles with $q\le7$ (the other 26 numerical only). | Existence, closure, embedding: interval arithmetic, internally checked (Krawczyk test on the validated closing map with $\rho$ an interval, interval Newton for $n$, sign change of $\mathrm{pp}$, intermediate value theorem; embedding test on the whole box). Seven (H) use X31's integrator and its proved tail bound; three (H′, among them the two-cell member) use **this lane's generalisation of that tail bound, not reviewed**. All rely on X31's formulas and theorem. Second engine at the midpoints: X162's rows $\le8\cdot10^{-28}$. Unknottedness of three members: interval arithmetic (angular momentum about a line of one sign on every cell of the box, winding one), internally checked; the same certifies that four others are closed braids on 2 or 3 strands. Which knot: numerical (float64). The other 26: numerical (float64, residual $\le7\cdot10^{-12}$) | [classification.md §7](classification.md), `forcefree_certify.py/.txt`, `forcefree_embed.py/.txt`, `closed_certify.py/.txt`, `closed_certified.json`, `closed_certify2.py`, `closed_certify2_ff.txt`, `closed_certified2_ff.json`, `closed_check_rows.py/.txt`, `closed_check_rows2.py/.txt`, `unknot_certify.py/.txt`, `unknot_certified.json`, `knot_type.py`, `knot_type.txt`, `knot_type2.txt`, `total_curvature.py`, `total_curvature.txt`, `total_curvature2.txt`, `forcefree_scan.py`, `forcefree_polish.py`, `forcefree_closed.txt/.json`, `forcefree_mp.py/.txt` |
| 5 | **Propositions I, I′: closed members of the pair families.** **F+ on a plateau** ($\omega=n/2$, $j_2=0$, active first pair): six closed, embedded members certified ($p/q=\tfrac13,\tfrac13,\tfrac23,\tfrac14,\tfrac14,\tfrac34$; e.g. $A=2.08192400990252671$, $\omega=0.93374196836684886$, $J=-0.32294996921166005$, $\mathrm{pp}=-8.9439256$, $V_1=6.8958089$, $w=3$); two are **certified unknotted** (three and four cells), two more unknotted numerically, one a trefoil, one a closed 3-braid (numerical). **S−** ($\omega=-n$, second pair free, shear nonzero): six closed geometries certified, all with $\mathrm{pp}\ne0$ certified; five certified embedded: two knotted (closed 4- and 5-braids), one unknotted ($p/q=\tfrac45$: $A=1.61840470753430608$, $\omega=0.33622832297134576$, $J=-0.12097972129964920$, $\mathrm{pp}=0.417151837$, $j_2=-0.420222405$, $2w=-5$), two undetermined (all shapes numerical); the sixth passes within 0.001 of its symmetry axis, embedding undecided. S+: every closed M23 conic carries the whole line in $j_2$. `t_first`: two closed geometries in the scanned range ($w=-5,-6$), numerical, as X165 expects. Control: M23's force-free member with $q=3$ is recovered at $I_2/n=0.3656$. | Interval arithmetic as in 4, internally checked: two F+ members with X31's tail bound (I), the other four and all of S− with this lane's generalisation (I′, not reviewed); embedding of three S− members by a perturbation bound from the midpoint curve (this lane's, not reviewed). Second engine at the midpoints: X162's rows with kernels $\le10^{-30}$. That $\Phi=0$, resp. $H=0$ at $n=-\omega$, is third order: Theorem F. S+: from 2 and M23 §8. The rest numerical (float64) | [pairs.md §§3, 4](pairs.md), `closed_certify.py/.txt`, `closed_certify2.py`, `closed_certify2_fp.txt`, `closed_certify2_sm.txt`, `closed_certified2_fp.json`, `closed_certified2_sm.json`, `embed_thin.py/.txt/.json`, `tail_check.py/.txt`, `closed_check_rows.txt`, `closed_check_rows2.txt`, `knot_type2.txt`, `closed_pairs.py/.txt/.json` |
| 6 | **A P4 test for arbitrary axis data.** $Q_2$ is affine in $(b_{20},b_{02},b_{11},\mathrm{pp})$ and $C_{32},Q_3$ are affine in $(c_{30},c_{21},c_{12},c_{03},I_4,j_2)$ once those are fixed: for given $(K,\sigma,\tau)(l)$, $n$, $I_2$ (and pairs) P4 is the solvability of two linear systems. | exact (asserted on the exported polynomials at run time) | `p4lib.py`, `psearch.py` |
| 7 | **Structure** (Lemma 1): $(p,Y)$ is the on-axis quadrupole strain of the linearized field-line flow in the Frenet frame, $I_2$ its rotation part. Conics = first-order ellipse of constant shape turning at a constant rate (relative equilibria); on them $G=(\omega-n)^2(A^2-1)$ and $K(1+\sigma^2)+1/K=2A$ are constant, and Riccati holds for every $n$ with $I_2=J+(n-\omega)A$. The top jets enter the three rows only through $p\,D^jp+Y\,D^jY$, $j=2,4,5$. | exact (hand computation; Riccati checked on series for every family; `row_shape.txt`) | [classification.md §1](classification.md) |
| 8 | **Strata decided:** $\eta=0$ empty with a closed axis (Theorem D, proved). Conic stratum complete on the particular branch (Theorem A, quoted from M23, X31) and with pairs (Theorem F). $G\equiv0$ complete (Theorem B, quoted). M23's class has no vacuum and no current-free member (at $I_2=0$: $\mathrm{pp}=-An^2/2$, $I_4=An/8$). On constant (Killing) data no pair can be active. On a closed `m23` conic $2w=\pm m$. | proved / quoted / exact, as marked | [classification.md §§3, 5](classification.md), [pairs.md](pairs.md) |
| 9 | **No closed vacuum third-order axis among the known components**: circles have $I_2\ne0$; helices, P* and the vacuum conic do not close; M23's class has no vacuum member; pairs need current. | from 1 and the cited facts | [classification.md §§4, 5](classification.md) |

## What this says about the structure (heuristic unless marked)

- The third-order solution set is a finite union of algebraic components, each rigid or of small dimension. Two
  kinds are seen: **families of conics** (with closed members), and **sporadic rigid orbits over fields of high
  degree** (X151's arc, degree 21; the vacuum conic, degree 20, as a slice). Censuses at small primes see no sporadic
  orbit: the vacuum conic has no $\mathbb F_p$-point at M132's primes.
- **A conic is the natural carrier.** Every conic curve is a third-order axis in several ways: with $n=\omega$ (M23,
  and then a line in $j_2$ with a second pair), and literally with $n=-2\omega$ and a first pair. X31's scalar
  condition $H$ is exactly the amplitude of the first pair needed at $n=-2\omega$ (exact).
- **Pairs are read off from defects** (Proposition G of [pairs.md](pairs.md), exact, on every orbit): a second-pair
  solution is a solution of the particular second-order row whose $C_{32}$ defect is a sinusoid of frequency $2n$
  (then $d=2C_{32}^\circ$, $c=DC_{32}^\circ/n$); a first pair is an explicit function of the $Q_2$ defect and its
  derivative. Not exploited off the conics.
- **Shear and pairs are decoupled at third order** (exact). Which of them is "real" is decided one or two degrees
  higher, by the radial force equation. So a third-order statement about pairs must name its convention; under the
  radial one a second pair with shear is legitimate whenever $\mathrm{pp}\ne0$.
- In vacuum the known non-Killing solutions (P*, the vacuum conic) are rigid and closure needs two conditions, so a
  closed vacuum third-order axis would need a vacuum family that is not known to exist. This is where Q8 stands.

## What failed, and its scope

- **Completeness on the particular branch** was not proved. Missing: (*). It splits into `e34df4c1` (algebraicity
  from three rows) and a place analysis without $C_{43}$; neither was attempted in depth. Periodicity gave no
  shortcut that I could find (no sign-definite combination of the rows).
- **Numerical search for periodic solutions off the conics** (`psearch.py`): the tool is validated near conics, but
  from random starts it did not converge; the one long run was stopped by its time limit after 48 starts with no
  converged start. **No evidence for or against (*)** ([classification.md §6](classification.md)).
- **Pairs off the conics**: not treated in any convention.
- **Constant curvature with a closed axis**: not decided. `helical` does not close; a periodic non-Killing
  constant-curvature orbit is not excluded by a proof (X85's exclusion uses $Q_4$ at one place type). What X85's
  proof gives with the three third-order rows alone (quoted from [X85 constant_curvature.md](../X85/constant_curvature.md),
  not re-derived): $Y$ is algebraic over $\mathbb C(x)$, has no pole over finite $x$, and $x^2+Y^2$ constant is
  excluded; so a non-Killing orbit has a place with $x\to\infty$ and $Y\to(13KI_2-37n)/(14K)$, and `helical` is
  $Y\equiv$ this value. The expansion at that place is the open part.
- **$n=0$**: not treated (the elimination, the particular $\beta$ and the resonance structure degenerate).
- **Embedding** of the closed members found here: certified for 21 of the 22 certified closed ones; the remaining
  S− member passes within 0.001 of its symmetry axis and is undecided; for the uncertified members only the crude
  distance test. Unknottedness is certified for five members; the other knot types are numerical, and for two
  S− members they were not determined.
- **The generalised tail bound** used for 13 of the 22 certificates is this lane's own (derivation in the header of
  `closed_certify2.py`); it reproduces X31's enclosure on one member and agrees with X31's mpmath integrator to
  $4\cdot10^{-61}$ outside X31's range (`tail_check.txt`), but has not been reviewed. The same holds for the
  perturbation bound of `embed_thin.py`.
- **An error of mine, corrected:** until 08:22 `classification.md` said the transported conic stratum consists of
  `t_first` and `t_second` only, citing X152 §4 without re-deriving it. X152 §4.1 removes $\omega=-n$ (second pair)
  and $\omega=n/2$ (first pair) only at level 4; at third order they are real. `components.json` before 08:22 was
  incomplete in the same way.

## Unfinished runs; cluster

No cluster request was made. No run is going. The certificate runs of 08:49–09:54 all finished with exit 0
(the first attempt of `forcefree_certify.py` failed an assertion and was rerun with smaller boxes; the first attempt
of `closed_check_rows.py` stopped on a missing import and was rerun). Stopped by a limit, hence no result: `psearch.py sym 150 11`
(48 of 150 starts) and the first version of `forcefree_scan.py` (replaced by the vectorized one, which finished).

## Ideas not pursued, and next steps

1. **Referee the vacuum conic in M132's chart** (a few hours, workstation): map the conic to M126's flow variables
   and check $X^j\Xi_4=0$; then correct `85a384b9`.
2. **Decide the conventions at the next degree** (with M278): for S+ and S− with $\mathrm{pp}\ne0$, solve the
   degree-4 radial equation explicitly and see what it fixes of $b_4$; for F− show directly that the degree-3
   equation has no periodic solution unless $j_2=0$. One lane, workstation.
3. **Referee the generalised tail bound** of `closed_certify2.py` and the perturbation bound of `embed_thin.py`
   (half an hour of reading), then certify the remaining closed members with them (two minutes each): 26 force-free
   members of `x31`, seven more geometries of S−, `t_first`. Knot types of the members whose polar angle is not monotone need
   another method. One lane, workstation.
4. **The rigid-ellipse stratum.** $K=A+e\cos\phi(l)$, $K\sigma=-e\sin\phi(l)$ with $\phi$ arbitrary has
   $p=(n-\phi'/2)e\sin\phi/K$, $Y=(\phi'/2-n)(A-1/K)$, $G=(\phi'/2-n)^2(A^2-1)$: one unknown function, three rows.
   A classification there is a finite computation and would decide whether an ellipse of constant shape that turns
   non-uniformly can pass third order. One lane, workstation.
5. **(*) by X151's route with periodicity**: the place analysis at P4 has more pole types than at P5; the two
   turning values of $K$ on a period ([X151 periodic.md](../X151/periodic.md)) may replace $C_{43}$. Several lanes.
6. **A search that converges**: continuation in the period from the Killing limit, or from the conic families in a
   harmonic that the conic does not have, instead of random starts. One lane, workstation.
7. **Constant curvature at P4**: X85's curve $\{R=DR=0\}$ and place list give a finite problem; what is left is
   the Puiseux expansion of $Y-(13KI_2-37n)/(14K)$ at a pole of $x$ (see "What failed").
