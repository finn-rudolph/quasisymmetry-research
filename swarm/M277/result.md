# M277 result: third-order quasisymmetric solutions with a closed axis

**Most important first.** There is a **new real vacuum third-order solution with moving curvature and periodic
data**: the vacuum slice $\mathrm{pp}=I_2=I_4=0$ of X31's component is one real conic orbit,
$A=3.7481243\ldots$, $\omega/n=1.0850228\ldots$, $n^2=1.0497683\ldots$ (degree 20 over $\mathbb Q$). Four checks agree
(X31's formulas over $\mathbb Q$; X162's rows mod $p$; X87's exporter in X151's polar chart mod $p$; 60-digit real
arithmetic). It is isolated among vacuum solutions, **its axis does not close** (each cell is a screw motion with
translation 0.099), and it fails fourth order. It answers [`85a384b9`](../../knowledge/graph/85a384b9.md) negatively
(P* is not the only non-Killing real vacuum solution of levels $\le4$) and leaves Q8
([`4b1dee36`](../../knowledge/graph/4b1dee36.md)) open. Grade: CLAIM, internally checked; wants a referee, best in
M132's own chart.

**The complete classification was not obtained.** It is complete on the strata listed below; the particular branch
with a closed axis reduces to one unproved statement, (*) in [classification.md §5](classification.md).

The notion classified is **P4 of `b29712d1`** (X28 level 3). Its equivalence with "$|B|$ quasisymmetric through $r^3$
in some flux label" (`1728231a`) was not examined.

## Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | **Vacuum conic** (Theorem C): on the conic stratum the vacuum third-order solutions are exactly one real orbit up to reflection; periodic, moving curvature, not Killing, stellarator-symmetric; rigid among vacuum solutions; axis not closed; fails P5. | CLAIM. Elimination exact over $\mathbb Q$ on X31's ACCEPTED family; exact mod $p$ on two further engines (4 points, 3 primes; $R_j=0$, $j\le24$); real check to $6\cdot10^{-59}$; rigidity exact mod $p$ (one point); existence, uniqueness and **non-closure certified in interval arithmetic** (Krawczyk box of radius $10^{-40}$; exact root isolation of $q$; X31's validated closing map gives $f_1=-0.05294\ldots\pm2\cdot10^{-32}\ne0$), and numerically with a closed control | [classification.md §4](classification.md), `vacuum_x31.py/.txt`, `vacuum_point.py/.txt`, `vacuum_tower.py/.txt`, `vacuum_real.py/.txt`, `vacuum_certify.py/.txt`, `conic_closure.py`, `vacuum_closure.txt`, `vacuum_smallp.py` |
| 2 | **Stratified list** of all known third-order components, particular and transported, with orbits, constants, dimensions, periodic and closed members, and a check command each (hand-off to M278). Eight entries. | each entry: grade of its source lane; all re-checked here, exact mod $p$, with X162's rows | [components.json](components.json), [components.md](components.md), `make_components.py`, `families.py` |
| 3 | **A P4 test for arbitrary axis data.** $Q_2$ is affine in $(b_{20},b_{02},b_{11},\mathrm{pp})$ and $C_{32},Q_3$ are affine in $(c_{30},c_{21},c_{12},c_{03},I_4,j_2)$ once those are fixed. So for given $(K,\sigma,\tau)(l)$, $n$, $I_2$ (and pairs) P4 is the solvability of two linear systems. Exact mod $p$ on series; a float version on Fourier data. | exact (asserted on the exported polynomials at run time) | `p4lib.py`, `psearch.py` |
| 4 | **Structure** (Lemma 1): $(p,Y)$ is the on-axis quadrupole (strain) of the linearized field-line flow in the Frenet frame, $I_2$ its rotation part. Conics = ellipse of constant shape turning at constant rate = relative equilibria; on them $G=(\omega-n)^2(A^2-1)$ and $K(1+\sigma^2)+1/K=2A$ are constant, and Riccati holds for every $n$ with $I_2=J+(n-\omega)A$. Every known moving periodic solution, on every branch, is a conic. | exact (hand computation; Riccati checked on series for every family) | [classification.md §1](classification.md) |
| 5 | **Strata decided:** $\eta=0$ is empty with a closed axis (Theorem D, proved). Conic stratum on the particular branch complete (Theorem A, quoted from M23 and X31). $G\equiv0$ complete (Theorem B, quoted from X153's review). On a closed `m23` conic $2w=\pm m$ is an integer, so the second pair is always admissible there; `t_second` is that conic with the shear $j_2$ replaced by the pair. | proved / quoted, as marked | [classification.md §§3, 5](classification.md) |
| 6 | **No closed vacuum third-order axis among the known components**: circles have $I_2\ne0$; helices, P* and the vacuum conic do not close; M23's class has no vacuum member. | from 1 and the cited facts | [classification.md §§4, 5](classification.md) |
| 7 | **Numerical search** for periodic solutions off the conics: see "What failed". | numerical | `psearch.py`, `runs/` |

## What this says about the structure (heuristic unless marked)

- The third-order solution set is a finite union of algebraic components (the invariant part of one hypersurface in
  a 7-dimensional rational flow, exact), each rigid or of small dimension. Two kinds are now seen: **families** of
  conics (dimension 3, with closed members), and **sporadic rigid orbits over fields of high degree** (X151's arc,
  degree 21; the vacuum conic, degree 20, as a slice). Censuses at small primes see neither kind of sporadic orbit.
- All closed third-order axes known are relative equilibria: the first-order ellipse keeps its shape and turns
  uniformly. If (*) holds, third-order quasisymmetry with a closed axis is exactly "circles, or uniformly turning
  ellipses with one scalar condition ($\omega=n$, or $H=0$), closed when two normal lines meet at a rational angle".
- In vacuum the known non-Killing solutions (P*, the vacuum conic) are both rigid, and closure needs two conditions,
  so a closed vacuum third-order axis would need a family of vacuum solutions that is not known to exist. This is
  where Q8 now stands.

## What failed, and its scope

- **Completeness on the particular branch** was not proved. Missing: (*) "every real periodic P4 solution with
  moving curvature is a conic". It splits into `e34df4c1` (algebraicity from three rows) and a place analysis without
  $C_{43}$; neither was attempted in depth. Periodicity gave no shortcut that I could find: the rows have no visible
  sign-definite combination (the Fredholm weight $e^{-2\int p}$ of the $Q$ rows gives solvability conditions without a
  sign, as X28 noted).
- **Constant curvature with a closed axis.** Not decided. `helical` does not close; a periodic non-Killing
  constant-curvature orbit is not excluded by a proof (X85's exclusion uses $Q_4$ at one place type).
- **$n=0$.** Not treated: the elimination, the particular $\beta$ and the resonance structure all degenerate there.
- **Numerical search** (`psearch.py`): see the section added at the end of this file by the final runs.

## Unfinished runs; cluster

No cluster request was made. Unfinished runs: see the last section.

## Ideas not pursued, and next steps

1. **Referee the vacuum conic in M132's chart** (a few hours, workstation): map the conic to M126's flow variables
   and check $X^j\Xi_4=0$; then correct `85a384b9`.
2. **Mine the other slices the same way** (minutes each): the zero-shear slice $j_2=0$ of `x31` (plateau without
   pairs), the current-free slice $I_2=I_4=0$ with pressure, closed force-free members of `x31`
   ($H=\mathrm{pp}=0$ with the two closure conditions: isolated points per rational angle).
3. **The rigid-ellipse stratum.** $K=A+e\cos\phi(l)$, $K\sigma=-e\sin\phi(l)$ with $\phi$ arbitrary has
   $p=(n-\phi'/2)e\sin\phi/K$, $Y=(\phi'/2-n)(A-1/K)$, $G=(\phi'/2-n)^2(A^2-1)$: one unknown function, three rows.
   A complete classification there is a finite computation (a 3-dimensional flow with two residuals) and would
   decide whether a non-uniformly turning ellipse of constant shape can pass third order. One lane, workstation.
4. **(*) by X151's route with periodicity**: the algebraic place analysis at P4 has more pole types than at P5; the
   two turning values of $K$ on a period ([X151 periodic.md](../X151/periodic.md)) may replace $C_{43}$ at the
   stationary directions. Several lanes.
5. **Constant curvature at P4**: X85's curve $\{R=DR=0\}$ and place list give a finite problem; classify the
   bounded-$T$ places with $A_3=0$ but without $Q_4$.
