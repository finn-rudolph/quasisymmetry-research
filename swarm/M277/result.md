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

3. **Certified closed members beyond M23's class** (Propositions H, I): seven closed, embedded, force-free members
   of X31's component and two closed, embedded plateau solutions with an active first pair. Closure and embedding are
   proved in interval arithmetic. Not every closed embedded axis is a stellarator axis in the usual sense: the
   members at the angles $2\pi/5$, $2\pi/7$ are torus knots (numerical); those at $\pi/3$, $\pi/4$ are unknotted.

The notion classified is **P4 of `b29712d1`** (X28 level 3). Its equivalence with "$|B|$ quasisymmetric through $r^3$
in some flux label" (`1728231a`) was not examined. For pairs the notion splits into three conventions (literal,
plateau, radial), defined in [pairs.md §1](pairs.md); every entry of the list says which it uses.

## Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | **Vacuum conic** (Theorem C): on the conic stratum the vacuum third-order solutions are exactly one real orbit up to reflection; periodic, moving curvature, not Killing, stellarator-symmetric; rigid among vacuum solutions; **axis not closed** (the two normal lines are skew: coplanarity product $-0.05294609\ldots\pm2\cdot10^{-32}$); fails P5. | CLAIM, internally checked. Elimination exact over $\mathbb Q$ on X31's ACCEPTED family; exact mod $p$ on two further engines (4 points, 3 primes; $R_j=0$, $j\le24$); real check to $6\cdot10^{-59}$; rigidity exact mod $p$ (one point); existence, uniqueness and non-closure in interval arithmetic (Krawczyk box $10^{-40}$, exact root isolation, X31's validated closing map) | [classification.md §4](classification.md), `vacuum_x31.py`, `vacuum_point.py`, `vacuum_tower.py`, `vacuum_real.py`, `vacuum_certify.py`, `conic_closure.py`, `vacuum_smallp.py` and their `.txt` |
| 2 | **Theorem F: conics with transported pairs, with or without shear.** A nonzero pair passes $Q_2=C_{32}=Q_3=0$ on a conic only as: second pair at $\omega=n$ (S+: $j_2$ free, $V=\tfrac n4(1-2AI_2^2)-j_2$, $I_4$ shifted by $A\,\delta j_2$; contains `m23` and `t_second`), second pair at $\omega=-n$ (S−: both phases free on X31's conics, moving only $c_{21},c_{30},c_{12}$), first pair at $\omega=-n/2$ (F−: every such conic; $j_2=0$ is `t_first`, zero amplitude is `x31`), first pair at $\omega=n/2$ (F+: $\mathrm{pp}$ from a quadratic). Never both pairs. Plateau slices of S− and F+ are real and new as third-order families. | exact over $\mathbb Q$ (X87 engine, 44 runs); the four families and two plateau slices checked on X162's rows at 13 real points to $2\cdot10^{-39}$; frequency argument by hand from the exact pair parts of the rows; the exclusion of pairs of index $\lvert d\rvert>5$ rests on X152 §4. Internally checked | [pairs.md](pairs.md), `pairs_shear.py`, `pairs/`, `pairs_analyze.py/.txt`, `pair_parts.py/.txt` |
| 3 | **Stratified list** of all known third-order components (hand-off to M278): 12 entries, each with orbit, constants, dimension, periodic and closed members, convention, evidence, check command, history. | each entry: grade of its source; all particular and plateau entries re-checked here exact mod $p$ with X162's rows; the four pair-with-shear entries as in 2 | [components.json](components.json), [components.md](components.md), `make_components.py`, `families.py` |
| 4 | **Proposition H: closed, embedded, force-free third-order solutions with moving curvature and $G\ne0$ exist on the particular branch.** Seven members of `x31` are certified ($p/q=\tfrac13,\tfrac14,\tfrac14,\tfrac25,\tfrac27,\tfrac27,\tfrac37$). The simplest: three cells, $A=2.05989333522174661$, $\omega=0.91798410474603995$, $J=-0.29217368518453412$, $n=1.3527553477419913$, $w=ng=2.2104228$. Shape (numerical): the first $\tfrac13$ and both $\tfrac14$ members are **unknotted**; $\tfrac25$ and $\tfrac27$ are **torus knots** $(2,5)$, $(2,7)$; $\tfrac37$ is a closed 3-braid. In all, 36 closed members with $\mathrm{pp}=0$ were found for 14 rational angles with $q\le7$ (the other 29 numerical only; the simplest has two cells, $A=1.5037705$, $\omega=1.0988948$, $J=1.0196589$, $n=0.4279404$). | Existence, closure, embedding: interval arithmetic, internally checked (Krawczyk test on X31's validated closing map with $\rho$ an interval, interval Newton for $n$, sign change of $\mathrm{pp}$, intermediate value theorem; X31's embedding test on the whole box). Relies on X31's integrator, formulas and theorem. Second engine at the midpoints: X162's rows $\le8\cdot10^{-28}$. Knot types: numerical (float64; winding, monotone angle, knot determinant). The other 29: numerical (float64, residual $\le7\cdot10^{-12}$; two at 34 digits) | [classification.md §7](classification.md), `forcefree_certify.py/.txt`, `forcefree_embed.py/.txt`, `closed_certify.py/.txt`, `closed_certified.json`, `closed_check_rows.py/.txt`, `knot_type.py/.txt`, `total_curvature.py/.txt`, `forcefree_scan.py`, `forcefree_polish.py`, `forcefree_closed.txt/.json`, `forcefree_mp.py/.txt` |
| 5 | **Closed members of the pair families.** S+: every closed M23 conic carries the whole line in $j_2$ (so closed third-order solutions with an active second pair and shear exist, with $\mathrm{pp}\ne0$ at the three certified geometries). S− ($\omega=-n$): 13 isolated closed geometries for $q\le7$, six polished, all with $\mathrm{pp}\ne0$. **F+ on a plateau** ($\omega=n/2$, $j_2=0$, active first pair): **Proposition I: two closed, embedded members are certified** ($p/q=\tfrac13$: $A=2.08192400990252671$, $\omega=0.93374196836684886$, $J=-0.32294996921166005$, $\mathrm{pp}=-8.9439256$, $V_1=6.8958089$, $w=3$; and $p/q=\tfrac14$, $w=4$), both unknotted (numerical); six polished in all. `t_first`: two in the scanned range ($w=-5,-6$), as X165 expects. Control: M23's force-free member with $q=3$ is recovered at $I_2/n=0.3656$. | S+: from 2 and M23 §8 / X31's closure proof. Proposition I: interval arithmetic as in 4, internally checked; second engine $\le5\cdot10^{-32}$. The rest numerical (float64: closure of the whole curve $\le7\cdot10^{-10}$; eight Newton runs on F+ did not converge); the S− members lie outside the validated integrator's range | [pairs.md §§3, 4](pairs.md), `closed_certify.py/.txt`, `closed_check_rows.txt`, `closed_pairs.py/.txt/.json` |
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
  constant-curvature orbit is not excluded by a proof (X85's exclusion uses $Q_4$ at one place type).
- **$n=0$**: not treated (the elimination, the particular $\beta$ and the resonance structure degenerate).
- **Embedding** of the closed members found here: certified for nine (Propositions H, I); for the others only the
  crude distance test. Knot types are numerical. No closed member of S− is certified.
- **An error of mine, corrected:** until 08:22 `classification.md` said the transported conic stratum consists of
  `t_first` and `t_second` only, citing X152 §4 without re-deriving it. X152 §4.1 removes $\omega=-n$ (second pair)
  and $\omega=n/2$ (first pair) only at level 4; at third order they are real. `components.json` before 08:22 was
  incomplete in the same way.

## Unfinished runs; cluster

No cluster request was made. No run is going. Stopped by a limit, hence no result: `psearch.py sym 150 11`
(48 of 150 starts) and the first version of `forcefree_scan.py` (replaced by the vectorized one, which finished).

## Ideas not pursued, and next steps

1. **Referee the vacuum conic in M132's chart** (a few hours, workstation): map the conic to M126's flow variables
   and check $X^j\Xi_4=0$; then correct `85a384b9`.
2. **Decide the conventions at the next degree** (with M278): for S+ and S− with $\mathrm{pp}\ne0$, solve the
   degree-4 radial equation explicitly and see what it fixes of $b_4$; for F− show directly that the degree-3
   equation has no periodic solution unless $j_2=0$. One lane, workstation.
3. **Certify the other closed members** the way Propositions H and I do it (`closed_certify.py`, one minute per
   member): the remaining 29 force-free members of `x31`, the closed members of S− and the other four of F+. They
   have $|\rho|\ge\tfrac12$, $a\ge3$ or $b\ge1$ and need a new tail bound for X31's integrator. Certify the knot
   types (monotone polar angle in interval arithmetic). One lane, workstation.
4. **The rigid-ellipse stratum.** $K=A+e\cos\phi(l)$, $K\sigma=-e\sin\phi(l)$ with $\phi$ arbitrary has
   $p=(n-\phi'/2)e\sin\phi/K$, $Y=(\phi'/2-n)(A-1/K)$, $G=(\phi'/2-n)^2(A^2-1)$: one unknown function, three rows.
   A classification there is a finite computation and would decide whether an ellipse of constant shape that turns
   non-uniformly can pass third order. One lane, workstation.
5. **(*) by X151's route with periodicity**: the place analysis at P4 has more pole types than at P5; the two
   turning values of $K$ on a period ([X151 periodic.md](../X151/periodic.md)) may replace $C_{43}$. Several lanes.
6. **A search that converges**: continuation in the period from the Killing limit, or from the conic families in a
   harmonic that the conic does not have, instead of random starts. One lane, workstation.
7. **Constant curvature at P4**: X85's curve $\{R=DR=0\}$ and place list give a finite problem.
