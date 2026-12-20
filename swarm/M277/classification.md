# Third-order quasisymmetric solutions with a closed axis: what is classified, and what is not

Lane M277, 20 December 2026. Machine-readable list: [components.json](components.json); the same for a reader:
[components.md](components.md). Checker for every entry: [families.py](families.py) on [p4lib.py](p4lib.py).

## 0. The notion classified

**Third order = P4** of [`b29712d1`](../../knowledge/graph/b29712d1.md) ([X162 disk.md §§1–3](../X162/disk.md)):
the Riccati equation and $Q_2=C_{32}=Q_3=0$ identically along the axis, with one set of real constants
$b_{20},b_{11},b_{02},c_{30},c_{21},c_{12},c_{03},j_2,I_2,I_4,\mathrm{pp}$, in the setting $B_0=\eta=1$, $I_0=0$,
$n\ne0$, $k>0$. This is X28's level-3 solvability of the formal Boozer expansion with constant prescribed strength
coefficients. Whether it is the same as "$|B|$ quasisymmetric through $r^3$ in some flux label" is open
([`1728231a`](../../knowledge/graph/1728231a.md)) and is **not decided here**; nothing below depends on it.

"Closed axis": $k,\tau,\sigma$ (and pairs) periodic in $l$, and the curve closes in $\mathbb R^3$.

**Pairs.** With a transported pair the notion depends on whether the radial force equation two degrees above the
pair is counted. Three conventions (literal, plateau, radial) are defined in [pairs.md §1](pairs.md); rows without a
pair do not depend on them.

## 1. Structure: the first-order ellipse, and what a conic is

Write $M=\begin{pmatrix}1/k&0\\k\sigma&k\end{pmatrix}$ (the first-order map $X_{[1]}=M(u_d,v_d)^{\!\top}$ in the
Frenet frame $(N_f,L_f)$), $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, and let $M_B=\mathrm{Rot}(\vartheta)M$,
$\vartheta'=\tau$, be the same map in a parallel (Bishop) frame.

**Lemma 1 (exact, hand computation; uses only Riccati).**
$$
 M_B'\,M_B^{-1}+n\,M_BJM_B^{-1}
   \;=\;I_2\,J\;+\;\mathrm{Rot}(\vartheta)\begin{pmatrix}-p&-Y\\-Y&p\end{pmatrix}\mathrm{Rot}(-\vartheta).
$$
*Proof.* $M^{-1}M'=\begin{pmatrix}-L&0\\2L\sigma+\sigma'&L\end{pmatrix}$ with $L=D\log k$, and
$M^{-1}JM=\begin{pmatrix}-K\sigma&-K\\K\sigma^2+1/K&K\sigma\end{pmatrix}$. With
$\sigma'=-n\sigma^2-n(1-K^{-2})-2Y/K$ and $\tau=Y+I_2-n/K$,
$M_B^{-1}M_B'=M^{-1}M'+\tau M^{-1}JM=-nJ+I_2\,M^{-1}JM+p\,A_1+Y A_2$,
$A_1=\begin{pmatrix}-1&0\\2\sigma&1\end{pmatrix}$, $A_2=\begin{pmatrix}-K\sigma&-K\\K\sigma^2-1/K&K\sigma\end{pmatrix}$,
and $MA_1M^{-1}=\mathrm{diag}(-1,1)$, $MA_2M^{-1}=-\begin{pmatrix}0&1\\1&0\end{pmatrix}$. $\square$

So $\Phi(l)=M_B(l)\,\mathrm{Rot}(nl)$ is a fundamental matrix of the linearized field-line flow $\xi'=V\xi$ about the
axis; the antisymmetric part of $V$ is the on-axis current $I_2$, and **$(p,Y)$ is the on-axis quadrupole (strain) in
the Frenet frame**. $G=p^2+Y^2$ is its squared strength; the polar rates $\alpha,\beta$ of X151's chart are the
logarithmic rate of that strength and the turning rate of its axes against the Frenet frame.

**Conics.** For constants $A>1$, $\omega\ne0$, $J$:
$$
 K=A+e\cos2\omega(l-l_0),\quad e=\sqrt{A^2-1},\qquad \sigma=\frac{D\log k}{\omega},\qquad \tau=J-\frac{\omega}{K}.
