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
| 3 | `x31` | particular, $G>0$ const | conic, $H(n,\omega,A,J)=0$ | 3 | all | seven certified branches |
| 3v | `x31_vacuum` | particular, vacuum | conic, one orbit (degree 20) | 0 | yes | **none** (new, §4) |
| 4 | `helical` | particular | $k,Y$ constant, $Dx=x^2+C$ | 3 | none | none |
| 5 | `arc` | particular | algebraic, $Y$ constant, $Dp>0$ | 0 | none | none |
| 6a | `t_second` | plateau, second pair | conic, $\omega=n$ ($G\equiv0$) | 3 | all | every large $m$ at $\mathrm{pp}=0$ (X165) |
| 6b | `t_first` | plateau, first pair | conic, $\omega=-n/2$ | 2 | all | every large $m$, $\mathrm{pp}\ne0$ (X165) |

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
variety (brief); the vacuum conic is rigid among vacuum solutions (tangent dimension 2 = orbit + gauge,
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
translation $0.0990$ and normal-line angle $0.5880\,\pi$ (numerical, 25 digits). It is isolated among all vacuum P4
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
4. Closure: [vacuum_closure.txt](vacuum_closure.txt), with the control.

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
| transported, conic | first pair at $\omega=-n/2$ (`t_first`), second pair at $\omega=n$ (`t_second`); the frequency filters are X152 §4. Not re-derived here. |
| transported, not a conic | **open** ([`fec04cd5`](../../knowledge/graph/fec04cd5.md)); dimension bound [`c85d154f`](../../knowledge/graph/c85d154f.md). |
| vacuum ($\mathrm{pp}=I_2=I_4=0$) | particular branch only. Killing helices, P* (`helical` ∩ vacuum), and the vacuum conic (Theorem C). **No closed member known; none on the conic stratum** (Theorem C, closure numerical). Off the conics open (Q8). |
| force-free ($\mathrm{pp}=0$) | `m23`: the surface $2A^2I_2^2n-An-2I_2^2n+4I_2=0$, which has closed members (M23 §8). `x31`: the surface $H=\mathrm{pp}=0$. `t_second`: closed members for every large $m$ (X165). |
| $\eta=0$ | **empty** with a closed axis (Theorem D) |
| $n=0$ | **excluded, open**. The elimination divides by $n$ at every level (pivot $m(m-1)nk$ of the free function), the particular $\beta$ has $\omega$ in the denominator, and every index resonates ($mw=0$), so pairs of all indices are stationary. First order alone: $\sigma'=-2(\tau-I_2)/K$, solvable iff $\oint(\tau-I_2)/K\,dl=0$, with $\sigma$ free up to a constant. No rows have been derived. |

**The one statement that would complete the particular branch with a closed axis:**

> (*) Every real periodic P4 solution with moving curvature on the particular branch is a conic.

With (*), Theorems A, B, E and the constant-curvature case would give: *every third-order solution with a closed axis
on the particular branch is a circle with $2I_2/n=K(1+\sigma^2)+1/K$, or a closed member of `m23`, or a closed member
of `x31`.* (*) is not proved. What supports it: all known periodic solutions; local completeness at the known
families; the numerical search of §6. What could break it: a sporadic component over a field of high degree, as the
arc and the vacuum conic were until they were found.

## 6. Numerical search off the conics

See [NOTES.md](NOTES.md) and the transcripts in `runs/`; summarized in [result.md](result.md).