\tag{C}
$$
- Riccati holds for **every** $n$ with $I_2=J+(n-\omega)A$; then $p=(1-n/\omega)D\log k$, $Y=(\omega-n)(A-1/K)$.
- $G=(\omega-n)^2(A^2-1)$ is **constant**, and so is $\operatorname{tr}MM^{\!\top}=K(1+\sigma^2)+1/K=2A$.
- $M_B(l)=\mathrm{Rot}(Jl)\,M_0\,\mathrm{Rot}(-\omega l)$: the first-order ellipse has constant shape and turns at the
  constant rate $J$ against a parallel frame, the Boozer angle slips at rate $\omega$; the quadrupole has constant
  strength and turns at rate $J$. Conics are the relative equilibria of the two rotation actions; Killing data are the
  degenerate conics ($A=1$).
- The Bishop curvature is $e^{iJl}(a\cos\omega l-(i/a)\sin\omega l)$, $a^2=A+e$ (M23).

(All of this is elementary; `families.py` checks Riccati on series for every entry.)

**Every moving periodic third-order solution known, on every branch, is a conic** (§2). The only known moving
solution that is not a conic, X151's arc, has $DG\ne0$ and $Dp>0$ and is not periodic.

## 2. The list

Dimension = real parameters of (orbit, constants) modulo the shift of $l$ and the gauge $c_{21}=c_{03}\mapsto+s$.
Details, constants and check commands: [components.md](components.md).

| # | Label | Branch | Orbit | Dim | Periodic | Closed members |
|---|---|---|---|---|---|---|
| 1 | `killing` | particular | $k,\sigma,\tau$ constant | 10 | all | $\tau=0$: circles; $2I_2/n=K(1+\sigma^2)+1/K$ |
| 2 | `m23` | particular, $G\equiv0$ | conic, $\omega=n$, $J=I_2$ | 3 | all | curves in $(n,A,I_2)$ for each rational angle; certified at $I_2/n=0,\tfrac15,\tfrac25$ |
| 3 | `x31` | particular, $G>0$ const | conic, $H(n,\omega,A,J)=0$ | 3 | all | seven certified branches; 36 force-free members (numerical; ten certified closed and embedded, §7) |
| 3v | `x31_vacuum` | particular, vacuum | conic, one orbit (degree 20) | 0 | yes | **none** (new, §4) |
| 4 | `helical` | particular | $k,Y$ constant, $Dx=x^2+C$ | 3 | none | none |
| 5 | `arc` | particular | algebraic, $Y$ constant, $Dp>0$ | 0 | none | none |
| 6a | `t_second` | plateau, second pair | conic, $\omega=n$ ($G\equiv0$) | 3 | all | every large $m$ at $\mathrm{pp}=0$ (X165) |
| 6b | `t_first` | plateau, first pair | conic, $\omega=-n/2$ | 2 | all | every large $m$, $\mathrm{pp}\ne0$ (X165) |
| 7a | `m23_pair_shear` (S+) | second pair **with shear**; literal, and radial if $\mathrm{pp}\ne0$ | conic, $\omega=n$; contains 2 and 6a | 4 | all | every closed M23 conic, for all $j_2$ |
| 7b | `x31_m1_pair` (S−) | second pair, both phases free, shear of `x31`; literal, radial if $\mathrm{pp}\ne0$; plateau slice real | conic, $\omega=-n$, $H=0$ | 4 | all | isolated geometries; 13 found for $q\le7$ (numerical) |
| 7c | `first_pair_m2_shear` (F−) | first pair **with shear**; literal only | every conic with $\omega=-n/2$; contains 6b | 3 | all | curves per rational angle (not computed) |
| 7d | `first_pair_p2` (F+) | first pair; literal (3), plateau = radial slice (2, new) | conic, $\omega=n/2$ | 3 | all | plateau slice: isolated geometries, six polished (numerical) |

Rows 7a–7d were added at 08:22 in answer to M278's pitfall (pairs with shear at the literal order); they are
Theorem F of [pairs.md](pairs.md), which also defines the three conventions (literal, plateau, radial). Rows 1–5 have
no pair and are the same in all conventions; 6a, 6b are plateau slices of 7a, 7c.

## 3. What is complete (theorems on stated parts)

**Theorem A (conic stratum, particular branch; proved in M23 and X31, quoted).** Let the first-order data be a conic
(C) with $n\ne0$. P4 holds on the particular branch iff either $\omega=n$ (then for all $(n,A,I_2)$, constants of
M23 Theorem 6), or $\omega\ne n$ and $H(n,\omega,A,J)=0$ (constants of X31). Negative $\omega$: by the reflection of
[X151 level5.md](../X151/level5.md). Evidence: [`e9ddaa30`](../../knowledge/graph/e9ddaa30.md),
[`1c5c866f`](../../knowledge/graph/1c5c866f.md); rechecked here mod $p$ with a different exporter (`families.py m23 x31`,
including the control off $H=0$).

**Theorem B ($G\equiv0$, real, particular; X153 REVIEW §1, quoted).** A real moving germ with $G\equiv0$ is M23's
conic. On a plateau the same conic carries `t_second`.

**Theorem C (vacuum on the conic stratum; new, CLAIM).** §4.

**Theorem F (conic stratum with transported pairs, with or without shear; new; exact on the X87 engine, checked on
X162's rows at 13 real points; internally checked).**
[pairs.md](pairs.md). On a conic a nonzero pair passes the three rows only in four cases: the second pair at
$\omega=n$ (S+) and $\omega=-n$ (S−), the first pair at $\omega=-n/2$ (F−) and $\omega=n/2$ (F+); never both pairs.
The rows contain no monomial with both $j_2$ and a pair variable, so the plateau convention is the slice $j_2=0$.
S+ is a line in $j_2$ through `m23` and `t_second` over every M23 conic ($V=\tfrac n4(1-2AI_2^2)-j_2$,
$I_4$ shifted by $A\,\delta j_2$, nothing else changes). On S− the pair is free and only moves
$c_{21},c_{30},c_{12}$. On F− every conic with $\omega=-n/2$ passes, with pair amplitude $2H/(WD)$: X31's
obstruction $H$ is absorbed by the first pair, at the price of a prescribed shear. Together with Theorem A this
**completes the conic stratum on all branches** at third order, in each of the three conventions (the exclusion of
pairs of index $|d|>5$ rests on X152 §4's degree count).

**Theorem D ($\eta=0$).** With a closed axis this stratum is empty: on a magnetic axis $\nabla p=0$, so force balance
gives $\nabla_\perp|B|=|B|\,k\,N_f$; zero linear strength means $k\equiv0$, a straight line, which does not close.
(Proved; this is why the disk has $k>0$.)

**Proposition E (closure of a conic; X151 periodic.md, M23 §8, quoted).** On a conic $k,\tau$ are even and $\sigma$
odd about every extremum of $K$. Let $\rho_i$ be the half-turn about the principal normal line at the $i$-th
extremum; one cell (length $\pi/|\omega|$) acts by $\rho_1\rho_0$. The axis closes after $m$ cells iff the two lines
meet and their angle is $j\pi/m$. Then $\mathcal L=m\pi/|\omega|$ and $w=ng=mn/(2|\omega|)$. This is a condition on the
geometry $(A,\omega,J)$ alone: one equation and one rationality condition. Embeddedness has no closed criterion;
certified examples in [X31 closure_proof.md](../X31/closure_proof.md), [X165 helix.md](../X165/helix.md).
[conic_closure.py](conic_closure.py) evaluates the two closure numbers (control: X31's certified geometry gives
distance $10^{-27}$ and angle $2\pi/3$).

**Consequences for the resonance.** On a closed `m23` conic $2w=\pm m\in\mathbb Z$: the second pair is always
admissible there, and `t_second` is the same axis with the shear $j_2=-\tfrac n4(2AI_2^2-1)$ replaced by the pair of
amplitude $V=\tfrac n4(1-2AI_2^2)$ (checked: `families.py t_second`). On a closed $\omega=-n/2$ conic $w=\pm m$.
On a closed `x31` conic $w=mn/(2\omega)$ is in general irrational, and the particular branch is forced.

**Local completeness (exact mod $p$, brief and this lane).** `x31` and `arc` are full local components of the P4
variety on the particular branch (brief; with pairs admitted, the members of `x31` with $\omega=-n$ and
$\omega=-n/2$ lie in the larger families S− and F− of Theorem F); the vacuum conic is rigid among vacuum solutions (tangent dimension 2 = orbit + gauge,
[vacuum_tower.txt](vacuum_tower.txt)); `m23` is isolated at one point (M23 Lemma 9).

## 4. Theorem C: the vacuum slice of the conic stratum

**Theorem C (CLAIM; exact elimination over $\mathbb Q$ on an ACCEPTED family, three further engines, internally
checked).** On the conic stratum the vacuum third-order solutions ($\mathrm{pp}=I_2=I_4=0$, particular branch, which
is the only branch in vacuum) form exactly one real orbit, up to the reflection $(n,\omega,J,j_2)\mapsto-(n,\omega,J,j_2)$:
$$
\begin{aligned}
 A&=3.74812430524888454315947081080935\ldots,&\omega/n&=1.08502276820256823163134613676279\ldots,\\
 n^2&=1.04976825022013519823140513554786\ldots,& J&=(\omega-n)A=0.326509591260985353\ldots\cdot\operatorname{sgn}n,
\end{aligned}
$$
with $q(A)=0$, $q$ irreducible of degree 20 (degree 10 in $A^2$, [vacuum_point.txt](vacuum_point.txt)), and
$b_{20}=0.52191921\ldots$, $b_{02}=-0.06310355\ldots$, $c_{30}=0.20074289\ldots$, $c_{12}=-0.02983449\ldots$,
$j_2=-0.04000939\ldots$, $b_{11}=c_{21}=c_{03}=0$. Its curvature moves, $K\in[0.1359,7.3604]$, all data are periodic
with period $\pi/\omega=2.8259\ldots$, and it is not Killing. **Its axis does not close**: a cell is a screw motion with
translation $0.0990$ and normal-line angle $0.5880\,\pi$ (certified in interval arithmetic,
[vacuum_certify.txt](vacuum_certify.txt)). It is isolated among all vacuum P4
solutions (tangent test), so no nearby vacuum solution closes either. It fails P5 (X151 Theorem P needs
$\omega/n\in\{1,\tfrac12\}$).

*Proof.* By Theorem A the conic solutions are $\omega=n$ or $H=0$. M23's class has no vacuum member (M23 Lemma 5:
$I_2=0$ gives $\mathrm{pp}=-An^2/2\ne0$). On $H=0$: $I_2=0$ is $J=(\omega-n)A$. Put $s=\omega/n$, $N=n^2$. X31's
$\mathrm{pp}$ becomes $n\,[\,2(A^4-1)(s-1)^2(2s-3)N-A(4s-5)]$, so $N=A(4s-5)/(2(A^4-1)(s-1)^2(2s-3))$
($s=\tfrac32$ and $s=\tfrac54$ give no solution with $n\ne0$). Substituting, $H$ and $I_4$ become
$A(A^2-1)(A^2+1)(s-1)^2$ times $h(A,s)$, $g(A,s)$ of total degree 9, and
$\operatorname{Res}_s(h,g)=A^2(A^2-1)^2(A^2+1)\,q(A)$. $q$ has four real roots $\pm3.748\ldots,\pm0.641\ldots$; only
one has $A>1$; there $h,g$ have one common real root $s$, and $N>0$. ([vacuum_x31.py](vacuum_x31.py),
[vacuum_point.py](vacuum_point.py).) $\square$

*Independent checks.*
1. X162's Cartesian rows (not used by X31): at four $\mathbb F_p$-points of the locus $q=h=g=0$
   ($p=1000651,1001087,1001267$) the generic tester solves the constants from the rows and finds P4 with
   $\mathrm{pp}=I_4=0$ at $I_2=0$ ([vacuum_point.txt](vacuum_point.txt)). $q$ is irreducible, so this is an identity on
   the whole locus, in particular at the real point.
2. X151's polar chart over X87's direct E1–E5 exporter: $R_j=0$ for $j\le24$ at an $\mathbb F_p$-point
   ([vacuum_tower.txt](vacuum_tower.txt)).
3. X162's rows in 60-digit real arithmetic at four $l$: $|{\rm row}|/|{\rm largest\ term}|\le6\cdot10^{-59}$
   ([vacuum_real.txt](vacuum_real.txt)).
4. Closure, numerical: [vacuum_closure.txt](vacuum_closure.txt) (mpmath, 25 digits, with a closed control): line
   distance $d=0.049508\ldots$, angle $0.588038\,\pi$.

*Interval certificate* ([vacuum_certify.py](vacuum_certify.py), [vacuum_certify.txt](vacuum_certify.txt); Arb balls and
exact root isolation, nothing decided in floating point). (i) $\operatorname{Res}_s(h,g)=c\,A^2(A^2-1)^2(A^2+1)q(A)$
exactly, and the leading coefficients of $h,g$ in $s$ have no common zero. (ii) $q$ has exactly four real roots, one
with $A>1$ (exact isolation). (iii) A Krawczyk test on a box of radius $10^{-40}$ about the 50-digit point proves one
real zero of $(h,g)$ there. (iv) At that $A$, $h(A,\cdot)$ has five real roots (sign changes, and $h\ne0$ elsewhere
by subdivision and a Cauchy bound); at the other four $g\ne0$. (v) $n^2\in[1.0497682502\ldots\pm5\cdot10^{-39}]>0$.
(vi) X31's validated closing map ([closure_arb.py](../X31/closure_arb.py), the integrator of X31's closure proof) at
$a=\alpha/\omega=2.44042\ldots$, $b=1/(\alpha\omega)=0.33156\ldots$, $\rho=J/\omega=0.29370\ldots$
($\alpha^2=A+e$) encloses the coplanarity triple product of the two normal lines:
$f_1=-0.0529460927\ldots\pm2\cdot10^{-32}\ne0$. So the lines are skew, the cell motion $\rho_1\rho_0$ is a screw with
translation $2d\ne0$, and $r(l+m\pi/\omega)\ne r(l)$ for every $m\ge1$; a closed axis would have length a multiple
of the period $\pi/|\omega|$ of $K$. The two closure computations agree: $|f_1|/\sin\theta=0.055038=\omega d$ (X31's
map is in the unit $1/\omega$), $|\cos\theta|=0.273066$. Grade of (i)–(vi): exact / interval arithmetic, internally
checked; (vi) relies on X31's integrator.

*Why the censuses missed it.* At M132's census primes $13,\dots,61$ the locus has no $\mathbb F_p$-point with
$n,e\in\mathbb F_p$ ([vacuum_smallp.py](vacuum_smallp.py)): $q$ has roots only at 29 and 41, and there $n^2$ and
$A^2-1$ are non-squares. As with X151's arc (degree 21), a component over a field of high degree is invisible to a
census at small primes.

*What it changes.*
- [`85a384b9`](../../knowledge/graph/85a384b9.md) (R4$^{\rm hel}$) asks whether every non-Killing real solution of
  levels $\le4$ in vacuum is one of the helical points P*. **No**: the vacuum conic is a second one, with moving
  curvature, stellarator-symmetric ($b_{11}=0$, $c_{21}=c_{03}$). (The equivalence of M126's levels $\le4$ with P4 in
  vacuum is the graph's; the check in M132's own chart is left to a referee.)
- It is a periodic orbit of the vacuum third-order flow *on* the hypersurface (compare
  [`4f93b5f8`](../../knowledge/graph/4f93b5f8.md), which had closed orbits only off it).
- Q8 ([`4b1dee36`](../../knowledge/graph/4b1dee36.md)) stays open: no closed vacuum axis among the known components
  (circles have $I_2\ne0$; helices, P*, and the vacuum conic do not close).

## 5. Strata: covered, or open with the reason

| Stratum | Status |
|---|---|
| particular, $G\equiv0$, moving | **complete** (Theorem B): `m23` |
| particular, conic ($G$ constant, ellipse of constant shape) | **complete** (Theorem A): `m23`, `x31` |
| particular, moving, not a conic | **open**. Known: `arc` only (not periodic). A periodic one would have to be a new component: X31 and the arc are full local components. This is where [`e34df4c1`](../../knowledge/graph/e34df4c1.md) lives. |
| particular, constant curvature | Killing and `helical` known. Complete list at P4 **open**: X85 proves $T$ algebraic over $\mathbb C(x)$ and classifies the places, and needs $Q_4$ only where $T$ stays bounded at a pole of $x$. With closure: `helical` never closes; a periodic non-Killing constant-curvature orbit is **not excluded** by a proof. |
| transported, conic | **complete** (Theorem F, [pairs.md](pairs.md)): S+, S−, F−, F+ in the literal convention; their slices $j_2=0$ on a plateau (`t_second`, a real curve×plane in S−, `t_first`, a real surface in F+); in the radial convention the second-pair families wherever $\mathrm{pp}\ne0$ and the plateau slices of the first-pair families. (An earlier version of this row listed only `t_first` and `t_second` and cited X152 §4 without re-deriving it; that was incomplete even on a plateau.) |
| transported, not a conic | **open** ([`fec04cd5`](../../knowledge/graph/fec04cd5.md)); dimension bound [`c85d154f`](../../knowledge/graph/c85d154f.md). |
| vacuum ($\mathrm{pp}=I_2=I_4=0$) | particular branch only. Killing helices, P* (`helical` ∩ vacuum), and the vacuum conic (Theorem C). **No closed member known; none on the conic stratum** (Theorem C, non-closure certified in interval arithmetic). Off the conics open (Q8). |
| force-free ($\mathrm{pp}=0$) | `m23`: the surface $2A^2I_2^2n-An-2I_2^2n+4I_2=0$, which has closed members (M23 §8). `x31`: the surface $H=\mathrm{pp}=0$; closed members: §7 (36 numerical; ten certified closed and embedded, Propositions H, H′; the two-cell one certified unknotted). F+ on a plateau and S−: certified closed members, all with $\mathrm{pp}\ne0$ ([pairs.md §4](pairs.md)). `t_second`: closed members for every large $m$ (X165). With a second pair the radial convention needs $j_2V=0$ at $\mathrm{pp}=0$. |
| current-free with pressure ($I_2=I_4=0$, $\mathrm{pp}\ne0$) | `m23`: **none** (at $I_2=0$, $I_4=An/8\ne0$; Theorem 6). `x31`: the curve $H=I_2=I_4=0$; closure is two more conditions, so no closed member is expected; not computed. |
| $\eta=0$ | **empty** with a closed axis (Theorem D) |
| $n=0$ | **excluded, open**. The elimination divides by $n$ at every level (pivot $m(m-1)nk$ of the free function), the particular $\beta$ has $\omega$ in the denominator, and every index resonates ($mw=0$), so pairs of all indices are stationary. First order alone: $\sigma'=-2(\tau-I_2)/K$, solvable iff $\oint(\tau-I_2)/K\,dl=0$, with $\sigma$ free up to a constant. No rows have been derived. |

**The one statement that would complete the particular branch with a closed axis:**

> (*) Every real periodic P4 solution with moving curvature on the particular branch is a conic.

With (*), Theorems A, B, E and the constant-curvature case would give: *every third-order solution with a closed axis
on the particular branch is a circle with $2I_2/n=K(1+\sigma^2)+1/K$, or a closed member of `m23`, or a closed member
of `x31`.* (*) is not proved. What supports it: all known periodic solutions; local completeness at the known
families; the numerical search of §6. What could break it: a sporadic component over a field of high degree, as the
arc and the vacuum conic were until they were found.

## 6. Numerical search off the conics: no result

[psearch.py](psearch.py) is a Fourier-collocation search for periodic P4 solutions (unknown Fourier coefficients of
$K$ and $K\sigma$, $n$, $I_2$, period; constants eliminated by the two linear systems; jets by exact Taylor arithmetic
at each grid point). It is validated: at exact conics the residual is $10^{-11}$–$10^{-15}$ and the solved constants
are X31's; from starts 3–5 % away from a conic Levenberg–Marquardt returns to a conic in 3 of 4 cases. From random
starts it **did not converge**: the run `sym 150 11` was stopped by its time limit after 48 starts, each ending at a
degenerate limit ($n\to0$ or period $\to\infty$, residual $10^{-5}$–$10^{-10}$) or stalled
([runs/psearch_sym_11.txt](runs/psearch_sym_11.txt)). So the search gives **no evidence for or against** (*).

## 7. Closed force-free members of `x31` (36 numerical; ten certified, with embedding)

On a closed conic geometry $(A,\omega,J)$ the transforms are the real roots $n$ of $H(n)/n$ (degree 5), and
$\mathrm{pp}$ is a rational function of $(A,\omega,J,n)$. [forcefree_scan.py](forcefree_scan.py) follows the closed
geometries for 14 rational angles $\pi p/q$ ($q\le7$) in $\rho=J/\omega\in[-2,2]$ and finds the sign changes of
$\mathrm{pp}$; [forcefree_polish.py](forcefree_polish.py) solves the four equations (lines meet, angle, $H=0$,
$\mathrm{pp}=0$) by Newton and integrates the whole curve. Result ([forcefree_closed.txt](forcefree_closed.txt),
[forcefree_closed.json](forcefree_closed.json)): **36 closed force-free third-order solutions** on the particular
branch, residual $\le7\cdot10^{-12}$, closure of the whole curve $\le2\cdot10^{-10}$; 33 of them have least
distance between non-neighbouring points above 2 % of the diameter on a grid of $400q$ points (a crude embedding
test, not a proof). Five further sign changes were zeros of the factor $n$ of $\mathrm{pp}$ and are not solutions.
The simplest:

| $p/q$ | $A$ | $\omega$ | $J$ | $n$ | $I_2$ | $I_4$ | $j_2$ | $w=ng$ | length | least distance / diameter |
|---|---|---|---|---|---|---|---|---|---|---|
| 1/2 | 1.5037705 | 1.0988948 | 1.0196589 | 0.4279404 | 0.01070 | −4.9660 | −4.7669 | 0.3894 | 5.718 | 0.359 / 2.04 |
| 1/3 | 2.0598933 | 0.9179841 | −0.2921737 | 1.3527553 | 0.60341 | 0.0590 | −0.0091 | 2.2104 | 10.267 | 0.423 / 2.76 |
| 1/3 | 1.4638217 | 0.7942325 | 0.6386593 | 0.1252129 | −0.34067 | −2.4260 | −7.4762 | 0.2365 | 11.867 | 0.491 / 2.30 |

The first two were repeated in 34-digit arithmetic with X31's Taylor integrator
([forcefree_mp.txt](forcefree_mp.txt)): residuals $\le4\cdot10^{-29}$, closure of the whole curve $8\cdot10^{-30}$;
$p/q=\tfrac12$: $A=1.503770453449683677363932$, $\omega=1.098894751715271191881793$,
$J=1.019658898453644092107153$, $n=0.427940374307982003028636$.

**Proposition H (interval arithmetic, internally checked).** *There are closed, embedded, force-free third-order
solutions with moving curvature and $G\ne0$ on the particular branch.* Seven are certified, each inside the stated
box:

| $p/q$ | $A$ | $\omega$ | $J$ | $n$ | $w=ng$ | length | winding, knot type (numerical) |
|---|---|---|---|---|---|---|---|
| 1/3 | 2.0598933352217466145 | 0.9179841047460399478 | −0.29217368518453411593 | 1.3527553477419913 | 2.2104228288 | 10.26682042972491552 | 1, **unknotted (certified)** |
| 1/4 | 1.4212458792686495177 | 0.75500322663885960529 | −0.19564213954030075000 | 1.43152359853053098 | 3.79209928652469 | 16.644128357308385436 | 1, **unknotted (certified)** |
| 1/4 | 1.4100975058392344476 | 0.66531141009013020348 | 0.19061556658647519720 | 0.138757946478971697 | 0.417121800030978 | 18.887952955228586732 | 1, unknotted (angle not monotone; a projection with two crossings) |
| 2/5 | 3.300355433840915724 | 1.1175408631587832960 | −0.27657658128086321034 | 1.3870969591290581 | 3.10301172166618 | 14.055828995415566595 | 2 (closed 2-braid, certified), torus knot (2,5) |
| 2/7 | 1.6344644374030072166 | 0.82493284738377730163 | −0.26000187797485086830 | 1.39441946919670746 | 5.91620052185651 | 26.658107559751195219 | 2 (closed 2-braid, certified), torus knot (2,7) |
| 2/7 | 1.5925273438610879749 | 0.71623215375453711138 | 0.26732071077459700502 | 0.22979712870734999 | 1.12294588599462 | 30.703939302151506455 | 2, knotted (determinant 7) |
| 3/7 | 4.531004850166482871 | 1.2864251369919982639 | −0.25439860423229959965 | 1.487403599580658 | 4.04680571673615 | 17.094775236240848230 | 3 (closed 3-braid, certified), determinant 1 (as the (3,7) torus knot) |

The radii are below $5\cdot10^{-19}$ for $A,\omega,J$ and below $6\cdot10^{-16}$ for $n$; the boxes and the constants
$b_{20},b_{02},c_{30},c_{12},I_4,j_2$ ($b_{11}=0$) are in [forcefree_certify.txt](forcefree_certify.txt) (first row)
and [closed_certify.txt](closed_certify.txt), [closed_certified.json](closed_certified.json) (the others). For the
first row: $I_2=0.60340870061$, $I_4=0.0589868$, $j_2=-0.009053916$.

*Proof* ([forcefree_certify.py](forcefree_certify.py), [closed_certify.py](closed_certify.py)). With X31's validated
closing map $(f_1,f_2)(a,b,\rho)$ (Arb, explicit Taylor tail; angle $\pi p/q$): (1) a Krawczyk test with $\rho$ an
interval shows that for every $\rho\in R=[\rho_0-10^{-24},\rho_0+10^{-24}]$ there is exactly one closed geometry in a
box $X$ of radius $10^{-20}$, with invertible Jacobian, so it depends continuously on $\rho$; (2) interval Newton
shows that $H/n$ has exactly one root $n$ in an interval $N$, simple, uniformly on $X\times R$; (3) at the two ends
of $R$ the closed geometry is enclosed to $10^{-45}$ and $\mathrm{pp}$ has opposite signs (first row:
$\mp9.29\cdot10^{-24}$ with error $10^{-39}$); (4) the intermediate value theorem gives a zero of $\mathrm{pp}$ on the
branch. Third order holds by X31's theorem ($H=0$, $n\ne0$, $A>1$), closure by the criterion of §3 (the cell map is a
rotation of order $q$). No derivative in $\rho$ is used.
*Embedding*: X31's test on the whole box ([forcefree_embed.txt](forcefree_embed.txt), closed_certify.txt): $128q$ cells,
all pairs of non-neighbouring cell centres further apart than the cell width, tangent turning below $6h<1$ on
neighbouring cells. $\square$

*Checks and shape.* At the refined midpoints X162's rows vanish to $8\cdot10^{-28}$ relative to their largest term
(second engine, [closed_check_rows.txt](closed_check_rows.txt)). All seven have total curvature above $4\pi$
([total_curvature.txt](total_curvature.txt)), so Fáry–Milnor decides nothing; the last column is from
[knot_type.txt](knot_type.txt) (float64: winding number about the symmetry axis, monotonicity of the polar angle,
crossings and knot determinant of three projections). A curve that winds once with monotone angle is unknotted; a
closed 2-braid with 5 or 7 crossings of one sign is the torus knot $(2,5)$ or $(2,7)$. **So the angles with $p\ge2$
give knotted axes here, and the unknotted certified members are the first two rows** (three and four field periods).

*Certified shapes* ([unknot_certify.py](unknot_certify.py), [unknot_certify.txt](unknot_certify.txt)). For the first
two rows unknottedness is proved in interval arithmetic: with a line $\ell$ taken from the float computation, the
angular momentum $G=X\,Y'-Y\,X'$ of the projection along $\ell$ is positive on every cell of the whole certified box
(least lower bound 0.42 and 0.59) and the projection winds exactly once about $\ell$; so every half-plane bounded by
$\ell$ meets the curve once, and the curve is a closed braid on one strand. The same computation certifies that rows
4, 5 and 7 are closed braids on 2, 2 and 3 strands about a line; which braid, hence which knot, is numerical. For
rows 3 and 6 the angle is not monotone and nothing is certified about the knot type.

The proof relies on X31's integrator, tail bound, formulas for $H$ and $\mathrm{pp}$, and closure criterion.

**Proposition H′ (interval arithmetic with a tail bound of this lane, not reviewed).** Members with
$|\rho|\ge\tfrac12$, $a\ge3$ or $b\ge1$ are outside the range for which X31 proved its tail bound.
[closed_certify2.py](closed_certify2.py) repeats X31's Cauchy argument with constants computed from the actual
parameters (disk radius $\tfrac14$, matrix norm $\le(2\max(|a|,|b|)+2)\,e^{(|\rho|+1)/4}$, 32 steps; the derivation
is in the file header; on the first member of the table above it reproduces X31's enclosure, and outside X31's
range it agrees with X31's independent mpmath integrator to $4\cdot10^{-61}$, [tail_check.txt](tail_check.txt)). With it three more
closed, embedded, force-free members are certified ([closed_certify2_ff.txt](closed_certify2_ff.txt)):

| $p/q$ | $A$ | $\omega$ | $J$ | $n$ | $w=ng$ | length | shape |
|---|---|---|---|---|---|---|---|
| 1/2 | 1.5037704534496836774 | 1.0988947517152711919 | 1.0196588984536440921 | 0.42794037430798200 | 0.389427989932619 | 5.717731654803270365 | **unknotted, certified** twice: total curvature $2.14\pi<4\pi$ (Fáry–Milnor), and it winds once monotonically about a line |
| 1/3 | 1.4638217120572703042 | 0.7942325132094233356 | 0.63865927347360655964 | 0.125212888078427388 | 0.236479027229293 | 11.866522465423488649 | closed 2-braid (certified); trefoil (numerical) |
| 2/3 | 3.1097349174775533169 | 0.47689589779805929997 | −0.29676976819032464726 | 0.74206242767833574 | 2.33403903589215 | 19.762757457729872927 | winding −1, unknotted (numerical: a projection with two crossings) |

The first row is the simplest closed force-free third-order solution found: **two cells, embedded, unknotted**, with
$I_2=0.0106975300958346$, $I_4=-4.96595117134$, $j_2=-4.76693840796$. Its total curvature is
$6.7235038233015\ldots$ on the whole box ([total_curvature2.txt](total_curvature2.txt), closed form with a complete
elliptic integral in ball arithmetic). Second engine at the midpoints: $\le6\cdot10^{-32}$
([closed_check_rows2.txt](closed_check_rows2.txt)); shapes: [knot_type2.txt](knot_type2.txt).

Here $w$ is not rational in general, so these lie on the particular branch by necessity. Evidence for the other 26:
numerical (float64; the family itself is X31's exact theorem). None has $I_2=I_4=0$ (that is Theorem C).
